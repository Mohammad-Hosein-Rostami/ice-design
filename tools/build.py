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
ORIGIN = {"none": "🟠 Not from Figma: our own design", "partly": "🟡 Partly from Figma: the states listed here are ours"}
PLANNED = "🟠 Not from Figma: planned by us"
WIDTH = {"computer": 1440, "phone": 750}
KIND = {
    "question": ("Small windows that ask something", "A confirm window: check the question and the names of the buttons."),
    "message": ("Short messages and texts", "Only words: a message, a line under a field, a bell row or an email. Check the wording."),
    "state": ("Loading, empty and could not load", "A short text and maybe a small picture, inside a page that is already designed."),
    "detail": ("Small details on a page", "One button, chip, row or label on a page that is already designed."),
}


def slim(source: Path, target: Path, device: str) -> None:
    from PIL import Image

    picture = Image.open(source).convert("RGB")
    limit = WIDTH[device]
    if picture.width > limit:
        picture = picture.resize((limit, round(picture.height * limit / picture.width)), Image.LANCZOS)
    target.parent.mkdir(parents=True, exist_ok=True)
    picture.quantize(256, dither=Image.Dither.NONE).save(target, optimize=True)


def answer_link(title: str, name: str) -> str:
    return f"{REPO}/issues/new?template=answer.yml&title={quote(title)}&part={quote(name)}"


def origin(part: dict) -> str:
    return PLANNED if part["origin"] == "none" and part["state"] != "built" else ORIGIN[part["origin"]]


def label(part: dict) -> str:
    return f"{part.get('id', '')} {part['title']}".strip()


def images(part: dict, page_folder: Path) -> list:
    out = []
    for shot in part.get("pictures", []):
        size = ' width="300"' if shot["device"] == "phone" else ""
        path = os.path.relpath(ROOT / shot["src"], page_folder)
        out += [f"**{shot['caption']}** ({shot['device']})", "", f'<img src="{path}" alt="{shot["caption"].replace(chr(34), chr(39))}"{size}>', ""]
    return out


def no_picture(part: dict) -> str:
    return "*Not built yet, so there is no picture.*" if part["state"] != "built" else "*Built. The picture is still to come.*"


def launch_first(parts: list) -> list:
    return sorted(parts, key=lambda p: (p.get("answer") is not None, p.get("launch") is not True))


def quick_page(section: dict, folder: str) -> str:
    """One page with every small part of a section, to read from top to bottom and answer once."""
    small = [p for p in launch_first(section["parts"]) if p["size"] == "small" and not p.get("answer")]
    if not small:
        return ""
    title = f"Quick check: {section['section']}"
    out = [f"# {title}", "", "[Start](../README.md) › [All quick checks](README.md)", "",
           f"{len(small)} small things: words, confirm windows, small states. Nothing here needs a new page design. "
           "Read, look, and tell us only what to change.", "",
           f"### [✅ Answer for this whole page]({answer_link(title, title)})", "",
           "Choose *Approved as it is*, or write the changes in the notes with the number and name of the part, such as "
           '"3, Delete one of my cards: the button says Remove". What you do not mention counts as approved; a question stays open until you answer it.', ""]
    number = 0
    for kind, (name, hint) in KIND.items():
        group = [p for p in small if p["kind"] == kind]
        if not group:
            continue
        out += [f"## {name}", "", hint, ""]
        for part in group:
            number += 1
            out += [f"### {number}. {part['title']}", "", f"**{origin(part)}**", "", part["what"], "", *[f"- {line}" for line in part.get("draw", [])], ""]
            if part.get("questions"):
                out += ["**We ask you:**", "", *[f"- {q}" for q in part["questions"]], ""]
            out += images(part, ROOT / "quick-check") or [no_picture(part), ""]
            out += [f"<sub>[Rules and Figma links](../sections/{folder}/{part['slug']}.md) · [Answer only about this one]({answer_link(part['title'], label(part))})</sub>", ""]
    return "\n".join(out)


def questions_page(sections: list) -> tuple:
    """Every open question for the designer, on one page, numbered inside its section."""
    total = 0
    body = []
    for _, folder, section in sections:
        rows = [(p, q) for p in launch_first(section["parts"]) if not p.get("answer") for q in p.get("questions", [])]
        if not rows:
            continue
        total += len(rows)
        title = f"Questions: {section['section']}"
        body += [f"## {section['section']}", "", f"[Answer the questions of this section]({answer_link(title, title)})", ""]
        for number, (part, question) in enumerate(rows, 1):
            later = "" if part.get("launch") is True else " *(after launch)*" if part.get("launch") is False else ""
            body.append(f"{number}. {question}{later}<br><sub>[{part['title']}](sections/{folder}/{part['slug']}.md)</sub>")
        body.append("")
    head = ["# All our questions for you", "", "[Start](README.md)", "",
            f"{total} open questions, by section, those for launch first. Answer a section at once: write the number and "
            'your answer, such as "2: the first one". An answered question leaves this page.', ""]
    return "\n".join(head + body), total


def draw_page(sections: list) -> tuple:
    """The parts that need a real design, those for launch first."""
    total = 0
    out = ["# What needs your design", "", "[Start](README.md)", "",
           "Whole pages, panels and flows. The small things are in the [quick checks](quick-check/README.md).", ""]
    for heading, wanted in (("For launch", True), ("After launch, or not decided", False)):
        out += [f"## {heading}", ""]
        for _, folder, section in sections:
            rows = [p for p in section["parts"] if p["size"] == "full" and not p.get("answer") and (p.get("launch") is True) is wanted]
            if not rows:
                continue
            total += len(rows)
            out += [f"### {section['section']}", "", "| Part | Figma | What we need from you | Today | Pictures |", "|---|---|---|---|---|"]
            out += [f"| [{p['title']}](sections/{folder}/{p['slug']}.md) | {origin(p)} | {need(p)} | {STATE[p['state']]} | {len(p.get('pictures', [])) or ''} |" for p in rows]
            out.append("")
    return "\n".join(out), total


FIRST = {
    1: ("1. Not built yet: please draw these first", "We build these next. Your drawing before we start saves the most work, so go from top to bottom."),
    2: ("2. Built with our own look: everybody sees these on the first day", "They work already. Redesign them, or approve ours."),
    3: ("3. Pages for ICE's own staff: only look and approve", "Customers never see these. Our plain look is enough for launch, unless something is wrong."),
}


def first_page(sections: list) -> tuple:
    """The parts to do before launch, in order: a part's "first" is [group, place in the group]."""
    rows = sorted((p["first"], folder, section["section"], p) for _, folder, section in sections for p in section["parts"] if p.get("first") and not p.get("answer"))
    out = ["# Before launch: start here", "", "[Start](README.md)", "",
           f"These {len(rows)} parts come first, in this order. The other parts marked for launch come after them, if there is time. "
           "We build with our own design meanwhile, so nothing stops if a part is not ready.", "",
           "**Please leave these for after launch:** the phone apps, dark mode, the authenticator app, ICE Cloud, School, payments, AYA and the Connections page.", ""]
    for group, (name, hint) in FIRST.items():
        out += [f"## {name}", "", hint, "", "| | Part | Section | Figma | What we need from you |", "|---|---|---|---|---|"]
        mine = [r for r in rows if r[0][0] == group]
        out += [f"| {n} | [{p['title']}](sections/{folder}/{p['slug']}.md) | {name_} | {origin(p)} | {need(p)} |" for n, (_, folder, name_, p) in enumerate(mine, 1)]
        out.append("")
    return "\n".join(out), len(rows)


def gallery_page(section: dict, folder: str) -> str:
    """Every picture of a section, to scroll through."""
    parts = [p for p in launch_first(section["parts"]) if p.get("pictures")]
    out = [f"# Pictures: {section['section']}", "", "[Start](../README.md) › [All pictures](README.md)", ""]
    for part in parts:
        out += [f"## [{part['title']}](../sections/{folder}/{part['slug']}.md)", "", f"**{origin(part)}**", "", *images(part, ROOT / "gallery")]
    return "\n".join(out) if parts else ""


def write_lists(sections: list) -> None:
    for name in ("quick-check", "gallery"):
        shutil.rmtree(ROOT / name, ignore_errors=True)
        (ROOT / name).mkdir()
    checks = ["# Quick checks", "", "[Start](../README.md)", "", "Small things only: a text, a confirm window, a loading or empty state. One page per section, one answer per page.", "",
              "| Section | Small windows | Short texts | Loading and empty | Small details | All |", "|---|---|---|---|---|---|"]
    shots = ["# Pictures", "", "[Start](../README.md)", "", "Everything we designed and built ourselves, as it looks today.", "",
             "| Section | Built parts | With pictures | Pictures |", "|---|---|---|---|"]
    small = 0
    for _, folder, section in sections:
        if text := quick_page(section, folder):
            (ROOT / "quick-check" / f"{folder}.md").write_text(text)
            counts = [sum(p.get("kind") == k and not p.get("answer") for p in section["parts"]) for k in KIND]
            small += sum(counts)
            checks.append(f"| [{section['section']}]({folder}.md) | " + " | ".join(str(c or "") for c in counts) + f" | **{sum(counts)}** |")
        built = [p for p in section["parts"] if p["state"] == "built"]
        name = section["section"]
        if text := gallery_page(section, folder):
            (ROOT / "gallery" / f"{folder}.md").write_text(text)
            name = f"[{name}]({folder}.md)"
        shots.append(f"| {name} | {len(built)} | {sum(bool(p.get('pictures')) for p in built)} | {sum(len(p.get('pictures', [])) for p in section['parts'])} |")
    (ROOT / "quick-check/README.md").write_text("\n".join([*checks, ""]))
    (ROOT / "gallery/README.md").write_text("\n".join([*shots, ""]))
    questions, asked = questions_page(sections)
    (ROOT / "QUESTIONS.md").write_text(questions + "\n")
    drawing, big = draw_page(sections)
    (ROOT / "NEEDS-DESIGN.md").write_text(drawing + "\n")
    before, first = first_page(sections)
    (ROOT / "BEFORE-LAUNCH.md").write_text(before)
    pictures = sum(len(p.get("pictures", [])) for _, _, s in sections for p in s["parts"])
    counts = {"small": small, "asked": asked, "big": big, "first": first, "pictures": pictures}
    for name in ("README.md", "README.fa.md"):
        file = ROOT / name
        file.write_text(re.sub(r"<!-- n:(\w+) -->[^<]*<!-- /n -->", lambda m: f"<!-- n:{m[1]} -->{counts[m[1]]}<!-- /n -->", file.read_text()))


def need(part: dict) -> str:
    return ANSWER.get(part.get("answer", ""), NEED[part["need"]])


def bullets(title: str, lines: list) -> list:
    return [f"## {title}", "", *[f"- {line}" for line in lines], ""] if lines else []


def page(section: dict, part: dict, folder: str) -> str:
    answer = answer_link(part["title"], label(part))
    launch = {True: "Needed for launch", False: "After launch", None: "Launch or later: not decided"}[part.get("launch")]
    out = [f"# {part['title']}", "", f"[All sections](../../README.md) › [{section['section']}](README.md)", "",
           f"**{origin(part)}**", "", f"**{need(part)}** · {STATE[part['state']]} · {launch}", "", part["what"], "",
           f"### [➡️ Answer about this part]({answer})", ""]
    if part.get("answer_note"):
        out += ["## What was decided", "", part["answer_note"], ""]
    if part.get("note"):
        out += [f"> {part['note']}", ""]
    if part["size"] == "small":
        out += [f"Small: {KIND[part['kind']][0].lower()}. It is also on the [quick check page](../../quick-check/{folder}.md) of this section.", ""]
    out += bullets("Texts and states to check" if part["size"] == "small" else "Screens and states to draw", part.get("draw", []))
    out += bullets("Rules the design must follow", part.get("rules", []))
    out += bullets("Questions for you", part.get("questions", []))
    out += bullets("In Figma" if part["origin"] == "partly" else "Nearest frames in Figma (not this part itself)", [f"[{f['label']}]({f['url']})" for f in part.get("figma", [])])
    shots = images(part, ROOT / "sections" / folder)
    out += ["## What it looks like", "", *shots] if shots else [no_picture(part), ""]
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
        taken = {s["src"] for p in section["parts"] for s in p.get("pictures", [])}
        for part in section["parts"]:
            for shot in part.get("pictures", []):
                source = Path(shot["src"]).expanduser()
                if source.is_absolute():
                    # The next free number: a picture never takes the file of another one.
                    names = (f"pictures/{folder}/{part['slug']}-{n:02d}-{shot['device']}.png" for n in range(1, 1000))
                    target = next(name for name in names if name not in taken)
                    taken.add(target)
                    slim(source, ROOT / target, shot["device"])
                    shot["src"] = target
                elif not (ROOT / source).exists():
                    sys.exit(f"{file}: {source} is missing")
        Path(file).write_text(json.dumps(section, indent=1, ensure_ascii=False) + "\n")
        sections.append((section["order"], folder, section))
        for part in section["parts"]:
            if part.get("origin") not in ORIGIN:
                sys.exit(f"{file}: {part['slug']} needs origin none (not from Figma) or partly")
            if part.get("size") not in ("full", "small") or (part["size"] == "small") != (part.get("kind") in KIND):
                sys.exit(f"{file}: {part['slug']} needs size full, or size small with a kind of {', '.join(KIND)}")
    sections.sort(key=lambda s: s[0])

    shutil.rmtree(ROOT / "sections", ignore_errors=True)
    table = ["| Section | Parts | Need you | Needed for launch | With pictures |", "|---|---|---|---|---|"]
    totals = [0, 0, 0, 0]
    for _, folder, section in sections:
        home = ROOT / "sections" / folder
        home.mkdir(parents=True)
        parts = sorted(section["parts"], key=lambda p: (p.get("answer") is not None, p.get("launch") is not True))
        rows = ["| Part | Figma | What we need from you | Today | Launch | Pictures |", "|---|---|---|---|---|---|"]
        for part in parts:
            (home / f"{part['slug']}.md").write_text(page(section, part, folder))
            launch = {True: "yes", False: "later", None: "?"}[part.get("launch")]
            rows.append(f"| [{part['title']}]({part['slug']}.md) | {origin(part)} | {need(part)} | {STATE[part['state']]} | {launch} | {len(part.get('pictures', [])) or ''} |")
        (home / "README.md").write_text("\n".join([f"# {section['section']}", "", "[All sections](../../README.md)", "", *rows, ""]))
        waiting = [p for p in parts if not p.get("answer")]
        counts = [len(parts), len(waiting), sum(p.get("launch") is True for p in waiting), sum(bool(p.get("pictures")) for p in parts)]
        totals = [a + b for a, b in zip(totals, counts)]
        table.append(f"| [{section['section']}](sections/{folder}/README.md) | " + " | ".join(map(str, counts)) + " |")
    table.append("| **All** | " + " | ".join(f"**{t}**" for t in totals) + " |")

    readme = ROOT / "README.md"
    text = re.sub(r"(<!-- table -->).*?(<!-- /table -->)", lambda m: f"{m[1]}\n{chr(10).join(table)}\n{m[2]}", readme.read_text(), flags=re.S)
    readme.write_text(text)
    write_lists(sections)
    used = {s["src"] for _, _, sec in sections for p in sec["parts"] for s in p.get("pictures", [])}
    for file in (ROOT / "pictures").rglob("*.png"):
        if str(file.relative_to(ROOT)) not in used:
            print("not used by any part:", file.relative_to(ROOT))
    print(f"{totals[0]} parts, {totals[3]} with pictures, {len(used)} pictures")


if __name__ == "__main__":
    main()
