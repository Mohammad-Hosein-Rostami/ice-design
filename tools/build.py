#!/usr/bin/env python3
"""Make the pages in sections/ and the tables in README.md from data/*.json.

A picture whose "src" is outside the repo is copied into pictures/ and "src" becomes its path in the repo.
Run it after every change in data/: python3 tools/build.py
"""
import glob
import json
import os
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/Mohammad-Hosein-Rostami/ice-design"
STATE = {"built": "Built with our own simple design", "not-built": "Not built yet", "needs-decision": "Waits for a decision"}
NEED = {"redraw": "Please redesign", "draw": "Please draw", "approve": "Please check and approve", "choose": "Please choose"}
ANSWER = {"approved": "✅ Approved as it is", "designed": "🎨 New design received", "answered": "💬 Answered"}
WIDTH = {"computer": 1440, "phone": 750}


def slim(source: Path, target: Path, device: str) -> None:
    from PIL import Image

    picture = Image.open(source).convert("RGB")
    limit = WIDTH[device]
    if picture.width > limit:
        picture = picture.resize((limit, round(picture.height * limit / picture.width)), Image.LANCZOS)
    target.parent.mkdir(parents=True, exist_ok=True)
    picture.quantize(256, dither=Image.Dither.NONE).save(target, optimize=True)


def need(part: dict) -> str:
    return ANSWER.get(part.get("answer", ""), NEED[part["need"]])


def bullets(title: str, lines: list) -> list:
    return [f"## {title}", "", *[f"- {line}" for line in lines], ""] if lines else []


def page(section: dict, part: dict, folder: str) -> str:
    name = quote(f"{part.get('id', '')} {part['title']}".strip())
    answer = f"{REPO}/issues/new?template=answer.yml&title={quote(part['title'])}&part={name}"
    launch = {True: "Needed for launch", False: "After launch", None: "Launch or later: not decided"}[part.get("launch")]
    out = [f"# {part['title']}", "", f"[All sections](../../README.md) › [{section['section']}](README.md)", "",
           f"**{need(part)}** · {STATE[part['state']]} · {launch}", "", part["what"], "",
           f"### [➡️ Answer about this part]({answer})", ""]
    if part.get("answer_note"):
        out += ["## What was decided", "", part["answer_note"], ""]
    if part.get("note"):
        out += [f"> {part['note']}", ""]
    out += bullets("Screens and states to draw", part.get("draw", []))
    out += bullets("Rules the design must follow", part.get("rules", []))
    out += bullets("Questions for you", part.get("questions", []))
    out += bullets("In Figma", [f"[{f['label']}]({f['url']})" for f in part.get("figma", [])])
    if part.get("pictures"):
        out += ["## What it looks like today", ""]
        for shot in part["pictures"]:
            size = ' width="300"' if shot["device"] == "phone" else ""
            path = os.path.relpath(ROOT / shot["src"], ROOT / "sections" / folder)
            out += [f"**{shot['caption']}** ({shot['device']})", "", f'<img src="{path}" alt="{shot["caption"].replace(chr(34), chr(39))}"{size}>', ""]
    else:
        out += ["*No picture yet.*", ""]
    ids = ", ".join(i for i in [part.get("id"), *part.get("also", [])] if i)
    return "\n".join([*out, *(["---", f"<sub>Our list number: {ids}</sub>"] if ids else []), ""])


def main() -> None:
    sections = []
    for file in glob.glob(str(ROOT / "data/*.json")):
        section = json.loads(Path(file).read_text())
        folder = Path(file).stem
        slugs = [p["slug"] for p in section["parts"]]
        if len(slugs) != len(set(slugs)):
            sys.exit(f"{file}: two parts share a slug")
        for part in section["parts"]:
            for number, shot in enumerate(part.get("pictures", []), 1):
                source = Path(shot["src"]).expanduser()
                if source.is_absolute():
                    target = Path("pictures") / folder / f"{part['slug']}-{number:02d}-{shot['device']}.png"
                    slim(source, ROOT / target, shot["device"])
                    shot["src"] = str(target)
                elif not (ROOT / source).exists():
                    sys.exit(f"{file}: {source} is missing")
        Path(file).write_text(json.dumps(section, indent=1, ensure_ascii=False) + "\n")
        sections.append((section["order"], folder, section))
    sections.sort()

    shutil.rmtree(ROOT / "sections", ignore_errors=True)
    table = ["| Section | Parts | Need you | Needed for launch | With pictures |", "|---|---|---|---|---|"]
    totals = [0, 0, 0, 0]
    for _, folder, section in sections:
        home = ROOT / "sections" / folder
        home.mkdir(parents=True)
        parts = sorted(section["parts"], key=lambda p: (p.get("answer") is not None, p.get("launch") is not True))
        rows = ["| Part | What we need from you | Today | Launch | Pictures |", "|---|---|---|---|---|"]
        for part in parts:
            (home / f"{part['slug']}.md").write_text(page(section, part, folder))
            launch = {True: "yes", False: "later", None: "?"}[part.get("launch")]
            rows.append(f"| [{part['title']}]({part['slug']}.md) | {need(part)} | {STATE[part['state']]} | {launch} | {len(part.get('pictures', [])) or ''} |")
        (home / "README.md").write_text("\n".join([f"# {section['section']}", "", "[All sections](../../README.md)", "", *rows, ""]))
        waiting = [p for p in parts if not p.get("answer")]
        counts = [len(parts), len(waiting), sum(p.get("launch") is True for p in waiting), sum(bool(p.get("pictures")) for p in parts)]
        totals = [a + b for a, b in zip(totals, counts)]
        table.append(f"| [{section['section']}](sections/{folder}/README.md) | " + " | ".join(map(str, counts)) + " |")
    table.append("| **All** | " + " | ".join(f"**{t}**" for t in totals) + " |")

    readme = ROOT / "README.md"
    text = re.sub(r"(<!-- table -->).*?(<!-- /table -->)", lambda m: f"{m[1]}\n{chr(10).join(table)}\n{m[2]}", readme.read_text(), flags=re.S)
    readme.write_text(text)
    used = {s["src"] for _, _, sec in sections for p in sec["parts"] for s in p.get("pictures", [])}
    for file in (ROOT / "pictures").rglob("*.png"):
        if str(file.relative_to(ROOT)) not in used:
            print("not used by any part:", file.relative_to(ROOT))
    print(f"{totals[0]} parts, {totals[3]} with pictures, {len(used)} pictures")


if __name__ == "__main__":
    main()
