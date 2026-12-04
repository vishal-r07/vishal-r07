"""Validate all generated SVGs for XML validity, GitHub camo/CSP safety, and README linkage."""

from __future__ import annotations

import pathlib
import re
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    imgs = re.findall(r'src="(\./assets/[^"]+)"', readme)
    print(f"README local SVG references: {len(imgs)}")
    assert len(imgs) == 10, f"Expected 10 asset references in README, found {len(imgs)}"
    for rel in imgs:
        p = ROOT / rel[2:]
        assert p.exists(), f"Missing asset referenced by README: {p}"

    for svg in sorted((ROOT / "assets").glob("*.svg")):
        txt = svg.read_text(encoding="utf-8")
        ET.fromstring(txt)
        stripped = txt.replace("http://www.w3.org/2000/svg", "")
        for bad in ("<script", "<foreignObject", "@import", "http://", "https://"):
            assert bad not in stripped, f"Forbidden construct {bad!r} in {svg.name}"

    print("ALL 10 SVGs PASSED XML + GITHUB-CSP + README LINKAGE AUDIT!")


if __name__ == "__main__":
    main()
