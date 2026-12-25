# ICONOGRAPHY — Native Windows & macOS Validation Package (`Workstream C`)

**Purpose:** Document every OS-gated native test (`4` protected baseline + `8` supplemental OS gap tests), identify real filesystem/permission/packaging coverage gaps, and provide standalone execution guides for Windows (`nt`) and macOS (`darwin`).

---

## 1. Existing `4` Skipped Native OS Tests (Protected Phase 3A Baseline)

Because container verification executes on `Linux 4.19.0-gvisor x86_64`, the following `4` tests in protected Phase 3A suites skip cleanly with `unittest.skipUnless`:

| # | Test File & Symbol | Platform Guard | Exact Mechanism Exercised on Target OS |
| :-: | :--- | :---: | :--- |
| 1 | `tests/test_svg_audit.py:557` (`test_native_windows_junction_and_reserved_name`) | `os.name == "nt"` | Creates real NTFS junction (`cmd /c mklink /J`) escaping workspace and verifies `svg_audit` rejects it with `rc=3 PATH_VIOLATION`. |
| 2 | `tests/test_svg_stage.py:733` (`test_native_windows_stage_reserved_and_junction_blocked`) | `os.name == "nt"` | Blocks NTFS junction staging dir (`PATH_VIOLATION`) and rejects Windows reserved device filename `COM1.svg` (`PATH_VIOLATION`). |
| 3 | `tests/test_svg_audit.py:570` (`test_native_macos_var_symlink_canonicalization`) | `sys.platform == "darwin"` | Audits temp workspace file across APFS `/var -> /private/var` firmlink/symlink cleanly (`rc=0 CLEAN`). |
| 4 | `tests/test_svg_stage.py:755` (`test_native_macos_stage_canonicalization_and_cleanup`) | `sys.platform == "darwin"` | Executes full `stage-validate` -> `commit` -> `cleanup-stage` lifecycle under `/var` temp canonicalization on APFS (`rc=0`). |

---

## 2. Coverage Gap Analysis & `tests/test_native_os_validation.py` (`8` New Native OS Tests)

While `4` baseline tests exercise basic junctions and `/var` canonicalization, independent inspection identified real OS-specific behavioral gaps not yet exercised natively — now automated inside the unprotected [`tests/test_native_os_validation.py`](../../../../../tests/test_native_os_validation.py) module without altering protected Phase 3A tests:

| OS | Genuine Coverage Gap Identified | New Native Test Method |
| :--- | :--- | :--- |
| **Windows (`nt`)** | `svg_preview_sanitize` trailing spaces/dots & padded reserved stems (`COM1 .svg`) | `test_windows_trailing_space_dot_reserved_stems_and_sanitize_preview` |
| **Windows (`nt`)** | Case-insensitive NTFS collision (`Icon.svg` vs `icon.svg`) overwriting protected target without `allow_overwrite` | `test_windows_ntfs_case_collision_and_toctou_safety` |
| **Windows (`nt`)** | Read-only Win32 attribute (`S_IREAD`) mid-batch write failure triggering `IO_COMMIT_ABORTED` (`rc=5`) rollback | `test_windows_readonly_attribute_rollback` |
| **Windows (`nt`)** | `CRLF` source checkout & Win32 filesystem attributes vs byte-identical `dist/iconography.zip` & `dist/iconography-lite.md` SHA-256 parity | `test_windows_build_dist_sha256_parity` |
| **macOS (`darwin`)** | `svg_preview_sanitize.py` temp isolation + sentinel `cleanup` under APFS `/var -> /private/var` | `test_macos_var_symlink_preview_sanitize_and_cleanup` |
| **macOS (`darwin`)** | APFS Unicode NFC/NFD normalization + real `os.symlink` workspace escape rejection (`rc=3 PATH_VIOLATION`) | `test_macos_apfs_unicode_nfc_and_workspace_symlink_escape` |
| **macOS (`darwin`)** | Non-root `0o555` directory `EACCES` abort (`rc=5 IO_COMMIT_ABORTED`) + compensating restore | `test_macos_non_root_readonly_dir_eacces_rollback` |
| **macOS (`darwin`)** | Native macOS `tools/build_dist.py` byte-identical ZIP & Lite SHA-256 parity | `test_macos_build_dist_sha256_parity` |

---

## 3. Standalone Execution Guides

- [`windows-native-guide.md`](./windows-native-guide.md) — Step-by-step native Windows 10/11 validation instructions.
- [`macos-native-guide.md`](./macos-native-guide.md) — Step-by-step native macOS APFS validation instructions.
