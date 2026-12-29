# ICONOGRAPHY — Standalone macOS (`darwin`) Native Validation Guide

**Target Platform:** macOS 13+ (`x86_64` or `arm64`, APFS local volume)  
**Expected Outcome Status Before Execution:** `NOT_TESTED` *(Never infer macOS pass from Linux results.)*

---

## 1. Prerequisites
1. Mac host running macOS on an **APFS** volume where `/var` resolves to `/private/var` (`realpath /var` -> `/private/var`).
2. **Non-root standard macOS user** (required so `0o555` directory permission tests trigger real `EACCES` errors cleanly).
3. Python `>= 3.10.3` (`python3 --version`). Zero `pip` packages required.
4. Extracted clean copy of ICONOGRAPHY source with zero `__pycache__/` or `.DS_Store` inside `iconography/`.

## 2. Environment Record Capture
Run from repo root in Terminal:
```bash
python3 -B -c "
import json, platform, pyexpat, os, pathlib
print(json.dumps({
  'os': platform.system(),
  'mac_ver': platform.mac_ver(),
  'arch': platform.machine(),
  'python': platform.python_version(),
  'expat': pyexpat.EXPAT_VERSION,
  'uid': os.geteuid(),
  'var_realpath': os.path.realpath('/var'),
  'cwd': os.getcwd(),
}, indent=2))
" | tee /tmp/mac_env_record.json
```

## 3. Exact Execution Commands
Run from repo root in Terminal:
```bash
# 1. Full test suite (executes all macOS darwin tests; only Windows nt tests skip)
python3 -B -W error::SyntaxWarning -m unittest discover -s tests -v | tee /tmp/mac_unittest_full.txt

# 2. Native macOS tests specifically (zero skipped macOS tests)
python3 -B -W error::SyntaxWarning -m unittest \
  tests.test_svg_audit.TestEngineeringDiffOutlineBatchAndCLI.test_native_macos_var_symlink_canonicalization \
  tests.test_svg_stage.TestSvgStage.test_native_macos_stage_canonicalization_and_cleanup \
  tests.test_native_os_validation.TestNativeMacOSValidation -v

# 3. Suite & fixture integrity check
python3 -B tests/benchmark_harness.py --validate-suite

# 4. Deterministic bundle build parity
python3 -B tools/build_dist.py --check-only
python3 -B tools/build_dist.py --out-dir /tmp/mac_dist_out
shasum -a 256 /tmp/mac_dist_out/iconography.zip /tmp/mac_dist_out/iconography-lite.md
```

## 4. Expected Outputs
- **Unit suite:** Zero `FAIL` / zero `ERROR`. All `6` macOS-targeted tests pass (`2` baseline + `4` native-OS validation); only the `6` Windows-targeted tests report `skipped`.
- **`/var` Canonicalization:** Temp paths allocated under `/var/folders/...` resolve cleanly to `/private/var/folders/...` with zero false-positive `PATH_VIOLATION` rejections in `svg_audit`, `svg_stage`, and `svg_preview_sanitize`.
- **SHA-256 Parity (`tools/build_dist.py`):**
  - `iconography.zip` = `e541e09ea297099759e10bd15017d9b419765649249c2559e1d92edbe107627c` (`144,391` bytes)
  - `iconography-lite.md` = `0316696ad839bd3d497fcdde19b5d3542fb8343cbc17545aa4aaa2b133659275` (`109,182` bytes)

## 5. Failure Interpretation
- **`test_macos_non_root_readonly_dir_eacces_rollback` skipped:** You ran as `root` (`sudo`). Re-run as normal unprivileged macOS user (`uid != 0`).
- **`.DS_Store` failure in `build_dist.py`:** Finder opened `iconography/` and wrote `.DS_Store`. Remove `.DS_Store` (`find iconography -name .DS_Store -delete`) and confirm `tools/build_dist.py --check-only` returns `STATICALLY_CHECKED`.
- **`PATH_VIOLATION` on `/var/folders/...` temp dir:** Indicates regression in `realpath()` canonicalization inside `resolve_contained_path()`.

## 6. Security Symlink, Preview Cleanup & ACL Rollback Probes
Verify standalone CLI execution outside repo on APFS:
```bash
mkdir -p /tmp/ico_mac_ws /tmp/ico_mac_outside
printf '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><script>alert(1)</script><circle cx="12" cy="12" r="6"/></svg>' > /tmp/ico_mac_ws/dirty.svg
ln -s /tmp/ico_mac_outside /tmp/ico_mac_ws/escape_dir
python3 -B iconography/scripts/svg_audit.py check --workspace-root /tmp/ico_mac_ws /tmp/ico_mac_ws/escape_dir/x.svg --json
# Expect exit 3, error_code = PATH_VIOLATION
python3 -B iconography/scripts/svg_preview_sanitize.py sanitize-preview --workspace-root /tmp/ico_mac_ws /tmp/ico_mac_ws/dirty.svg --json
# Expect exit 0, re_audit_verdict = CLEAN, caveat = sanitized-copy; record ephemeral_out_dir then run cleanup!
```

## 7. Packaging Parity Checks
Verify `/tmp/mac_dist_out/CHECKSUMS.sha256` matches Linux `dist/CHECKSUMS.sha256` byte-for-byte, extract `/tmp/mac_dist_out/iconography.zip` to `/tmp/mac_zip_extract` and run `python3 -B /tmp/mac_zip_extract/iconography/scripts/svg_audit.py --help` (`exit 0`), and confirm Finder `.DS_Store` files are blocked if injected into a copy of `iconography/`.

## 8. Evidence Capture Requirements
Save all outputs into `docs/architecture/validation/external-validation/evidence/macos/`:
1. `mac_env_record.json`
2. `mac_unittest_full.txt`
3. `mac_build_hashes.txt`
4. `mac_cli_security_probes.txt`

## 9. Cleanup After Testing
```bash
rm -rf /tmp/mac_dist_out /tmp/ico_mac_ws /tmp/ico_mac_outside /tmp/mac_zip_extract /tmp/mac_env_record.json /tmp/mac_unittest_full.txt
find . -name "__pycache__" -o -name "*.pyc" -o -name ".DS_Store"
# Expect empty output
```
