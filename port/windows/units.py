#!/usr/bin/env python3
"""Writes the CMake list of the game's sources from config/units.csv and config/thirdparty.csv for Windows."""
import csv
import os
import shutil
import subprocess
import sys

root, build = sys.argv[1:3]
here = os.path.dirname(os.path.abspath(__file__))
patches_dir = os.path.normpath(os.path.join(here, "..", "linux", "patches"))

# replaced by platform/OSWrapperWin.cpp, and by the system's OpenAL
SKIP = {"Code/Android/OSWrapperInt.cpp", "Code/Android/OpenALSoftInt.c"}


def to_cmake(path):
    return path.replace("\\", "/")


def resolve(path):
    if os.path.exists(path):
        return path
    folder, name = os.path.split(path)
    if os.path.isdir(folder):
        for entry in os.listdir(folder):
            if entry.lower() == name.lower():
                return os.path.join(folder, entry)
    return None


def locate(source, thirdparty):
    direct = os.path.join(root, "src", source)
    if os.path.exists(direct):
        return direct
    for row in thirdparty:
        mapped = row["source"]
        if source == mapped:
            return resolve(os.path.join(root, "thirdparty", row["path"]))
        if mapped.endswith("/") and source.startswith(mapped):
            return resolve(os.path.join(root, "thirdparty", row["path"], source[len(mapped):]))
    return None


with open(os.path.join(root, "config", "thirdparty.csv")) as f:
    thirdparty = list(csv.DictReader(f))
with open(os.path.join(root, "config", "units.csv")) as f:
    units = [row for row in csv.DictReader(f) if row["source"] and row["source"] not in SKIP]


def apply_patch(source, path):
    # Check port/windows/patches first, fall back to port/linux/patches
    patch = os.path.join(here, "patches", source + ".patch")
    if not os.path.exists(patch):
        patch = os.path.join(patches_dir, source + ".patch")
    if not os.path.exists(patch):
        return path, None
    copy = os.path.join(build, "patched", source)
    os.makedirs(os.path.dirname(copy), exist_ok=True)
    with open(path, "rb") as src_f, open(copy, "wb") as dst_f:
        dst_f.write(src_f.read().replace(b"\r\n", b"\n"))
    with open(patch, "rb") as patch_f:
        patch_data = patch_f.read().replace(b"\r\n", b"\n")
    if subprocess.run(["patch", "-s", "-p1", copy], input=patch_data).returncode:
        sys.exit(f"units.py: {patch} doesn't apply")
    return copy, os.path.dirname(path)


sources, cxx, patched = [], [], []
for unit in units:
    path = locate(unit["source"], thirdparty)
    if path is None:
        if int(unit["text_bytes"] or 0):
            sys.exit(f"units.py: no source for {unit['source']}")
        continue
    path, folder = apply_patch(unit["source"], path)
    if folder:
        patched.append((path, folder))
    sources.append(path)
    if unit["language"] == "c++" and path.endswith((".c", ".C")):
        cxx.append(path)

print("set(GAME_SOURCES")
for path in sources:
    print(f'  "{to_cmake(path)}"')
print(")")
if cxx:
    print("set_source_files_properties(")
    for path in cxx:
        print(f'  "{to_cmake(path)}"')
    print("  PROPERTIES LANGUAGE CXX)")
for path, folder in patched:
    print(f'set_property(SOURCE "{to_cmake(path)}" APPEND PROPERTY COMPILE_OPTIONS -iquote "{to_cmake(folder)}")')
for path in sources:
    if path.replace("\\", "/").endswith("/rtpng.cpp"):
        print(f'set_property(SOURCE "{to_cmake(path)}" APPEND PROPERTY COMPILE_OPTIONS -fpermissive)')
