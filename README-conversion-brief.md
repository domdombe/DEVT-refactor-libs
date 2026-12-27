# Conversion brief: one library to the DEVT cmake framework

Last updated: 2026-12-26 06:01:40 UTC

The brief given to each conversion agent on 2026-12-19 and 2026-12-20, one agent per
library, on top of the skill `cmake-framework-lib-conversion` (in `DEVT-skills`). It records
how the libraries after `LIB-swfquelib` and `LIB-swfregexplib` were converted and repaired,
so that the next conversion is done the same way.

`<scratch>` stands for the private scratch directory of the session that ran the conversion;
it is not kept.

## Content

| Section | What it holds |
|---|---|
| [Role](#role) | What one agent does |
| [Private environment](#private-environment) | Where it validates |
| [Rules](#rules) | What always applies |
| [Phase A: structure](#phase-a-structure) | The conversion of the layout, with the decisions already taken |
| [Phase B: repair](#phase-b-repair) | The code changes until `build.sh` runs to the end |
| [No known answer](#no-known-answer) | When to stop or leave a point open |
| [Files](#files) | The README files and their checks |
| [End state and report](#end-state-and-report) | What is left behind, what is reported |
| [Libraries holding secrets](#libraries-holding-secrets) | Extra rules used for `LIBS-scram`, `LIB-swfmotd`, `LIBS-unobf`, `LIBS-swffrmlib` |

## Role

One agent converts ONE library repository under `/home/devuser/dev`, named in its prompt,
exactly the way `LIB-swfquelib` and `LIB-swfregexplib` were done: skill text, their findings
files, build files and READMEs. It works directly, starts no other agent and asks no question.

## Private environment

Never the real `DEV_REFDIR`, never a change in `/opt/devtools`:

```bash
export DEV_DEVTROOTDIR=<scratch>/devt          # copy of DEVT-cmake-framework/to_install
cp -a <base ref named in the prompt> <scratch>/ref-<lib>
export DEV_REFDIR=<scratch>/ref-<lib>
```

The base reference directory holds `BLDREF/linux/rhel8` plus every library already converted
that the library needs (see `README-LIB-hierarchy.md` for the order). Validation runs on a
private copy of the repository (`<scratch>/w-<lib>`, copied without `.git`); no
`cmake-build-*` directory is ever left in the repository itself. Every build and test command
runs under `timeout`.

## Rules

- Never run git, not even read-only commands.
- Only the agent's own repository is touched.
- Nothing is deleted: superseded files go to `legacy/`.
- A finding about ANOTHER library is not written anywhere by the agent: it goes into its
  final report.

## Phase A: structure

Skill Steps 2 to 6: `legacy/`, `legacy/inc/` (the `*.mk` and `*.cmake` moved from `def/`), the template files
(`CMakePresets.json`, `build.sh`, `build_doc.sh`, `.editorconfig`, `.clang-tidy`, `version`
`01.00.00`, from `DEVT-cmake-framework/to_install/lib` or a converted library), the new
`CMakeLists.txt`, `unit_test/`, `fuzz/`, `sample/` (the former test program directory),
the `.gitignore` entries and the READMEs.

Decisions already taken (not asked again):

| Topic | Decision |
|---|---|
| Language | C++23 |
| Version | `01.00.00` |
| `sys2lib` | Replaced by the `LIB-sys` modules (skill `map_from-sys2lib-to-syslib`) |
| `mmglib` users | Skill `map_from-mmglib-to-TC_MMG` |
| `def/*.mk`, `def/*.cmake` | Moved to `legacy/inc/` (a module of a container: `legacy/<module>/inc/` of the root). Since 2026-12-26 there is no `inc/` directory and nothing of it is installed |
| cppcheck | No `DEV_CPPCHECK_EXTRA_ARGS` block: the framework handles it since 2026-12-16 |
| GCC TSan and UBSan `vptr` | No work-around in the library: the framework handles it since 2026-12-20 |

## Phase B: repair

As the owner asked for every earlier library ("proceed", "fix the bug", "create a
unit_test", "sample uses the EXIT_ codes", "resolve Fxx"): the code on disk is changed so that
`sh ./build.sh -c clang` and `sh ./build.sh -n` (default GCC) run to the end.

- Includes and calls moved to the `LIB-sys` modules.
- clang-tidy and cppcheck findings resolved: no blanket suppression; a `NOLINT` only with a
  reason.
- Confirmed bugs corrected, each confirmed first with a small program or a test.
- Null pointers tested.
- Real unit tests, a fuzz target with seeds, and a sample that checks its results and ends
  with `EXIT_SUCCESS` or `EXIT_FAILURE`.
- Code follows `c-c-guidelines`: explicit comparisons, no bare `!`, code written out.
- Every behaviour change carries a `[Claude Code <date>]` comment; mechanical changes are
  summarised once at the top of the source.
- The public API and behaviour are kept unless a correction needs otherwise; every
  caller-visible change is listed in a "What changes for a caller" section of the findings
  file.

## No known answer

When a point needs a decision of the owner that has no equivalent in the earlier libraries
(removing or redesigning an API, a dependency that exists nowhere, sources that cannot be
read, a behaviour whose intent cannot be told), the agent does NOT decide it:

- if the build can still be brought to the end without it, it records "Open: a decision"
  and goes on;
- if it cannot, it stops work on the library there, leaves the repository consistent
  (structure converted, findings file written, saying where and why it stops) and reports.

## Files

- `README-LIB-<name>.md`, and `README.md` derived from it (without `## Content` and
  `## Legacy`).
- `sample/README-lib-sample.md`.
- `README-initial_findings.md`, with the layout of the one of `LIB-swfquelib`: history table,
  states Closed / Accepted / Open, validation context, result of each step, the three
  finding sections, `F01`, `F02`, ... numbering.
- Stamped and checked with `DEVT-skills/rhel_shell/scripts/stamp_readme.sh` and
  `check_readme.sh`.
- The result is compared with `LIB-swfregexplib` (skill Step 5).

## End state and report

- The repository is identical to the validated copy (`diff -r`, build directories
  excluded).
- The library is installed in `<scratch>/ref-<lib>` by `build.sh`, or by hand when it stops
  (said so).

Final report, plain text, short:

1. does `build.sh` run to the end with Clang and with GCC, else where and why it stops;
2. the `REF_LIBS` and `INCLUDE_DIRS` a user of the library must write;
3. the caller-visible changes;
4. the findings left Open and the decisions waiting;
5. the findings about other libraries;
6. anything not verified.

## Libraries holding secrets

Added for `LIBS-scram`, `LIB-swfmotd`, `LIBS-unobf` and `LIBS-swffrmlib`, whose sources are
kept encrypted in git (`*.tar.aes`, `encode.sh` / `decode.sh`, `e.sh` / `d.sh`):

- No key value, scrambled byte or clear secret text is copied into a README, findings file,
  test, seed corpus, log kept in the repository or report: it is described, not quoted.
- Every decoded file stays at the path the `.gitignore` and the encode/decode scripts
  expect; no move may make a decoded file committable. A decoded `old/` directory that the
  archive holds stays in place rather than going to `legacy/` in clear.
- The `*.aes` archives are not regenerated (no passphrase): the agent lists the stale ones,
  and the owner runs the encode step.
- The scrambling method is not changed and its output stays identical: proved with a
  before/after comparison against a copy of the original code. A weakness is recorded as
  "Open: a decision", in neutral terms.
- New tests check properties and round trips with their own data, never with the real keys
  or values.
