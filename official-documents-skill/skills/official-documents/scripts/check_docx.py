#!/usr/bin/env python3
"""Check a NEW official .docx against the default style (do not use on a user's own file,
where the original design wins).

Usage: python3 check_docx.py document.docx

Reports: coloured text, highlighted or shaded text/cells, decorative horizontal rules
(paragraph borders), fonts other than the document font, and page size other than A4.
Exit code 0 = clean, 1 = issues found.
"""
import re
import sys
import zipfile


def main(path):
    z = zipfile.ZipFile(path)
    xml = z.read("word/document.xml").decode("utf8")
    styles = z.read("word/styles.xml").decode("utf8") if "word/styles.xml" in z.namelist() else ""
    issues = []
    colours = {c.upper() for c in re.findall(r'<w:color w:val="([0-9A-Fa-f]{6}|auto)"', xml + styles)} - {"000000", "AUTO"}
    if colours:
        issues.append("coloured text: " + ", ".join(sorted(colours)))
    if "<w:highlight" in xml:
        issues.append("highlighted text")
    fills = {f.upper() for f in re.findall(r'<w:shd [^>]*w:fill="([0-9A-Fa-f]{6})"', xml)} - {"FFFFFF"}
    if fills:
        issues.append("shading/fill colours: " + ", ".join(sorted(fills)))
    if "<w:pBdr>" in xml:
        issues.append("paragraph borders (decorative horizontal rules) found")
    fonts = set(re.findall(r'w:ascii="([^"]+)"', xml)) - {"Symbol"}
    if len(fonts) > 1:
        issues.append("more than one font: " + ", ".join(sorted(fonts)))
    m = re.search(r'<w:pgSz w:w="(\d+)" w:h="(\d+)"', xml)
    if m and (abs(int(m.group(1)) - 11906) > 20 or abs(int(m.group(2)) - 16838) > 20):
        issues.append(f"page size {m.group(1)}x{m.group(2)} twips is not A4 (11906x16838)")
    print("CLEAN" if not issues else "ISSUES")
    for i in issues:
        print("  - " + i)
    return 1 if issues else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
