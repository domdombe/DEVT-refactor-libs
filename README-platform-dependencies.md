# Platform dependencies of the repositories

Last updated: 2027-01-02 11:34:27 UTC

What depends on the architecture or the operating system in each repository, tracked during
the refactoring. `LIB-sys` exists to hide the architecture and the operating system from the
other projects; `H-global` holds the types and constants that go with it. The rule is H5.1
of the skill `c-c-guidelines` (`DEVT-skills/c_cpp`), decided by the owner on 2027-01-01.

## The one set of names

| Name | Meaning | Set by |
|---|---|---|
| `LINUX` | Linux | the DEVT cmake framework |
| `MACOS` | macOS | the framework |
| `WINDOWS` | Windows | the framework |
| `UNIX` | any POSIX system, true with `LINUX` and with `MACOS` | to be derived once in `global.hpp` of `H-global` |

`WIN32` is to be written `WINDOWS`; the code for `SOLARIS` goes to `legacy/`.

## How this file is kept

The counts come from `scripts/platform_scan.py` (sources and headers, `legacy/` and the build
trees left out):

```bash
python3 -B DEVT-refactor-libs/scripts/platform_scan.py            # one line per repository
python3 -B DEVT-refactor-libs/scripts/platform_scan.py /home/devuser/dev files   # one line per file
```

A refactoring run (skill `lib-app-refactoring`, Inventory) reads the hits of its repository and
fills the two last columns of its row. A count alone says a header is included, not what the
code does with it.

## State on 2027-01-01, first scan

The framework sets `LINUX`, `MACOS` and `WINDOWS`. It sets neither `WIN32` nor `UNIX`: on
Windows no `WIN32` branch of the code would be taken, and `UNIX` is only ever true through
`LINUX || UNIX`. Nothing is harmonised yet.

Lines of platform tests, all repositories: `LINUX` 53, `UNIX` 49, `WIN32` 31, `MACOS` 17,
`SOLARIS` 5, `WINDOWS` 0.

### Where the platform code belongs

| Repository | Files with a platform test | Names not of the set | Files with a header of the operating system | Read in a run | To do |
|---|---|---|---|---|---|
| `H-global` | 1 (`global.hpp`) | `WIN32` 1 | 0 | No | Derive `UNIX`; `WIN32` to `WINDOWS`; `<cstdint>` is included under `LINUX`, `UNIX` or `MACOS` only |
| `LIB-sys` | 27 | `WIN32` 25, `SOLARIS` 4 | 30 | In progress, module by module | See the table of its modules |

### The modules of LIB-sys

| Module | Files with a platform test | Files with a header of the operating system | Read in its run |
|---|---|---|---|
| `def` (shared headers) | 0 | 1 | No |
| `syserrlib` | 0 | 0 | 2026-12-31: one empty `WIN32` block removed |
| `sysmmlib` | 0 | 0 | 2026-12-31: empty platform blocks removed |
| `sysclistlib` | 0 | 0 | 2026-12-31: empty platform blocks removed |
| `systmlib` | 1 | 2 | Run in progress |
| `sysenvlib` | 1 | 3 | 2027-01-01 (phase 2, cycle 4): one block `#if defined ( UNIX )` ending with `#error` in `src/sysenv.cpp`, `p_GetEnv` by `LINUX` / `MACOS`; empty `WIN32` blocks removed; `IsSolaris()` to `legacy/`, `IsMACOSX()` renamed `IsMacOS()`; headers of the operating system in the source, the unit test and the golden driver (pipe as standard input) |
| `sysstatvfslib` | 1 | 2 | 2027-01-02 (phase 2, cycle 4): one block `#if defined ( UNIX )` ending with `#error`, `statvfs()` on every platform, a `static_assert` for 64-bit counters on Linux; the header of the operating system in the source and in the unit test |
| `sysrandlib` | 1 | 1 | 2027-01-02 (phase 2, cycle 4): one block `#if defined ( UNIX )` ending with `#error`; `getrandom()` on Linux, `getentropy()` on macOS, `#error` for the others |
| `tracelib` | 0 | 2 | No |
| `sysuglib` | 5 | 5 | No |
| `sysfdlib` | 6 | 3 | No |
| `sysloglib` | 2 | 2 | No |
| `sysmntlib` | 2 | 0 | No |
| `sysshmlib` | 1 | 4 | No |
| `sysprclib` | 5 | 6 | No |

### The projects that could benefit from LIB-sys

They test the platform or include a header of the operating system themselves. The last two
columns are filled when the files are read: what the code does with the operating system,
and the function of `LIB-sys` that would do it, or "none yet".

| Repository | Files with a platform test | Names | Files with a header of the operating system | Headers | What the code does | Function of LIB-sys |
|---|---|---|---|---|---|---|
| `LIB-sysntwlib` | 5 | `LINUX` 6, `UNIX` 6, `WIN32` 2, `SOLARIS` 1 | 10 | sockets (`sys/socket.h`, `netinet/in.h`, `arpa/inet.h`, `netdb.h`, `sys/select.h`, `sys/sockio.h`), `fcntl.h`, `unistd.h`, `sys/time.h`, `sys/types.h` | Not read yet | Not read yet |
| `LIB-swfenv2lib` | 2 | `LINUX` 2, `UNIX` 2, `WIN32` 1 | 2 | `unistd.h` | Not read yet | Not read yet |
| `LIB-swfgenlib` | 2 | `LINUX` 1, `MACOS` 1, `WIN32` 1 | 1 | `sys/types.h` | Not read yet | Not read yet |
| `LIB-swfmmglib` | 1 | `WIN32` 1 | 1 | `unistd.h` | Not read yet | Not read yet |
| `LIB-swfpurgelib` | 0 | | 3 | `fcntl.h`, `grp.h`, `pwd.h`, `sys/stat.h`, `sys/time.h`, `unistd.h` | Not read yet | Not read yet |
| `LIB-swfruncmdlib` | 0 | | 4 | `unistd.h` | Not read yet | Not read yet |
| `LIB-swiftlib` | 0 | | 3 | `sys/types.h`, `unistd.h` | Not read yet | Not read yet |
| `LIB-swfanyoptlib` | 0 | | 2 | `unistd.h` | Not read yet | Not read yet |
| `LIB-swfscndirlib` | 0 | | 1 | `sys/stat.h` | Not read yet | Not read yet |
| `LIB-uuidv4` | 0 | | 0 | | Until 2027-01-02: random bytes, thread id, process id and clock of Linux. Now nothing of the system | `TC_SYSRAND::Sysrand_GetRandomBytes` of `sysrandlib` |

The twelve other repositories have neither: `LIB-snmplib`, `LIB-swfavllib`, `LIB-swfbtrlib`,
`LIB-swfmotd`, `LIB-swfquelib`, `LIB-swfregexplib`, `LIB-swfxmlstrlib`, `LIBS-scram`,
`LIBS-swffrmlib`, `LIBS-unobf`, `APP-dsklout`, `APPS-SecFX`. They can still reach the operating
system through `LIB-sys` or another library: the scan does not see that.

## Harmonisation, step by step

| Date | What | State |
|---|---|---|
| 2027-01-01 | `H-global/data/global.hpp`: `UNIX` derived from `LINUX` or `MACOS`; a build that names no platform stopped by `#error`; `<cstdint>` for every platform; `WIN32` written `WINDOWS`; `UNIX` alone in place of `LINUX \|\| UNIX`; new constant `gk_appl_root_dir` (`/opt/` on every POSIX system, `/tmp/` on Windows) | Confirmed by the owner and **installed on RHEL 9 on 2027-01-01** (`$DEV_REFDIR/def/global`); not yet on RHEL 8, where `LIB-swfenv2lib` needs it to build |
| 2027-01-01 | In today's code `UNIX` tested alone meant "a Unix that is not Linux" (the former proprietary systems) in four places: with `UNIX` derived, Linux would have taken them. Settled one by one, each shown to the owner first | See the three rows below |
| 2027-01-01 | `LIB-sys/sysenvlib/src/sysenv.cpp`: the second `TC_SYSENV::p_GetPwd`, with `getpassphrase()` of Solaris, moved unchanged to `LIB-sys/legacy/sysenvlib/src/sysenv_p_GetPwd_other_unix.cpp` | Done; compiled code identical (GCC, Clang) |
| 2027-01-01 | `LIB-sysntwlib/src/sysenv_ntw.cpp` (branch `wrk`, allowed by the owner for this review only): the includes for `SOLARIS` and two static functions based on `ioctl()` moved unchanged to `LIB-sysntwlib/legacy/src/sysenv_ntw_other_unix.cpp` | Done; compiled code identical (GCC, Clang) |
| 2027-01-01 | `LIB-swfenv2lib` (branch `wrk`): the three rows of the rule table for the root directory (`LINUX` `/opt/`, `UNIX` `/APPL/`, `WIN32` `/tmp/`) replaced by one row that uses `gk_appl_root_dir`; `/APPL/` is no longer relevant and was dropped (owner); macOS gets `/opt/` (owner); the test adapted | Done; needs the new `global.hpp`; on Linux the compiled code of the source and of the test is identical against the former header |

Open after this step:

- `global.hpp`, on Windows with `BUILD_FOGDLL`: `GLOBALITEM` is defined a second time (the block tested `WIN32` and was never taken). For a decision.
- `LIB-sysntwlib` has no way to list the local addresses on macOS: its only version is under `LINUX`. A gap, for a decision.
- Six files of `LIB-sys` have a block under `LINUX || UNIX` and another under `MACOS` (`sysstatvfslib`, `sysprclib`, `sysshmlib`, `sysenvlib`, `systmlib`, `sysloglib`): a macOS build now enters both. To be read in phase 2 of each module.
- `WIN32` is still tested in the code (30 lines outside `global.hpp`), `SOLARIS` in 5.

Proof of 2027-01-01, Linux: every source of the repositories preprocessed with the former and the new
`global.hpp`: 235 give the same text; the three sources above were the only ones that differed, before
they were settled; 11 could not be preprocessed by the command (8 are written for a former interface and
do not build today, 3 fuzz targets need a header of their test directory).

Builds against the installed header, 2027-01-01, RHEL 9.9, without install (`-n`), GCC family then
Clang family:

| Repository | GCC family | Clang family |
|---|---|---|
| `LIB-swfenv2lib` (`build.sh`) | Success | Success |
| `LIB-sys` (`build_all.sh`, 14 modules) | Success | Success |
| `LIB-sysntwlib` (`build.sh`) | Failed at the fuzz step | Success |

The failure of `LIB-sysntwlib` does not come from the platform names (the compiled code of its source
is identical before and after). The fuzz target `fuzz_sysntwlib_roundtrip` found an input for which
it reports "TCP: the bytes sent do not arrive"; replayed five times, the input fails five times. A
finding of that library or of its fuzz target, for its own run: nothing was changed for it (the
branch is `wrk`, opened for the platform review only). The input is in
`cmake-build-clang-fuzz/fuzz/fuzz_sysntwlib_roundtrip/artifacts/` of the repository, a build tree
that the next build renews.

## Not verified

The scan looks for the names and the headers listed in the script; a platform dependency
written another way (a call without its header in the file, a compiler built-in, the size of a
type) is not seen. No build was made on macOS or Windows.
