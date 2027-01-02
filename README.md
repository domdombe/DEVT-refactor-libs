# DEVT-refactor-libs

Last updated: 2027-01-01 05:48:50 UTC

Everything about the processing of the library refactoring: the conversion of the `LIB-*`
and `LIBS-*` repositories to the DEVT cmake framework, their dependency hierarchy, and the
state of the work. The skills used live in `DEVT-skills`, the framework in
`DEVT-cmake-framework`; the findings of each library stay in its own repository
(`README-initial_findings.md`).

| Path | Content |
|---|---|
| `README-LIB-hierarchy.md` | The dependency hierarchy of the libraries: levels, direct dependencies, build and install order |
| `README-conversion-status.md` | Where each library stands, what is left for the owner |
| `README-conversion-brief.md` | The brief each conversion agent followed, on top of the skill |
| `README-platform-dependencies.md` | What depends on the architecture or the operating system in each repository, and which projects could benefit from `LIB-sys`; tracked during the refactoring |
| `scripts/platform_scan.py` | The scan behind it: platform tests and headers of the operating system, per repository or per file |
| `scripts/lib_hierarchy.py` | Computes the hierarchy from the `REF_LIBS` of each library |
