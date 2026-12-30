#!/usr/bin/env python3
# Copyright (C) 2026 Peter Buchegger
#
# This file is part of OpenDriveHub.
#
# OpenDriveHub is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# OpenDriveHub is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with OpenDriveHub. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
"""Build the documentation website into build/site.

Copies the .md files listed in mkdocs.yml and their pictures to build/docs-src, points links to all other
files of the repository to GitHub, writes llms.txt and runs MkDocs. A broken link is an error.
"""

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "build/docs-src"
GITHUB = "https://github.com/peterus/OpenDriveHub"
RAW = "https://raw.githubusercontent.com/peterus/OpenDriveHub/main"
PICTURES = {".png", ".jpg", ".svg"}
LINK = re.compile(r"(\]\()([^)\s]+)(\))")
# MkDocs ends a list at a code block or nested list that is indented by less than 4 spaces.
BAD_INDENT = re.compile(r"^ {1,3}(```|[-*] |\d+\. )")
FENCE = re.compile(r"(^```.*?^```$)", re.M | re.S)


def pages(nav, section=()):
    """(section, title, path) of every page in the navigation."""
    for entry in nav:
        for title, target in entry.items():
            if isinstance(target, str):
                yield " / ".join(section), title, target
            else:
                yield from pages(target, (*section, title))


def convert(page: str, published: set[str], errors: list[str]) -> str:
    def link(match):
        target = match[2]
        if re.match(r"[a-z]+:|#", target):
            return match[0]
        path, _, anchor = target.partition("#")
        path = os.path.normpath(os.path.join(os.path.dirname(page), path))
        full = ROOT / path
        if path.startswith("..") or not full.exists():
            errors.append(f"{page}: {target} does not exist")
        elif path in published:
            return match[0]
        elif full.suffix in PICTURES:
            (SRC / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(full, SRC / path)
            return match[0]
        kind = "tree" if full.is_dir() else "blob"
        return f"{match[1]}{GITHUB}/{kind}/main/{path}{'#' + anchor if anchor else ''}{match[3]}"

    text = (ROOT / page).read_text()
    in_fence = False
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("```"):
            in_fence = not in_fence
        elif not in_fence and BAD_INDENT.match(line):
            errors.append(f"{page}:{number}: indent content of a list with 4 spaces")
    parts = FENCE.split(text)
    return "".join(p if p.startswith("```") else LINK.sub(link, p) for p in parts)


def main() -> int:
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text())
    entries = list(pages(config["nav"]))
    published = {path for _, _, path in entries}
    shutil.rmtree(SRC, ignore_errors=True)
    errors: list[str] = []
    for page in sorted(published):
        text = convert(page, published, errors)
        (SRC / page).parent.mkdir(parents=True, exist_ok=True)
        (SRC / page).write_text(text)
    if errors:
        print("\n".join(errors))
        return 1

    lines = [f"# {config['site_name']}", "", f"> {config['site_description']}", ""]
    last = None
    for section, title, path in entries:
        if section != last:
            lines += ["", f"## {section or 'Overview'}", ""]
            last = section
        lines.append(f"- [{title}]({RAW}/{path})")
    (SRC / "llms.txt").write_text(re.sub(r"\n{3,}", "\n\n", "\n".join(lines)) + "\n")
    return subprocess.run([sys.executable, "-m", "mkdocs", "build", "--strict", "-q"], cwd=ROOT).returncode


if __name__ == "__main__":
    sys.exit(main())
