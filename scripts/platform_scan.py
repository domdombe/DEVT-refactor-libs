#!/usr/bin/env python3
# [Claude Code 2027-01-01] new: the scan behind ../README-platform-dependencies.md
"""Scan the repositories for what depends on the architecture or the operating system.

Reads the C and C++ sources and headers of every repository LIB-*, LIBS-*, APP-*, APPS-* and of
H-global under the given root directory, leaving legacy/ and the build trees out, and reports:

  - the platform tests: preprocessor lines (#if, #ifdef, #ifndef, #elif) that name LINUX, MACOS,
    WINDOWS, UNIX, or a name that is not of the one set (WIN32, SOLARIS, _WIN32, __linux__, ...)
  - the operating-system headers included directly (<unistd.h>, <sys/...>, <windows.h>, ...)

Usage:
    python3 platform_scan.py [root] [summary|files]

    root     the directory holding the repositories (default: /home/devuser/dev)
    summary  one line per repository: files with a platform test, the names tested with their
             number of lines, files with an operating-system header, the headers (default)
    files    one line per file instead of per repository

The result is used to maintain ../README-platform-dependencies.md by hand.
"""

import glob
import os
import re
import sys

REPOSITORY_GLOBS = ["LIB-*", "LIBS-*", "APP-*", "APPS-*", "H-global"]
SOURCE_SUFFIXES = (".cpp", ".cc", ".c", ".cci", ".h", ".hpp")
SKIPPED = re.compile(r"/(legacy|cmake-build[^/]*|\.git|\.idea)/")

TEST_LINE = re.compile(r"^\s*#\s*(?:if|ifdef|ifndef|elif)\b(.*)$")
PLATFORM_NAME = re.compile(
    r"\b(LINUX|MACOS|WINDOWS|UNIX|WIN32|WIN64|_WIN32|_WIN64|__linux__|__linux|__APPLE__|__unix__"
    r"|SOLARIS|__sun|AIX|_AIX|HPUX|__hpux|OS400|__MVS__|ZOS)\b"
)
ONE_SET = ("LINUX", "MACOS", "WINDOWS", "UNIX")
OS_HEADER = re.compile(
    r"^\s*#\s*include\s*<((?:unistd|windows|winsock2?|pthread|dirent|fcntl|signal|pwd|grp|syslog"
    r"|termios|dlfcn|poll|netdb|io|direct|process)\.h|(?:sys|netinet|arpa|mach)/[a-z_]+\.h)>"
)


def scan_file(path):
    """Return ( {name: lines}, {header} ) of one file."""
    names = {}
    headers = set()
    try:
        with open(path, encoding="utf-8", errors="replace") as handle:
            lines = handle.readlines()
    except OSError:
        return names, headers
    for line in lines:
        test = TEST_LINE.match(line)
        if test is not None:
            for name in set(PLATFORM_NAME.findall(test.group(1))):
                names[name] = names.get(name, 0) + 1
        header = OS_HEADER.match(line)
        if header is not None:
            headers.add(header.group(1))
    return names, headers


def source_files(repository):
    for folder, subfolders, files in os.walk(repository):
        # the skipped directories are not entered at all: the build trees are large
        subfolders[:] = [name for name in sorted(subfolders) if SKIPPED.search("/" + name + "/") is None]
        for name in sorted(files):
            if name.endswith(SOURCE_SUFFIXES):
                yield os.path.join(folder, name)


def show(label, test_files, names, header_files, headers):
    shown_names = []
    for name in sorted(names):
        mark = "" if name in ONE_SET else "!"
        shown_names.append(f"{name}{mark}:{names[name]}")
    print(
        f"{label} | tests: {test_files} file(s) {' '.join(shown_names) or '-'}"
        f" | os headers: {header_files} file(s) {' '.join(sorted(headers)) or '-'}"
    )


def main():
    arguments = sys.argv[1:]
    mode = "summary"
    if len(arguments) > 0 and arguments[-1] in ("summary", "files"):
        mode = arguments.pop()
    root = arguments[0] if len(arguments) > 0 else "/home/devuser/dev"

    repositories = []
    for pattern in REPOSITORY_GLOBS:
        repositories.extend(sorted(glob.glob(os.path.join(root, pattern))))

    for repository in repositories:
        if os.path.isdir(repository) is False:
            continue
        total_names = {}
        total_headers = set()
        test_files = 0
        header_files = 0
        for path in source_files(repository):
            names, headers = scan_file(path)
            if len(names) == 0 and len(headers) == 0:
                continue
            if mode == "files":
                show(os.path.relpath(path, root), 1 if names else 0, names, 1 if headers else 0, headers)
            if len(names) > 0:
                test_files += 1
            if len(headers) > 0:
                header_files += 1
            for name, count in names.items():
                total_names[name] = total_names.get(name, 0) + count
            total_headers.update(headers)
        if mode == "summary":
            show(os.path.basename(repository), test_files, total_names, header_files, total_headers)
    print("A name followed by ! is not of the one set LINUX, MACOS, WINDOWS, UNIX.")


if __name__ == "__main__":
    main()
