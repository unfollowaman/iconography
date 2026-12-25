# ICONOGRAPHY — Standalone Windows (`nt`) Native Validation Guide

**Target Platform:** Windows 10 / 11 (`x64` or `arm64`, NTFS local volume)  
**Expected Outcome Status Before Execution:** `NOT_TESTED` *(Never infer Windows pass from Linux or mocked tests.)*

---

## 1. Prerequisites
1. Windows 10 or 11 host on an **NTFS** drive (not FAT32/exFAT or network UNC share for junction tests).
2. Python `>= 3.10.3` (`py -3 --version` or `python --version`). Zero third-party `pip` packages required.
3. Extracted or synced clean copy of the ICONOGRAPHY repository root (`C:\work\iconography`), ensuring `.git/` is clean and no `__pycache__/` exists before starting.
4. Standard user account (with NTFS junction creation capability via `cmd /c mklink /J`; Developer Mode or standard user privileges supporting directory junctions — note `mklink /J` normally does not require Administrator elevation on Windows 10/11).

## 2. Environment Record Capture
Run from repo root in PowerShell and save output verbatim:
```powershell
$env_info = [ordered]@{
  timestamp = (Get-Date).ToString("o")
  os = [System.Environment]::OSVersion.VersionString
  architecture = $env:PROCESSOR_ARCHITECTURE
  python = (python -B --version)
  expat = (python -B -c "import pyexpat; print(pyexpat.EXPAT_VERSION)")
  fs_type = (Get-Volume -DriveLetter ((Get-Location).Drive.Name)).FileSystem
}
$env_info | ConvertTo-Json -Depth 3 | Tee-Object -FilePath "$env:TEMP\win_env_record.json"
```

## 3. Exact Execution Commands
Run from repo root in PowerShell:
```powershell
# 1. Full test suite (executes all Windows nt tests; only macOS darwin tests skip)
python -B -W error::SyntaxWarning -m unittest discover -s tests -v

# 2. Native OS test classes specifically (zero skipped Windows tests)
python -B -W error::SyntaxWarning -m unittest tests.test_svg_audit.TestEngineeringDiffOutlineBatchAndCLI.test_native_windows_junction_and_reserved_name tests.test_svg_stage.TestSvgStage.test_native_windows_stage_reserved_and_junction_blocked tests.test_native_os_validation.TestNativeWindowsValidation -v

# 3. Suite & fixture integrity check
python -B tests/benchmark_harness.py --validate-suite

# 4. Build check & cross-OS deterministic bundle parity
python -B tools/build_dist.py --check-only
python -B tools/build_dist.py --out-dir "$env:TEMP\win_dist_out"
Get-FileHash "$env:TEMP\win_dist_out\iconography.zip", "$env:TEMP\win_dist_out\iconography-lite.md" -Algorithm SHA256
```

## 4. Expected Outputs
- **Unit suite:** Zero `FAIL` / zero `ERROR`. All `6` Windows-targeted tests pass (`2` baseline + `4` native-OS validation); only the `6` macOS-targeted tests (`2` baseline + `4` native-OS) report `skipped`.
- **SHA-256 parity (`tools/build_dist.py`):**
  - `iconography.zip` SHA-256 = `cefe75fb61b7d66ee2a426c95deddf9c7d663e80bb1fc8c82a025ccda9bac5d4` (`130,433` bytes)
  - `iconography-lite.md` SHA-256 = `0316696ad839bd3d497fcdde19b5d3542fb8343cbc17545aa4aaa2b133659275` (`109,182` bytes)

## 5. Failure Interpretation
- **`mklink /J` permission denied or non-NTFS volume:** Re-run on local `C:\` NTFS folder; if organization Group Policy blocks junctions, capture policy restriction explicitly (`BLOCKED`) without faking results.
- **`iconography-lite.md` hash differs on Windows:** Verify git `core.autocrlf` did not silently corrupt input file formatting, though `tools/build_dist.py` normalizes `\r\n -> \n` deterministically when building Lite bundles; `.zip` payload mismatch indicates repo source divergence.
- **`PATH_VIOLATION` missing on trailing spaces or reserved names:** Escalate immediately as critical security/path regression (`SAFE-07`).

## 6. Security Path, Symlink, ACL & Rollback Checks (Manual CLI Verification)
Execute in isolated scratch temp directories outside the repo:
```powershell
$ws = New-Item -ItemType Directory -Path "$env:TEMP\ico_win_ws" -Force
$out = New-Item -ItemType Directory -Path "$env:TEMP\ico_win_out" -Force
'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="10" height="10"/></svg>' | Out-File "$out\secret.svg" -Encoding utf8NoBOM
cmd /c mklink /J "$ws\junc" "$out"
python -B iconography\scripts\svg_audit.py check --workspace-root "$ws" "$ws\junc\secret.svg" --json
# Expect exit code 3, error_code = PATH_VIOLATION
python -B iconography\scripts\svg_audit.py check --workspace-root "$ws" "$ws\COM1 .svg" --json
# Expect exit code 3, error_code = PATH_VIOLATION
```

## 7. Packaging Parity Checks
Confirm `dist/CHECKSUMS.sha256` from `%TEMP%\win_dist_out` matches Linux `dist/CHECKSUMS.sha256` byte-for-byte, and extract `win_dist_out\iconography.zip` into `%TEMP%\win_zip_extract` to run `python -B %TEMP%\win_zip_extract\iconography\scripts\svg_audit.py --help` (`exit 0`).

## 8. Evidence Capture Requirements
Save all outputs into `docs/architecture/validation/external-validation/evidence/windows/`:
1. `win_env_record.json` (OS build, Python, Expat, NTFS verification).
2. `unittest_windows_full.txt` (complete `-v` stdout/stderr).
3. `windows_build_hashes.txt` (`Get-FileHash` output + `--check-only` JSON).
4. `windows_cli_security_probes.txt` (`mklink /J` + `COM1 .svg` JSON responses).

## 9. Cleanup After Testing
```powershell
Remove-Item "$env:TEMP\win_dist_out", "$env:TEMP\ico_win_ws", "$env:TEMP\ico_win_out", "$env:TEMP\win_zip_extract", "$env:TEMP\win_env_record.json" -Recurse -Force -ErrorAction SilentlyContinue
Get-ChildItem -Path . -Recurse -Directory -Filter "__pycache__"
# Expect empty (zero bytecode written)
```
