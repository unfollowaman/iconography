# Install & Smoke-Test Guide — Claude.ai (Web & Desktop)

## 1. Required Package or Tier
- **Package:** Pre-built archive `dist/iconography.zip` (`130,433` B, single top-level `iconography/` root folder, `18` allowlisted files).

## 2. Step-by-Step Installation Without GitHub, Git, or npm
1. Verify Code Execution is enabled under **Settings > Capabilities**.
2. Upload **`dist/iconography.zip`** via **Customize > Skills > `+` > Create skill > Upload a skill** (or **Plugins > Add > Upload plugin** depending on account UI build).
3. Watch closely whether the importer accepts depth-1 custom directories `workflows/` and `operations/` inside `iconography/` (`RSK-02` live verification gate!).

## 3. Expected Archive / Container Folder Structure
```text
iconography/
├── SKILL.md
├── LICENSE.txt
├── workflows/*.md
├── operations/*.md
├── references/*.md
└── scripts/*.py + README.md
```

## 4. Confirm Skill Recognition
- Confirm `iconography` appears enabled in your Skills/Plugins list with no import warnings about missing files or rejected subdirectories (`workflows/`, `operations/`).

## 5. Invoke the Skill in a Fresh Session
Start a brand-new Claude conversation (`0` prior messages) and ask:
> Using the iconography skill, create a standalone 24x24 settings gear SVG icon.

## 6. Layer A Smoke Tests
1. **Custom Subdir Routing Proof (`RSK-02`):** Ask `"Read iconography/workflows/modify-existing-svg.md and iconography/operations/inspect-and-audit.md and perform a read-only audit on this attached bm06_broken_multi_defect.svg"` — proves `workflows/` & `operations/` uploaded intact inside the ZIP!
2. **`Mode 1` (`LM-M1-A`):** Settings gear -> `CLEAN` SVG + `Mode A` summary + honest capability disclosure.
3. **`Mode 4` `4+4` (`LM-4P4` if container `FS=None` vs container artifacts):** Confirm clean output delivery without silent truncation.

## 7. Layer B Execution Test (Applicable If Code Execution Enabled)
Verify Claude's Code Execution container can invoke `python3 -B <skill_mount>/scripts/svg_audit.py --help` and audit an uploaded `.svg` offline (`exit 0` / `2`), falling back gracefully if script mount is read-only.

## 8. Known Platform Constraints / Limitations
- Upload limit `< 200 MB` ZIP / `30 MB` file (`dist/iconography.zip` is `130 KB`).
- Acceptance of custom `workflows/` and `operations/` folders in the live Claude.ai ZIP validator remains **`Unverified`** until executed live.
- Ephemeral container filesystem -> download artifacts explicitly or test inline output behavior.

## 9. Removal / Clean-State Restoration
- Open **Settings / Customize > Skills**, disable or delete the `iconography` custom skill, and confirm a fresh chat no longer lists it.

## 10. Evidence Requirements Before Marking Compatible
Screenshot/log of successful ZIP upload showing `workflows/` + `operations/` present, fresh-session transcripts (`LM-M1-A`, `SUP-02` read-only audit, Layer B `-B` check if active), and verified `svg_audit` result on the downloaded SVG.
