# Library hierarchy: dependencies between the libraries

Last updated: 2027-01-02 11:34:42 UTC

## Content

| Section | What it holds |
|---|---|
| [How to read it](#how-to-read-it) | Where the data comes from, what a level means |
| [Base headers](#base-headers) | Header-only directories every library uses |
| [Levels](#levels) | Every library with its level |
| [Dependency tree](#dependency-tree) | The hierarchy as text, from the base upwards |
| [Direct dependencies](#direct-dependencies) | Per library: what it needs directly, who needs it |
| [Build and install order](#build-and-install-order) | The order that follows from the levels |
| [Not in the hierarchy](#not-in-the-hierarchy) | Repositories that are not libraries, missing libraries |

## How to read it

- **Source:** the `REF_LIBS` of the `dev_add_library()` call in the `CMakeLists.txt` of
  each library, as converted to the DEVT cmake framework. The tests, fuzz targets and
  samples are not counted. `scripts/lib_hierarchy.py` computes the levels and the direct
  dependencies from them (`python3 -I scripts/lib_hierarchy.py /home/devuser/dev direct`);
  this file is updated by hand from its output when a `REF_LIBS` changes.
- **Direct dependency:** `REF_LIBS` lists the whole link closure of a library (every
  library it needs, also through another one). A dependency is *direct* when no other
  library of the same list already needs it. Only the direct ones are shown below.
- **Level:** 0 for a library that needs no other library; otherwise one more than the
  highest level among its direct dependencies. A library only ever depends on
  libraries of a lower level.
- **Check:** for every library, the `REF_LIBS` list already holds its whole closure;
  no transitive dependency is missing.
- `A <- B C` means: A needs B and C directly.

## Base headers

These are headers only, served by `INCLUDE_DIRS`, not by `REF_LIBS`. They are below
level 0.

| Directory in `DEV_REFDIR` | Repository | Used by |
|---|---|---|
| `def/global` | `H-global` | Every library |
| `def/syslib` | `LIB-sys` (root `def/`) | The `LIB-sys` modules and the libraries that include `sys_global.h` |

## Levels

| Level | Libraries |
|---|---|
| 0 | `swfanyoptlib`, `swfgenlib`, `swfossllib` (missing), `swfscramdlib`, `sysmmlib`, `sysrandlib`, `sysshmlib`, `sysstatvfslib` |
| 1 | `swfbtrlib`, `swfmotdlib`, `swfscramclib`, `sysclistlib`, `sysenvlib`, `syserrlib`, `sysloglib`, `systmlib`, `unobf`, `uuidv4` |
| 2 | `sysmntlib`, `tracelib` |
| 3 | `swfavllib`, `swfquelib`, `swfregexplib`, `swfxmlstrlib`, `sysuglib` |
| 4 | `swfmmglib`, `sysfdlib` |
| 5 | `snmplib`, `swfpurgelib`, `swfscndirlib`, `sysntwlib`, `sysprclib` |
| 6 | `swfenv2lib`, `swffrmlib`, `swfruncmdlib`, `swiftlib` |

## Dependency tree

Read from the bottom up: each line names a library and, after `<-`, its direct
dependencies. A library appears once, at its level.

```text
level 6   swfenv2lib    <- sysprclib
          swffrmlib     <- snmplib sysntwlib swfscramclib swfscramdlib swfossllib
          swfruncmdlib  <- sysprclib swfxmlstrlib
          swiftlib      <- snmplib
             |
level 5   snmplib       <- sysfdlib swfxmlstrlib
          swfpurgelib   <- swfmmglib sysfdlib swfregexplib
          swfscndirlib  <- swfmmglib sysfdlib
          sysntwlib     <- swfmmglib
          sysprclib     <- sysfdlib sysclistlib
             |
level 4   swfmmglib     <- swfquelib
          sysfdlib      <- sysuglib sysrandlib
             |
level 3   swfavllib     <- tracelib
          swfquelib     <- tracelib
          swfregexplib  <- tracelib
          swfxmlstrlib  <- tracelib
          sysuglib      <- tracelib
             |
level 2   tracelib      <- sysenvlib syserrlib systmlib sysmmlib
          sysmntlib     <- sysclistlib
             |
level 1   sysclistlib   <- swfgenlib sysmmlib
          sysenvlib     <- swfgenlib
          syserrlib     <- swfgenlib
          sysloglib     <- swfgenlib
          systmlib      <- swfgenlib
          swfbtrlib     <- sysmmlib
          swfscramclib  <- sysmmlib
          unobf         <- swfscramdlib sysmmlib
          swfmotdlib    <- swfscramdlib
          uuidv4        <- sysrandlib                      (needed by no library)
             |
level 0   swfgenlib  sysmmlib  sysrandlib  swfscramdlib
          swfanyoptlib  sysshmlib  sysstatvfslib             (needed by no library)
          swfossllib                                         (missing, see below)
             |
base      def/global (H-global)   def/syslib (LIB-sys root)  (headers only)
```

## Direct dependencies

| Level | Library | Repository | Needs directly | Needed directly by |
|---|---|---|---|---|
| 0 | `swfanyoptlib` | `LIB-swfanyoptlib` | - | - |
| 0 | `swfgenlib` | `LIB-swfgenlib` | - | `sysclistlib`, `sysenvlib`, `syserrlib`, `sysloglib`, `systmlib` |
| 0 | `swfossllib` | missing | - | `swffrmlib` |
| 0 | `swfscramdlib` | `LIBS-scram/swfscramdlib` | - | `swffrmlib`, `swfmotdlib`, `unobf` |
| 0 | `sysmmlib` | `LIB-sys/sysmmlib` | - | `swfbtrlib`, `swfscramclib`, `sysclistlib`, `tracelib`, `unobf` |
| 0 | `sysrandlib` | `LIB-sys/sysrandlib` | - | `sysfdlib`, `uuidv4` |
| 0 | `sysshmlib` | `LIB-sys/sysshmlib` | - | - |
| 0 | `sysstatvfslib` | `LIB-sys/sysstatvfslib` | - | - |
| 1 | `swfbtrlib` | `LIB-swfbtrlib` | `sysmmlib` | - (`LIB-sillib2`, not converted, includes it). **To be retired** (owner, 2027-01-02): not built or installed any more |
| 1 | `swfmotdlib` | `LIB-swfmotd` | `swfscramdlib` | - |
| 1 | `swfscramclib` | `LIBS-scram/swfscramclib` | `sysmmlib` | `swffrmlib` |
| 1 | `sysclistlib` | `LIB-sys/sysclistlib` | `swfgenlib`, `sysmmlib` | `sysmntlib`, `sysprclib` |
| 1 | `sysenvlib` | `LIB-sys/sysenvlib` | `swfgenlib` | `tracelib` |
| 1 | `syserrlib` | `LIB-sys/syserrlib` | `swfgenlib` | `tracelib` |
| 1 | `sysloglib` | `LIB-sys/sysloglib` | `swfgenlib` | - |
| 1 | `systmlib` | `LIB-sys/systmlib` | `swfgenlib` | `tracelib` |
| 1 | `unobf` | `LIBS-unobf` | `swfscramdlib`, `sysmmlib` | - |
| 1 | `uuidv4` | `LIB-uuidv4` | `sysrandlib` | - |
| 2 | `sysmntlib` | `LIB-sys/sysmntlib` | `sysclistlib` | - |
| 2 | `tracelib` | `LIB-sys/tracelib` | `sysenvlib`, `syserrlib`, `systmlib`, `sysmmlib` | `swfavllib`, `swfquelib`, `swfregexplib`, `swfxmlstrlib`, `sysuglib` |
| 3 | `swfavllib` | `LIB-swfavllib` | `tracelib` | - |
| 3 | `swfquelib` | `LIB-swfquelib` | `tracelib` | `swfmmglib` |
| 3 | `swfregexplib` | `LIB-swfregexplib` | `tracelib` | `swfpurgelib` |
| 3 | `swfxmlstrlib` | `LIB-swfxmlstrlib` | `tracelib` | `snmplib`, `swfruncmdlib` |
| 3 | `sysuglib` | `LIB-sys/sysuglib` | `tracelib` | `sysfdlib` |
| 4 | `swfmmglib` | `LIB-swfmmglib` | `swfquelib` | `swfpurgelib`, `swfscndirlib`, `sysntwlib` |
| 4 | `sysfdlib` | `LIB-sys/sysfdlib` | `sysuglib`, `sysrandlib` | `snmplib`, `swfpurgelib`, `swfscndirlib`, `sysprclib` |
| 5 | `snmplib` | `LIB-snmplib` | `sysfdlib`, `swfxmlstrlib` | `swffrmlib`, `swiftlib` |
| 5 | `swfpurgelib` | `LIB-swfpurgelib` | `swfmmglib`, `sysfdlib`, `swfregexplib` | - |
| 5 | `swfscndirlib` | `LIB-swfscndirlib` | `swfmmglib`, `sysfdlib` | - |
| 5 | `sysntwlib` | `LIB-sysntwlib` | `swfmmglib` | `swffrmlib` |
| 5 | `sysprclib` | `LIB-sys/sysprclib` | `sysfdlib`, `sysclistlib` | `swfenv2lib`, `swfruncmdlib` |
| 6 | `swfenv2lib` | `LIB-swfenv2lib` | `sysprclib` | - |
| 6 | `swffrmlib` | `LIBS-swffrmlib` | `snmplib`, `sysntwlib`, `swfscramclib`, `swfscramdlib`, `swfossllib` | - |
| 6 | `swfruncmdlib` | `LIB-swfruncmdlib` | `sysprclib`, `swfxmlstrlib` | - |
| 6 | `swiftlib` | `LIB-swiftlib` | `snmplib` | - |

## Build and install order

Build and install the libraries level by level, from 0 to 6, into the same
`DEV_REFDIR`. Inside a level the order does not matter.

1. The base headers: `def/global` from `H-global`, then `def/syslib` with the root
   `CMakeLists.txt` of `LIB-sys`.
2. The `LIB-sys` modules, in the order of its `build_all.sh`. They sit at levels 0 to 5,
   and `sysprclib` (level 5) needs `sysfdlib` (level 4), so `LIB-sys` as a whole comes
   before every other library except `swfgenlib`, which it needs.
3. The other libraries by level. `LIBS-scram` installs `swfscramdlib` (level 0) and
   `swfscramclib` (level 1); its `build_all.sh` builds both.

`swfgenlib` comes before `LIB-sys`: every `LIB-sys` module except `sysmmlib`,
`sysrandlib`, `sysshmlib` and `sysstatvfslib` needs it.

## Not in the hierarchy

| Name | Why |
|---|---|
| `swfossllib` | Needed by `swffrmlib`, but there is no source repository and no Linux library: only macOS headers in `BLDREF/darwin/def/swfossllib`. It needs OpenSSL, whose place in `REF_LIBS` / `INCLUDE_DIRS` is not decided (`LIBS-swffrmlib` F01, F03). Shown at level 0 because nothing is known of its own dependencies |
| `LIBEXT-ossl` | The OpenSSL build of this environment (`/etc/swf/ossl`): an external library, not a `REF_LIBS` library |
| `H-global` | Headers only (`def/global`), see [Base headers](#base-headers) |
