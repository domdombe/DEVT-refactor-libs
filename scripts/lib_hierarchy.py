#!/usr/bin/env python3
"""Compute the dependency hierarchy of the libraries converted to the DEVT cmake framework.

Reads the REF_LIBS of the dev_add_library() call in the CMakeLists.txt of every library
(LIB-*, LIBS-*, LIBS-*/<module>, LIB-sys/<module>) under the given root directory, keeps the
direct dependencies only (those that no other library of the same list already needs) and
gives each library a level: 0 when it needs no other library, else one more than the highest
level of its direct dependencies. The tests, fuzz targets and samples are not counted.

Usage:
    python3 lib_hierarchy.py [root] [levels|direct|check]

    root    the directory holding the repositories (default: /home/devuser/dev)
    levels  one line per level: the libraries of that level
    direct  one line per library: level, name, repository, direct dependencies, direct users
    check   the libraries whose REF_LIBS miss a library their own dependencies need
            (nothing is printed when every list is complete)

The result is used to maintain ../README-LIB-hierarchy.md by hand.
"""

import glob
import os
import re
import sys

MISSING_LIBRARIES = {"swfossllib": "(missing)"}
SKIPPED_DIRECTORIES = re.compile(r"/(unit_test|sample|fuzz|legacy)/")


def read_libraries(root_directory):
    dependencies = {}
    repositories = {}

    patterns = [
        "LIB-*/CMakeLists.txt",
        "LIBS-*/CMakeLists.txt",
        "LIBS-*/*/CMakeLists.txt",
        "LIB-sys/*/CMakeLists.txt",
    ]

    file_names = []
    for pattern in patterns:
        file_names.extend(glob.glob(os.path.join(root_directory, pattern)))

    for file_name in sorted(file_names):
        relative_name = os.path.relpath(file_name, root_directory)

        if SKIPPED_DIRECTORIES.search("/" + relative_name) is not None:
            continue

        with open(file_name, encoding="utf-8") as cmake_file:
            text_without_comments = re.sub(r"#.*", "", cmake_file.read())

        library_call = re.search(r"dev_add_library\((.*?)\n\)", text_without_comments, re.S)
        if library_call is None:
            continue

        name_match = re.search(r'set\(NAME\s+"?([^")\s]+)', text_without_comments)
        if name_match is None:
            continue
        library_name = name_match.group(1)

        ref_libs = re.search(r"REF_LIBS(.*?)(?:\n\s*[A-Z_]{3,}\s|\Z)", library_call.group(1), re.S)
        if ref_libs is None:
            dependencies[library_name] = set()
        else:
            dependencies[library_name] = set(ref_libs.group(1).split())

        repositories[library_name] = os.path.dirname(relative_name)

    for library_name, repository in MISSING_LIBRARIES.items():
        dependencies.setdefault(library_name, set())
        repositories.setdefault(library_name, repository)

    return dependencies, repositories


def closure(library_name, dependencies):
    needed = set()
    for dependency in dependencies.get(library_name, set()):
        needed.add(dependency)
        needed |= closure(dependency, dependencies)
    return needed


def direct_dependencies(dependencies):
    direct = {}
    for library_name, listed in dependencies.items():
        kept = set()
        for candidate in listed:
            needed_by_another = False
            for other in listed:
                if other != candidate and candidate in closure(other, dependencies):
                    needed_by_another = True
                    break
            if needed_by_another is False:
                kept.add(candidate)
        direct[library_name] = kept
    return direct


def levels_of(direct):
    levels = {}

    def level_of(library_name):
        if library_name not in levels:
            if len(direct.get(library_name, set())) == 0:
                levels[library_name] = 0
            else:
                levels[library_name] = 1 + max(level_of(dependency) for dependency in direct[library_name])
        return levels[library_name]

    for library_name in direct:
        level_of(library_name)
    return levels


def main():
    root_directory = "/home/devuser/dev"
    mode = "direct"
    if len(sys.argv) > 1:
        root_directory = sys.argv[1]
    if len(sys.argv) > 2:
        mode = sys.argv[2]

    dependencies, repositories = read_libraries(root_directory)
    direct = direct_dependencies(dependencies)
    levels = levels_of(direct)

    users = {}
    for library_name in dependencies:
        users[library_name] = sorted(other for other in dependencies if library_name in direct[other])

    if mode == "levels":
        for level in range(max(levels.values()) + 1):
            names = sorted(name for name in dependencies if levels[name] == level)
            print(level, " ".join(names))
    elif mode == "direct":
        for library_name in sorted(dependencies, key=lambda name: (levels[name], name)):
            needs = " ".join(sorted(direct[library_name])) or "-"
            used_by = " ".join(users[library_name]) or "-"
            print(levels[library_name], library_name, repositories[library_name],
                  "<-", needs, "| used by:", used_by)
    elif mode == "check":
        for library_name, listed in sorted(dependencies.items()):
            missing = closure(library_name, dependencies) - listed
            if len(missing) != 0:
                print("REF_LIBS of", library_name, "misses", " ".join(sorted(missing)))
    else:
        print("lib_hierarchy.py: unknown mode '" + mode + "' (levels, direct or check)", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
