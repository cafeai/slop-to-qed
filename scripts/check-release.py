"""Check the release inventory, local Markdown links and manuscript bylines.

Run with uv run --frozen python -I scripts/check-release.py from a checkout
or an extracted release. The inventory describes the files in this edition.
"""

from datetime import date
import hashlib
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
TOPIC = re.compile(r"\d{4}-\d{2}-\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def inventory(manifest):
    files = set()
    for line in manifest.read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        f = manifest.parent / name
        require(not f.is_symlink() and f.resolve().is_relative_to(manifest.parent),
                f"Path outside inventory or symlink {name}")
        require(f not in files and f.is_file(), f"Duplicate or missing file {name}")
        require(hashlib.sha256(f.read_bytes()).hexdigest() == digest,
                f"Checksum mismatch in {name}")
        files.add(f)
    return files


def links(files):
    # Count only links to the distributed files or directories.
    dirs = {parent for f in files for parent in f.parents if parent.is_relative_to(ROOT)}
    count = 0
    for f in sorted(files):
        if f.suffix != ".md":
            continue
        for href in re.findall(r"\]\(([^)\s]+)\)", f.read_text(encoding="utf-8")):
            target = urlsplit(href)
            if target.scheme or target.netloc or not target.path:
                continue
            path = (f.parent / unquote(target.path)).resolve()
            require(path in files or path in dirs, f"Broken link {f.name} → {href}")
            count += 1
    return count


def check_topic(topic, files):
    for name in ("README.md", "PROJECT.md", "verification/CLAIMS.md",
                 "verification/FINDINGS.md", "verification/SOURCES.md",
                 "verification/RELEASE.md", "SHA256SUMS"):
        require(topic / name in files, f"Missing {topic.name}/{name}")
    local = topic / "SHA256SUMS"
    require(inventory(local) == {f for f in files if f.is_relative_to(topic)} - {local},
            f"Incomplete topic inventory {topic.name}")
    written = date.fromisoformat(topic.name[:10])
    stamp = f"{written:%B} {written.day}, {written.year}"
    stem = topic / "manuscript" / topic.name
    pdf, tex = stem.with_suffix(".pdf"), stem.with_suffix(".tex")
    require(pdf in files and tex in files, f"Missing dated manuscript {stem}")
    source = tex.read_text(encoding="utf-8")
    require(re.findall(r"^\\date\{([^}]+)\}", source, re.M) == [stamp],
            f"Incorrect TeX date in {tex.name}")
    output = subprocess.check_output(["pdftotext", "-f", "1", "-l", "1",
                                      "-layout", str(pdf), "-"], text=True)
    rows = [line.strip() for line in output.splitlines() if line.strip()]
    require("cafeai" in rows and rows[rows.index("cafeai") + 1] == stamp,
            f"Check the first-page byline and date of {pdf.name}")
    info = subprocess.check_output(["pdfinfo", str(pdf)], text=True)
    require(re.search(r"^Author:\s+cafeai\s*$", info, re.M), f"Wrong author in {pdf.name}")
    pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M)[1])
    print(f"{topic.name} · {stamp} · {pages} pages")
    return pages


def main():
    manifest = ROOT / "SHA256SUMS"
    files = inventory(manifest) | {manifest}
    topics = sorted({ROOT / f.relative_to(ROOT).parts[0] for f in files
                     if TOPIC.fullmatch(f.relative_to(ROOT).parts[0])})
    expected = {t / "manuscript" / (t.name + ".pdf") for t in topics}
    require(topics and expected == {f for f in files if f.suffix.lower() == ".pdf"},
            "Every manuscript PDF must belong to a dated topic")
    pages = sum(check_topic(t, files) for t in topics)
    print(f"Verified {len(topics)} papers, {pages} pages, {links(files)} links, "
          f"{len(files) - 1} root checksums.")


if __name__ == "__main__":
    main()
