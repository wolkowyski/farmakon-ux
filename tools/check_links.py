"""Checks that every relative link and image in the Markdown files leads to something that exists.

Links to other sites are not tried: ANMAT's bulletin and Figma do not always answer to a machine.
"""
import posixpath
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET = re.compile(r'\]\(([^)\s]+)\)|(?:src|srcset|href)="([^"]+)"')


def slug(heading):
    """The anchor GitHub gives to a heading. An icon before the title leaves a space, which becomes a dash."""
    plain = re.sub(r"<[^>]+>|[`*]", "", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)).rstrip().lower()
    return "".join(c for c in plain if c.isalnum() or c in " -_").replace(" ", "-")


def prose(page):
    return re.sub(r"```.*?```", "", page.read_text(encoding="utf-8"), flags=re.S)


def main():
    # As git names them: Windows does not tell Img/ from img/, and GitHub does.
    files = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if ".git" not in p.parts}
    pages = {p: prose(ROOT / p) for p in files if p.endswith(".md")}
    anchors = {p: {slug(h) for h in re.findall(r"^#+ (.+)$", text, flags=re.M)} for p, text in pages.items()}
    broken, checked = [], 0
    for page, text in sorted(pages.items()):
        for groups in TARGET.findall(text):
            link = groups[0] or groups[1]
            if re.match(r"[a-z]+:", link):
                continue
            checked += 1
            path, _, anchor = link.partition("#")
            target = posixpath.normpath(posixpath.join(posixpath.dirname(page), path)) if path else page
            if target not in files or (anchor and target in anchors and anchor not in anchors[target]):
                broken.append(f"{page}: {link}")
    print("\n".join(broken) or f"{checked} links in {len(pages)} pages, none broken")
    sys.exit(bool(broken))


if __name__ == "__main__":
    main()
