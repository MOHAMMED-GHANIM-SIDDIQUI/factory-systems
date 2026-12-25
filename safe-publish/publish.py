"""Publishes a folder of web pages without ever leaving a half-updated site.

    python3 publish.py stage   ./site ./live     check the files and keep a sealed copy
    python3 publish.py go      ./live <release>  make that copy live
    python3 publish.py back    ./live            return to the previous release
    python3 publish.py status  ./live

A release is named after the hash of its contents, so the same files always get the
same name. Going live changes one small pointer file in a single step. If the live
files do not match the sealed copy afterwards, the old release comes straight back.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sys
from html.parser import HTMLParser
from pathlib import Path

SECRET = re.compile(r"(?:EAA[A-Za-z0-9]{30,}|sk-[A-Za-z0-9\-_]{20,}|AIza[0-9A-Za-z\-_]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY)")
TEXT_FILES = {".html", ".js", ".css", ".json", ".svg", ".txt", ".md"}


class PublishError(Exception):
    pass


def manifest(folder: Path) -> dict[str, str]:
    """Every file with its SHA-256 hash."""
    return {
        p.relative_to(folder).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(folder.rglob("*"))
        if p.is_file()
    }


def release_name(files: dict[str, str]) -> str:
    return hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()[:12]


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found: list[str] = []

    def handle_starttag(self, tag, attrs):
        self.found += [v for k, v in attrs if k in ("href", "src") and v]


def check(folder: Path) -> list[str]:
    """Problems that would be visible to a visitor or leak something."""
    problems = []
    files = manifest(folder)
    if "index.html" not in files:
        problems.append("index.html is missing.")
    for name in files:
        path = folder / name
        if path.stat().st_size == 0:
            problems.append(f"{name} is empty.")
        if path.suffix not in TEXT_FILES:
            continue
        text = path.read_text("utf-8", errors="replace")
        if SECRET.search(text):
            problems.append(f"{name} looks like it contains a key or token.")
        if path.suffix == ".html":
            parser = Links()
            parser.feed(text)
            for link in parser.found:
                target = link.split("#")[0].split("?")[0]
                if not target or re.match(r"[a-z][a-z0-9+.\-]*:|//", target, re.I):
                    continue
                full = (folder / target.lstrip("/")) if target.startswith("/") else (path.parent / target)
                if full.is_dir():
                    full = full / "index.html"
                if not full.exists():
                    problems.append(f"{name} links to {link}, which is not there.")
    return problems


def read_pointer(live: Path) -> dict:
    pointer = live / "current.json"
    return json.loads(pointer.read_text()) if pointer.exists() else {"release": None, "history": []}


def write_pointer(live: Path, data: dict) -> None:
    """Replaces the pointer in one step. Readers see the old one or the new one, never half."""
    temp = live / "current.json.tmp"
    with open(temp, "w") as f:
        json.dump(data, f, indent=2)
        f.flush()
        os.fsync(f.fileno())
    os.replace(temp, live / "current.json")


def stage(site: Path, live: Path) -> str:
    """Checks a folder and seals a copy. Nothing goes live here."""
    problems = check(site)
    if problems:
        raise PublishError("Not staged:\n  " + "\n  ".join(problems))
    files = manifest(site)
    name = release_name(files)
    target = live / "releases" / name
    if not target.exists():
        temp = target.with_suffix(".partial")
        shutil.rmtree(temp, ignore_errors=True)
        shutil.copytree(site, temp)
        if manifest(temp) != files:
            raise PublishError("The copy does not match the original. Try again.")
        os.replace(temp, target)
        (live / "releases" / f"{name}.json").write_text(json.dumps({"files": files, "based_on": read_pointer(live)["release"]}, indent=2))
    return name


def go(live: Path, name: str, force: bool = False) -> None:
    """Makes a sealed release live, then reads it back to be sure."""
    seal_file = live / "releases" / f"{name}.json"
    if not seal_file.exists():
        raise PublishError(f"There is no release called {name}.")
    seal = json.loads(seal_file.read_text())
    before = read_pointer(live)
    if before["release"] == name:
        return
    if not force and seal["based_on"] != before["release"]:
        raise PublishError("Someone published after you staged. Stage again on top of their version.")
    write_pointer(live, {"release": name, "history": [r for r in [before["release"], *before["history"]] if r][:20]})
    if manifest(live / "releases" / name) != seal["files"]:
        write_pointer(live, before)
        raise PublishError("The live files did not match the sealed copy. The previous release is back.")


def back(live: Path) -> str:
    """Returns to the release before this one."""
    pointer = read_pointer(live)
    if not pointer["history"]:
        raise PublishError("There is no earlier release.")
    previous, *rest = pointer["history"]
    write_pointer(live, {"release": previous, "history": rest})
    return previous


def main(args: list[str]) -> int:
    try:
        match args:
            case ["stage", site, live]:
                print("Staged", stage(Path(site), Path(live)))
            case ["go", live, name]:
                go(Path(live), name)
                print("Live:", name)
            case ["back", live]:
                print("Live again:", back(Path(live)))
            case ["status", live]:
                print("Live:", read_pointer(Path(live))["release"] or "nothing yet")
            case _:
                print(__doc__)
                return 2
    except PublishError as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
