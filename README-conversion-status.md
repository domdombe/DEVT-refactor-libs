# Conversion status of the libraries

Last updated: 2027-01-02 10:06:21 UTC

Where each library stands in its conversion to the DEVT cmake framework, and what is left
for the owner. The detail of each library is in its own `README-initial_findings.md`.

## Content

| Section | What it holds |
|---|---|
| [Libraries](#libraries) | One row per repository |
| [Owner actions](#owner-actions) | What only the owner can do |
| [Framework changes made for the conversion](#framework-changes-made-for-the-conversion) | Changes in `DEVT-cmake-framework` |
| [Not verified for any library](#not-verified-for-any-library) | What was never run |

## Libraries

`build.sh` columns: whether `sh ./build.sh -c clang` and `sh ./build.sh -n` (GCC) run to the
end, as each library's own findings file records it. On 2026-12-20 every library except
`LIBS-swffrmlib` was built again with `build.sh -c clang`, in dependency order, against the
repaired `swfgenlib` and the current `LIB-sys` modules: all ran to the end (`LIB-swfscndirlib`
after its F35 fix).

| Repository | Converted | Clang | GCC | Open findings (decisions waiting) |
|---|---|---|---|---|
| `LIB-sys` (14 modules) | 2026-12-05 to 2026-12-16 | yes | yes | see each module |
| `LIB-swfgenlib` | 2026-12-03; repaired 2026-12-20 | yes | yes | F11, F28 to F31 |
| `LIB-swfanyoptlib` | 2026-12-03; repaired 2026-12-20 | yes | yes | F06, F17, F18 |
| `LIB-swfquelib` | 2026-12-15 | yes | yes | none |
| `LIB-swfmmglib` | 2026-12-15 | yes | yes | 4 Open, see its findings file |
| `LIB-swfregexplib` | 2026-12-15 | yes | yes | none |
| `LIB-swfpurgelib` | 2026-12-15; repaired 2026-12-20 | yes | yes | F16, F44, F45 |
| `LIB-uuidv4` | 2026-12-19 | yes | yes | none |
| `LIB-swfxmlstrlib` | 2026-12-19 | yes | yes | F14, F16 |
| `LIB-swfscndirlib` | 2026-12-19; F35 fixed 2026-12-20 | yes | yes | F15, F16, F17 |
| `LIB-swfavllib` | 2026-12-19 | yes | yes | none |
| `LIB-swfbtrlib` | 2026-12-19 | yes | yes | **To be retired** (owner, 2027-01-02): not built or installed any more; its one caller `LIB-sillib2` is to use a `std::map`. F13 to F17 left. See its `README-refactoring.md` |
| `LIB-swfenv2lib` | 2026-12-19 | yes | yes | F06, F07, F08, F09 |
| `LIB-sysntwlib` | 2026-12-19 | yes | yes | F26 to F34 |
| `LIB-swfruncmdlib` | 2026-12-19 | yes | yes | F21 to F24 |
| `LIB-snmplib` | 2026-12-19 | yes | yes | F21 to F24 |
| `LIB-swiftlib` | 2026-12-19 | yes | yes | F11 to F17 |
| `LIBS-scram` (2 modules) | 2026-12-20 | yes | yes | C04 to C07; `swfscramclib` F10, F11; `swfscramdlib` F11 |
| `LIBS-unobf` | 2026-12-20 | yes | yes | F09 to F13, F19 |
| `LIB-swfmotd` | 2026-12-20 | yes | yes | F07, F08, F09 |
| `LIBS-swffrmlib` | 2026-12-20 | **no** | **no** | F01 (blocked by `swfossllib`), F03, F15 to F17, F19 to F21, F30 |

`LIBS-swffrmlib` stops at the configure step of `lib-debug`: `swfossllib` has no Linux
library. With stand-in headers, everything compiles and the tests of the seven frame types
that do not need it pass; the sample does not link.

## Owner actions

| Action | Why |
|---|---|
| Run `e.sh` in `LIBS-scram` | `swfscramclib/src.tar.aes` and `swfscramdlib/src.tar.aes` are older than the repaired sources |
| Run `encode.sh` in `LIBS-swffrmlib` | `src.tar.aes` is older than the nine repaired sources |
| Provide `swfossllib` for Linux, and decide where OpenSSL is found | `LIBS-swffrmlib` F01 and F03 |
| Decide the "Open: a decision" findings | Listed per library above |
| Commit | Git is never run by the conversion |

The framework fix of 2026-12-20 is installed in `/opt/devtools`: done.

## Framework changes made for the conversion

| Date | Change |
|---|---|
| 2026-12-16 | cppcheck handles the headers of `REF_LIBS` itself: no `DEV_CPPCHECK_EXTRA_ARGS` block in the libraries |
| 2026-12-20 | `DevSanitizers.cmake`: `-fno-sanitize=vptr` in the GCC `TSAN` profile only. It removes the race GCC's ThreadSanitizer and UBSan reported between their own runtimes; the work-around was taken out of `LIB-swfquelib`, `LIB-uuidv4`, `LIB-swfbtrlib`, `LIB-swfenv2lib` and `LIB-swfscndirlib` |
| 2026-12-26 | The include files of the previous builds are no longer installed: `INC_DIR` and the `inc/` install rule are removed from `DevTargets.cmake` and `DevInstall.cmake`, and `$DEV_REFDIR` has no `inc/` directory. Every `inc/` of a library was moved to its `legacy/` (`legacy/<module>/inc/` for a module of `LIB-sys` or `LIBS-scram`), and the hand-written `inc/` install rules of `LIB-sys` and four of its modules were removed |

## Not verified for any library

- Doxygen (`build_doc.sh`), the `profile` preset, macOS and Windows.
- No caller of the converted libraries outside their own tests and samples was built.
