#!/usr/bin/env python3
"""Rebuild the Chrome unpacked folder/ZIP and Firefox XPI from extension/."""

import json
from pathlib import Path
import shutil
from zipfile import ZIP_DEFLATED, ZipFile


def package_extensions():
    root = Path(__file__).resolve().parent.parent
    source = root / "extension"
    version = json.loads((source / "manifest.json").read_text())["version"]
    staging = root / "github-diff-stats"
    files = sorted(path for path in source.rglob("*") if path.is_file() and not path.name.startswith("."))
    for path in files:
        destination = staging / "extension" / path.relative_to(source)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, destination)
    shutil.copyfile(root / "README.md", staging / "README.md")

    with ZipFile(root / "github-diff-stats.zip", "w", ZIP_DEFLATED) as archive:
        archive.write(root / "README.md", "github-diff-stats/README.md")
        for path in files:
            archive.write(path, f"github-diff-stats/extension/{path.relative_to(source)}")
    with ZipFile(root / "github-diff-stats-firefox.xpi", "w", ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, str(path.relative_to(source)))
    print(f"Built Chrome folder, ZIP and Firefox XPI at version {version}.")


if __name__ == "__main__":
    package_extensions()
