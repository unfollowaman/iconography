#!/usr/bin/env python3
"""Isolated, ephemeral SVG preview sanitization utility.

Creates a sanitized temporary preview copy inside an OS temporary directory
strictly disjoint from the workspace root. Never modifies the source SVG.
Stdlib-only, offline, zero third-party dependencies.
"""
from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import argparse
import hashlib
import json
import os
import re
import shutil
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple
from xml.sax.saxutils import escape as xml_escape, quoteattr as xml_quoteattr

# Import shared internal helpers from sibling svg_audit.py (no 4th module)
_SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

import svg_audit  # noqa: E402

TOOL_NAME = "svg_preview_sanitize"
PREVIEW_SENTINEL = ".iconography_preview_sentinel.json"

# Conservative SVG element allowlist for safe static preview rendering
ALLOWED_SVG_ELEMENTS: frozenset[str] = frozenset({
    "svg", "g", "defs", "symbol", "use", "switch",
    "title", "desc",
    "path", "rect", "circle", "ellipse", "line", "polyline", "polygon",
    "text", "tspan", "textpath",
    "lineargradient", "radialgradient", "stop",
    "pattern", "clippath", "mask", "marker",
    "image", "style",
    "filter", "feblend", "fecolormatrix", "fecomponenttransfer", "fecomposite",
    "feconvolvematrix", "fediffuselighting", "fedisplacementmap", "fedropshadow",
    "feflood", "fefunca", "fefuncb", "fefuncg", "fefuncr", "fegaussianblur",
    "feimage", "femerge", "femergenode", "femorphology", "feoffset",
    "fepointlight", "fespecularlighting", "fespotlight", "fetile", "feturbulence",
    "fedistantlight",
})

# Attributes dropped unconditionally during sanitization
STRIPPED_ATTR_NAMES: frozenset[str] = frozenset({
    "formaction", "srcdoc", "action", "ping", "cursor", "codebase", "archive",
    "src", "poster", "longdesc", "background",
    "xlink:actuate", "xlink:role", "xlink:arcrole", "xlink:show", "xlink:type",
})

ALLOWED_HREF_ELEMENTS: frozenset[str] = frozenset({
    "use", "image", "feimage", "pattern", "lineargradient", "radialgradient",
    "textpath", "filter",
})


def _norm_abs(path: str) -> str:
    return os.path.normcase(os.path.realpath(os.path.abspath(path)))


def _paths_overlap(a: str, b: str) -> bool:
    """Return True if path `a` is equal to, inside, or an ancestor of path `b`."""
    na = _norm_abs(a)
    nb = _norm_abs(b)
    return svg_audit.is_within_root(na, nb) or svg_audit.is_within_root(nb, na)


def _validate_ephemeral_out_dir(
    out_dir: Optional[str],
    workspace_root: Optional[str],
) -> Tuple[str, bool]:
    """Validate or allocate a safe OS temp directory strictly disjoint from workspace.

    Returns (abs_dir_path, created_by_us).
    """
    sys_tmp_raw = tempfile.gettempdir()
    sys_tmp_real = _norm_abs(sys_tmp_raw)

    if out_dir is None:
        created = tempfile.mkdtemp(prefix="iconography-preview-")
        if workspace_root and _paths_overlap(created, workspace_root):
            shutil.rmtree(created, ignore_errors=True)
            raise svg_audit.AuditAbort(
                "PATH_VIOLATION",
                "System temp directory overlaps the workspace root; cannot isolate preview.",
                target=created,
            )
        return created, True

    svg_audit.validate_lexical_path(out_dir)
    if svg_audit.is_reparse_or_symlink(out_dir):
        raise svg_audit.AuditAbort(
            "PATH_VIOLATION",
            f"Preview output directory must not be a symlink or reparse point: '{out_dir}'.",
            target=out_dir,
        )
    abs_out = os.path.abspath(out_dir)
    norm_out = _norm_abs(abs_out)

    # Check workspace overlap FIRST -> PATH_VIOLATION
    if workspace_root and _paths_overlap(abs_out, workspace_root):
        raise svg_audit.AuditAbort(
            "PATH_VIOLATION",
            f"Preview output directory '{out_dir}' overlaps workspace root '{workspace_root}'.",
            target=out_dir,
        )

    # Must be a strict subdirectory inside OS temp (never sys_tmp itself, never outside sys_tmp)
    if norm_out == sys_tmp_real or not svg_audit.is_within_root(norm_out, sys_tmp_real):
        raise svg_audit.AuditAbort(
            "PREVIEW_BLOCKED_UNSAFE",
            f"Preview output directory must be a dedicated subdirectory inside OS temp '{sys_tmp_raw}'.",
            target=out_dir,
        )

    svg_audit.check_ancestors_no_reparse(abs_out, stop_at=sys_tmp_raw)
    created_by_us = False
    if not os.path.exists(abs_out):
        os.makedirs(abs_out, mode=0o700, exist_ok=True)
        created_by_us = True
    elif not os.path.isdir(abs_out):
        raise svg_audit.AuditAbort(
            "PREVIEW_BLOCKED_UNSAFE",
            f"Preview output path '{out_dir}' exists and is not a directory.",
            target=out_dir,
        )
    return abs_out, created_by_us


def _sanitize_css_value(prop: str, val: str, stripped_vectors: Set[str]) -> Optional[str]:
    """Return sanitized CSS declaration value or None if it must be dropped."""
    p = prop.lower().strip()
    if p in ("cursor", "behavior", "-moz-binding", "list-style-image", "background-image", "background"):
        if "url(" in val.lower() or p in ("cursor", "behavior", "-moz-binding"):
            stripped_vectors.add(f"css-{p}")
            return None

    cleaned = svg_audit.strip_css_comments_iterative(val)
    if cleaned != val:
        stripped_vectors.add("css-comments")
    decoded, had_escape = svg_audit.decode_css_escapes(cleaned)
    if had_escape:
        stripped_vectors.add("css-escapes")
        return None

    low = decoded.lower()
    if any(tok in low for tok in ("expression(", "javascript:", "vbscript:", "image-set(", "-webkit-image-set(")):
        stripped_vectors.add("css-active-func")
        return None

    # Validate every url(...) inside the value
    for raw_url in svg_audit.extract_css_urls(decoded):
        kind, _detail = svg_audit.classify_uri(
            raw_url,
            allow_same_doc_fragment=True,
            allow_raster_data_uri=False,
            allow_workspace_sprite=False,
        )
        if kind != "fragment":
            stripped_vectors.add("css-external-url")
            return None

    return decoded.strip() if decoded.strip() else None


def _sanitize_style_block(raw_css: str, stripped_vectors: Set[str]) -> str:
    """Sanitize a <style> block by stripping comments, escapes, at-rules, and unsafe declarations."""
    cleaned = svg_audit.strip_css_comments_iterative(raw_css)
    if cleaned != raw_css:
        stripped_vectors.add("css-comments")

    decoded, had_escape = svg_audit.decode_css_escapes(cleaned)
    if had_escape:
        stripped_vectors.add("css-escapes")
        # Refuse to pass through escaped style blocks verbatim; analyze stripped rules
        cleaned = decoded

    # Drop dangerous at-rules unconditionally
    for at_tok, label in (
        (r"@import\b[^;]*;?", "css-import"),
        (r"@namespace\b[^;]*;?", "css-namespace"),
        (r"@font-face\s*\{[^{}]*\}", "css-font-face"),
    ):
        if re.search(at_tok, cleaned, flags=re.IGNORECASE):
            stripped_vectors.add(label)
            cleaned = re.sub(at_tok, "", cleaned, flags=re.IGNORECASE)

    # Rebuild only simple static selector { prop: val; } blocks with safe declarations
    safe_rules: List[str] = []
    for m in re.finditer(r"([^{}@;]+)\{([^{}]+)\}", cleaned):
        selector_raw = m.group(1).strip()
        body_raw = m.group(2)
        if not selector_raw or "<" in selector_raw or ">" in selector_raw and not re.match(r"^[A-Za-z0-9_#.\s>+~*,:\[\]=\"'\-]+$", selector_raw):
            stripped_vectors.add("css-unsafe-selector")
            continue
        decls = svg_audit.parse_css_declarations(body_raw)
        kept: List[str] = []
        for prop, val in decls.items():
            sval = _sanitize_css_value(prop, val, stripped_vectors)
            if sval is not None:
                kept.append(f"{prop}: {sval}")
        if kept:
            safe_rules.append(f"{selector_raw} {{ {'; '.join(kept)}; }}")
    return "\n".join(safe_rules)


def _serialize_sanitized_svg(
    parsed: svg_audit.ParsedSVG,
) -> Tuple[str, List[str], int]:
    """Emit a strictly sanitized standalone SVG XML string from a parsed AST.

    Returns (xml_text, sorted_stripped_vectors, preserved_raster_count).
    """
    stripped_vectors: Set[str] = set()
    preserved_rasters = 0
    needs_xlink_ns = False

    if parsed.comments:
        stripped_vectors.add("xml-comments")
    if parsed.processing_instructions:
        stripped_vectors.add("processing-instructions")
    if parsed.has_cdata:
        stripped_vectors.add("cdata-sections")
    if parsed.editor_namespaces:
        stripped_vectors.add("vendor-namespaces")
    if parsed.dtd_stripped:
        stripped_vectors.add("w3c-doctype")

    def _emit_node(node_id: int, is_root: bool = False) -> Optional[str]:
        nonlocal preserved_rasters, needs_xlink_ns
        node = parsed.nodes[node_id]
        tag = node.tag

        # Drop foreign HTML/XHTML namespace nodes outright
        if node.ns and node.ns not in (svg_audit.SVG_NS, svg_audit.XLINK_NS, svg_audit.XML_NS, svg_audit.XMLNS_NS):
            stripped_vectors.add("foreign-namespace-element")
            return None

        if tag in svg_audit.DANGEROUS_ELEMENTS:
            stripped_vectors.add(f"element-{tag}")
            return None
        if tag in svg_audit.SMIL_ELEMENTS:
            stripped_vectors.add(f"smil-{tag}")
            return None
        if tag not in ALLOWED_SVG_ELEMENTS:
            stripped_vectors.add(f"disallowed-element-{tag}")
            return None

        out_attrs: List[Tuple[str, str]] = []
        if is_root:
            out_attrs.append(("xmlns", svg_audit.SVG_NS))

        # Keep clean local/SVG/xml/xlink attributes only
        for raw_k, raw_v in node.attrs.items():
            a_ns, a_local = svg_audit._split_expat_name(raw_k)
            a_prefix = svg_audit._extract_attr_prefix(raw_k)
            al = a_local.lower()

            if al.startswith("on") and len(al) > 2:
                stripped_vectors.add("event-handler")
                continue
            if al in STRIPPED_ATTR_NAMES or (a_prefix and f"{a_prefix}:{al}" in STRIPPED_ATTR_NAMES):
                stripped_vectors.add(f"attr-{al}")
                continue
            # Drop vendor-namespaced attributes
            if a_ns and a_ns not in (svg_audit.XLINK_NS, svg_audit.XML_NS):
                stripped_vectors.add("vendor-attr")
                continue

            # Strictly validate href / xlink:href
            if al == "href" and a_ns in ("", svg_audit.XLINK_NS):
                if tag not in ALLOWED_HREF_ELEMENTS:
                    stripped_vectors.add(f"href-on-{tag}")
                    continue
                allow_raster = tag in ("image", "feimage")
                kind, _detail = svg_audit.classify_uri(
                    raw_v,
                    allow_same_doc_fragment=True,
                    allow_raster_data_uri=allow_raster,
                    allow_workspace_sprite=False,
                )
                if kind == "fragment":
                    pass
                elif kind == "data-raster" and allow_raster:
                    preserved_rasters += 1
                else:
                    stripped_vectors.add("external-or-unsafe-href")
                    continue
                if a_ns == svg_audit.XLINK_NS:
                    needs_xlink_ns = True
                    out_attrs.append(("xlink:href", raw_v))
                else:
                    # Promote bare href to xlink:href so sanitized preview passes strict11 re-audit
                    needs_xlink_ns = True
                    out_attrs.append(("xlink:href", raw_v))
                continue

            if a_ns == svg_audit.XLINK_NS:
                # Only allow benign xlink:title alongside xlink:href
                if al == "title":
                    needs_xlink_ns = True
                    out_attrs.append(("xlink:title", raw_v))
                else:
                    stripped_vectors.add(f"xlink-{al}")
                continue

            if a_ns == svg_audit.XML_NS:
                if al in ("space", "lang"):
                    out_attrs.append((f"xml:{a_local}", raw_v))
                continue

            # Inline style attribute sanitization
            if al == "style":
                decls = svg_audit.parse_css_declarations(raw_v)
                kept: List[str] = []
                for dp, dv in decls.items():
                    sv = _sanitize_css_value(dp, dv, stripped_vectors)
                    if sv is not None:
                        kept.append(f"{dp}: {sv}")
                if kept:
                    out_attrs.append(("style", "; ".join(kept)))
                continue

            # Presentation attributes that may carry url(...)
            if al in svg_audit.CSS_URL_PRESENTATION_ATTRS:
                sv = _sanitize_css_value(al, raw_v, stripped_vectors)
                if sv is None:
                    continue
                out_attrs.append((a_local, sv))
                continue

            out_attrs.append((a_local, raw_v))

        # Special handling for <style>: strip CDATA and emit strictly sanitized CSS
        if tag == "style":
            raw_css = "".join(node.text_parts)
            safe_css = _sanitize_style_block(raw_css, stripped_vectors)
            if not safe_css.strip():
                return None
            # Escape XML-special chars so <, >, & never break well-formedness
            attr_str = "".join(f" {k}={xml_quoteattr(v)}" for k, v in out_attrs)
            return f"<style{attr_str}>{xml_escape(safe_css)}</style>"

        # Emit children and safe text
        parts: List[str] = []
        if tag in ("text", "tspan", "textpath", "title", "desc"):
            txt = "".join(node.text_parts)
            if txt:
                parts.append(xml_escape(txt))
        for cid in node.children:
            rendered = _emit_node(cid, is_root=False)
            if rendered is not None:
                parts.append(rendered)

        attr_str = "".join(f" {k}={xml_quoteattr(v)}" for k, v in out_attrs)
        if not parts:
            return f"<{tag}{attr_str}/>"
        return f"<{tag}{attr_str}>{''.join(parts)}</{tag}>"

    root_xml = _emit_node(parsed.root_idx, is_root=True)
    if root_xml is None:
        raise svg_audit.AuditAbort(
            "PREVIEW_BLOCKED_UNSAFE",
            "Sanitizer removed the root <svg> element; cannot produce preview.",
        )

    # Promote xmlns:xlink="http://www.w3.org/1999/xlink" if any xlink:* attribute survived
    if needs_xlink_ns and 'xmlns:xlink="' not in root_xml[:512]:
        root_xml = root_xml.replace(
            f'<svg xmlns="{svg_audit.SVG_NS}"',
            f'<svg xmlns="{svg_audit.SVG_NS}" xmlns:xlink="{svg_audit.XLINK_NS}"',
            1,
        )

    return root_xml, sorted(stripped_vectors), preserved_rasters


def sanitize_preview_bytes(
    raw_bytes: bytes,
    source_label: str = "<stdin>",
    *,
    out_dir: Optional[str] = None,
    workspace_root: Optional[str] = None,
    allow_w3c_doctype_strip: bool = False,
) -> Dict[str, Any]:
    """Sanitize SVG bytes into an isolated OS-temp preview copy and strictly re-audit it."""
    input_sha = hashlib.sha256(raw_bytes).hexdigest()
    ephemeral_dir: Optional[str] = None
    _created = False
    preview_path = ""
    sentinel_path = ""

    try:
        ephemeral_dir, _created = _validate_ephemeral_out_dir(out_dir, workspace_root)
        preview_path = os.path.join(ephemeral_dir, "preview.sanitized.svg")
        sentinel_path = os.path.join(ephemeral_dir, PREVIEW_SENTINEL)

        # Pre-sanitize ingestion & resource gate
        parsed = svg_audit.parse_svg_bytes(
            raw_bytes,
            source_label,
            allow_w3c_doctype_strip=allow_w3c_doctype_strip,
        )
        svg_audit._check_viewport_and_filter_bounds(parsed, source_label)

        sanitized_xml, stripped_vectors, preserved_rasters = _serialize_sanitized_svg(parsed)
        sanitized_bytes = sanitized_xml.encode("utf-8")
        sanitized_sha = hashlib.sha256(sanitized_bytes).hexdigest()

        # Mandatory strict re-audit in mode="audit" before exposing preview
        re_audit = svg_audit.audit_svg_bytes(
            sanitized_bytes,
            file_label=preview_path,
            workspace_root=None,
            mode="audit",
            allow_w3c_doctype_strip=False,
        )
        if (
            re_audit.get("status") != "OK"
            or re_audit.get("hazards")
            or re_audit.get("asset_audit_verdict") != "CLEAN"
        ):
            raise svg_audit.AuditAbort(
                "PREVIEW_BLOCKED_UNSAFE",
                "Sanitized preview failed mandatory strict re-audit (mode=audit); preview discarded.",
                target=source_label,
            )

        # Write preview copy + sentinel atomically inside ephemeral temp dir
        tmp_fd, tmp_name = tempfile.mkstemp(prefix=".preview-tmp-", suffix=".svg", dir=ephemeral_dir)
        try:
            with os.fdopen(tmp_fd, "wb") as fh:
                fh.write(sanitized_bytes)
                fh.flush()
                os.fsync(fh.fileno())
            os.replace(tmp_name, preview_path)
        except Exception:
            if os.path.exists(tmp_name):
                try:
                    os.unlink(tmp_name)
                except OSError:
                    pass
            raise

        with open(sentinel_path, "w", encoding="utf-8") as sf:
            json.dump({
                "tool": TOOL_NAME,
                "source_sha256": input_sha,
                "sanitized_sha256": sanitized_sha,
            }, sf)

        return {
            "schema_version": svg_audit.SCHEMA_VERSION,
            "tool": TOOL_NAME,
            "subcommand": "sanitize-preview",
            "status": "OK",
            "error_code": None,
            "exit_code": svg_audit.EXIT_OK,
            "source_file": source_label,
            "input_sha256": input_sha,
            "sanitized_preview_path": preview_path,
            "sanitized_sha256": sanitized_sha,
            "ephemeral_out_dir": ephemeral_dir,
            "caveat": "sanitized-copy",
            "re_audit_verdict": "CLEAN",
            "re_audit_outcome": "VERIFIED_WITH_CAPABILITY_GAPS",
            "stripped_vectors": stripped_vectors,
            "preserved_raster_images": preserved_rasters,
            "source_mutated": False,
        }
    except svg_audit.AuditAbort as exc:
        if preview_path and os.path.exists(preview_path):
            try:
                os.unlink(preview_path)
            except OSError:
                pass
        if _created and ephemeral_dir and os.path.isdir(ephemeral_dir):
            shutil.rmtree(ephemeral_dir, ignore_errors=True)
        return {
            "schema_version": svg_audit.SCHEMA_VERSION,
            "tool": TOOL_NAME,
            "subcommand": "sanitize-preview",
            "status": "BLOCKED_PRECONDITION",
            "error_code": exc.error_code,
            "exit_code": svg_audit.EXIT_BLOCKED,
            "source_file": source_label,
            "input_sha256": input_sha,
            "sanitized_preview_path": None,
            "sanitized_sha256": None,
            "ephemeral_out_dir": None,
            "caveat": "sanitized-copy",
            "re_audit_verdict": None,
            "re_audit_outcome": "BLOCKED_PRECONDITION",
            "stripped_vectors": [],
            "preserved_raster_images": 0,
            "source_mutated": False,
            "message": exc.message,
        }


def cleanup_preview_dir(temp_dir: str, workspace_root: Optional[str] = None) -> Dict[str, Any]:
    """Safely remove an ephemeral preview directory created by sanitize-preview."""
    try:
        svg_audit.validate_lexical_path(temp_dir)
        if svg_audit.is_reparse_or_symlink(temp_dir):
            raise svg_audit.AuditAbort("PATH_VIOLATION", f"Refusing to remove symlink/reparse path '{temp_dir}'.")
        sys_tmp = _norm_abs(tempfile.gettempdir())
        abs_dir = os.path.abspath(temp_dir)
        norm_dir = _norm_abs(abs_dir)
        if workspace_root and _paths_overlap(abs_dir, workspace_root):
            raise svg_audit.AuditAbort("PATH_VIOLATION", f"Refusing to delete workspace-overlapping path '{temp_dir}'.")
        if norm_dir == sys_tmp or not svg_audit.is_within_root(norm_dir, sys_tmp):
            raise svg_audit.AuditAbort("PATH_VIOLATION", f"Refusing to delete directory outside OS temp: '{temp_dir}'.")
        svg_audit.check_ancestors_no_reparse(abs_dir, stop_at=tempfile.gettempdir())
        if not os.path.isdir(abs_dir):
            raise svg_audit.AuditAbort("PATH_VIOLATION", f"Preview directory does not exist: '{temp_dir}'.")
        sentinel = os.path.join(abs_dir, PREVIEW_SENTINEL)
        if not os.path.isfile(sentinel) or svg_audit.is_reparse_or_symlink(sentinel):
            raise svg_audit.AuditAbort(
                "PATH_VIOLATION",
                f"Refusing to remove unverified directory lacking {PREVIEW_SENTINEL}.",
            )
        shutil.rmtree(abs_dir)
        return {
            "schema_version": svg_audit.SCHEMA_VERSION,
            "tool": TOOL_NAME,
            "subcommand": "cleanup",
            "status": "OK",
            "error_code": None,
            "exit_code": svg_audit.EXIT_OK,
            "removed_dir": abs_dir,
        }
    except svg_audit.AuditAbort as exc:
        return {
            "schema_version": svg_audit.SCHEMA_VERSION,
            "tool": TOOL_NAME,
            "subcommand": "cleanup",
            "status": "BLOCKED_PRECONDITION",
            "error_code": exc.error_code,
            "exit_code": svg_audit.EXIT_BLOCKED,
            "removed_dir": None,
            "message": exc.message,
        }


def _emit(result: Dict[str, Any], as_json: bool) -> int:
    if as_json:
        sys.stdout.write(json.dumps(result, indent=2) + "\n")
    else:
        sys.stdout.write(
            f"[{TOOL_NAME} {result.get('subcommand')}] status={result.get('status')} "
            f"exit={result.get('exit_code')}\n"
        )
        if result.get("sanitized_preview_path"):
            sys.stdout.write(f"  preview: {result['sanitized_preview_path']}\n")
        if result.get("removed_dir"):
            sys.stdout.write(f"  removed: {result['removed_dir']}\n")
        if result.get("error_code"):
            sys.stdout.write(f"  error_code: {result['error_code']} {result.get('message', '')}\n")
    return int(result.get("exit_code", svg_audit.EXIT_OK))


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="svg_preview_sanitize.py", description="Isolated SVG preview sanitizer.")
    sub = p.add_subparsers(dest="subcommand", required=True)

    sp = sub.add_parser("sanitize-preview", help="Produce a sanitized copy inside OS temp.")
    sp.add_argument("source", nargs="?", help="Source SVG file path.")
    sp.add_argument("--stdin", action="store_true", help="Read SVG bytes from stdin.")
    sp.add_argument("--stdin-name", default="<stdin>")
    sp.add_argument("--out-dir", default=None, help="Dedicated subdirectory inside OS temp.")
    sp.add_argument("--workspace-root", default=None)
    sp.add_argument("--allow-w3c-doctype-strip", action="store_true")
    sp.add_argument("--json", action="store_true")

    sc = sub.add_parser("cleanup", help="Remove an ephemeral preview directory created by sanitize-preview.")
    sc.add_argument("temp_dir", help="Ephemeral preview directory to remove.")
    sc.add_argument("--workspace-root", default=None)
    sc.add_argument("--json", action="store_true")
    return p


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = _build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        code = exc.code if isinstance(exc.code, int) else svg_audit.EXIT_USAGE
        return svg_audit.EXIT_OK if code == 0 else svg_audit.EXIT_USAGE

    if args.subcommand == "sanitize-preview":
        try:
            if args.stdin:
                raw = svg_audit._read_stdin_bounded(svg_audit.MAX_INPUT_BYTES)
                label = args.stdin_name
            elif args.source:
                resolved = svg_audit.resolve_contained_path(
                    args.source, args.workspace_root, must_exist=True, expect_file=True
                )
                svg_audit.check_extension_allowed(resolved, allowed_exts={".svg"})
                raw = svg_audit.read_bounded_bytes(resolved, svg_audit.MAX_INPUT_BYTES)
                label = resolved
            else:
                return svg_audit.EXIT_USAGE
        except svg_audit.AuditAbort as exc:
            res = {
                "schema_version": svg_audit.SCHEMA_VERSION,
                "tool": TOOL_NAME,
                "subcommand": "sanitize-preview",
                "status": "BLOCKED_PRECONDITION",
                "error_code": exc.error_code,
                "exit_code": svg_audit.EXIT_BLOCKED,
                "source_file": args.source or args.stdin_name,
                "sanitized_preview_path": None,
                "source_mutated": False,
                "message": exc.message,
            }
            return _emit(res, args.json)

        res = sanitize_preview_bytes(
            raw,
            source_label=label,
            out_dir=args.out_dir,
            workspace_root=args.workspace_root,
            allow_w3c_doctype_strip=args.allow_w3c_doctype_strip,
        )
        return _emit(res, args.json)

    if args.subcommand == "cleanup":
        res = cleanup_preview_dir(args.temp_dir, workspace_root=args.workspace_root)
        return _emit(res, args.json)

    return svg_audit.EXIT_USAGE


if __name__ == "__main__":
    raise SystemExit(main())
