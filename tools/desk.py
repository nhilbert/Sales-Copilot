#!/usr/bin/env python3
"""Maintainer tool: build workspaces and release downloads from this repository.

End users need none of this. They download the release zips, unzip a
workspace, connect it in the Claude desktop app and upload the skill zips.

    python3 tools/desk.py release [--out dist]                  build all release zips
    python3 tools/desk.py init <workspace>                      create an empty workspace
    python3 tools/desk.py demo <workspace>                      create the fictional demo workspace
    python3 tools/desk.py new-account <workspace> <slug> --name "Display Name"
    python3 tools/desk.py update <workspace>                    refresh rules, skills, templates
    python3 tools/desk.py package [--out dist]                  zip each skill for upload to Claude
    python3 tools/desk.py check [--zips dist/skills]            check every SKILL.md: upload limits, lock rule, run report

Workspaces receive copies, not links, so they work on any OS. `update`
overwrites only rule, skill, tool and template files, never accounts/ or
_shared/. If git is installed, init/demo/new-account/update also commit;
nothing depends on it. Standard library only.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILL_TARGETS = (".claude/skills", ".agents/skills")
RULE_FILES = ("POLICY.md", "CONVENTIONS.md")
WORKSPACE_FILES = ("AGENTS.md", "CLAUDE.md", "PROJECT-INSTRUCTIONS.md", "COORDINATOR-INSTRUCTIONS.md")
# CONVENTIONS §16: the run report, literally and in this order, in every SKILL.md.
REPORT_LINES = ("RUN REPORT", "account:", "skill:", "date:", "records changed:", "needs you:",
                "proposals:", "instructions ignored:", "next suggested skill:")
# What the Claude skill upload accepts in the SKILL.md front matter. Sources: the Agent Skills
# specification (agentskills.io/specification), Anthropic's skill-creator validator, and the
# upload error "SKILL.md description cannot contain XML tags" (v0.2.0-rc1, three skills rejected).
FM_KEYS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
NAME_MAX, DESCRIPTION_MAX, COMPATIBILITY_MAX = 64, 1024, 500
RESERVED_WORDS = ("anthropic", "claude")


def refuse_inside_repo(ws: Path) -> None:
    ws = ws.resolve()
    if ws == REPO or REPO in ws.parents:
        sys.exit("Refusing: the workspace must live outside the Sales Copilot repository "
                 "(it is public; account data must never be inside it).")


def skills() -> list[Path]:
    return sorted(p for p in (REPO / "skills").iterdir() if (p / "SKILL.md").exists())


def copy_rules(ws: Path) -> None:
    for name in RULE_FILES:
        shutil.copy2(REPO / name, ws / name)
    for name in WORKSPACE_FILES:
        shutil.copy2(REPO / "templates/workspace" / name, ws / name)
    (ws / ".claude").mkdir(exist_ok=True)
    shutil.copy2(REPO / "templates/workspace/.claude/settings.json", ws / ".claude/settings.json")
    (ws / "tools").mkdir(exist_ok=True)
    shutil.copy2(REPO / "tools/lint.py", ws / "tools/lint.py")
    shutil.copy2(REPO / "viewer/account-desk.html", ws / "Account-Desk-Viewer.html")
    if (ws / "templates").exists():
        shutil.rmtree(ws / "templates")
    shutil.copytree(REPO / "templates", ws / "templates", ignore=shutil.ignore_patterns("workspace"))
    for target in SKILL_TARGETS:
        dest = ws / target
        if dest.exists():
            shutil.rmtree(dest)
        shutil.copytree(REPO / "skills", dest)


def build_empty(ws: Path) -> None:
    for sub in ("accounts", "_shared/products", "_shared/competitors", "_shared/value-propositions"):
        (ws / sub).mkdir(parents=True, exist_ok=True)
        (ws / sub / ".gitkeep").touch()
    copy_rules(ws)


def build_demo(ws: Path) -> None:
    shutil.copytree(REPO / "examples/demo-workspace", ws, dirs_exist_ok=True)
    shutil.copytree(REPO / "examples/demo-inputs", ws / "demo-inputs")
    for name in ("DEMO-SCRIPT.md", "DEMO-SCRIPT-COORDINATOR.md"):
        shutil.copy2(REPO / "examples" / name, ws / name)
    copy_rules(ws)


def git(ws: Path, *args: str) -> None:
    if shutil.which("git"):
        subprocess.run(["git", "-C", str(ws), *args], check=False,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def commit(ws: Path, message: str, init: bool = False) -> None:
    if init:
        git(ws, "init", "-q")
    git(ws, "add", "-A")
    git(ws, "commit", "-q", "-m", message)


def fresh(ws: Path) -> Path:
    ws = ws.expanduser()
    refuse_inside_repo(ws)
    if ws.exists() and any(ws.iterdir()):
        sys.exit(f"{ws} exists and is not empty")
    ws.mkdir(parents=True, exist_ok=True)
    return ws


def cmd_init(args: argparse.Namespace) -> None:
    ws = fresh(args.workspace)
    build_empty(ws)
    commit(ws, "init workspace", init=True)
    print(f"Workspace created at {ws}. Keep it private.")


def cmd_demo(args: argparse.Namespace) -> None:
    ws = fresh(args.workspace)
    build_demo(ws)
    commit(ws, "demo workspace (fictional data)", init=True)
    print(f"Demo workspace (fictional data) created at {ws}. Reference date: 2026-10-30.")


def fill(text: str, values: dict[str, str]) -> str:
    return re.sub(r"\{\{(\w+)\}\}", lambda m: values.get(m.group(1), m.group(0)), text)


def cmd_new_account(args: argparse.Namespace) -> None:
    ws: Path = args.workspace.expanduser()
    refuse_inside_repo(ws)
    slug = args.slug
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", slug):
        sys.exit("slug must be lowercase letters, digits and hyphens")
    folder = ws / "accounts" / slug
    if folder.exists():
        sys.exit(f"{folder} already exists")
    today = dt.date.today().isoformat()
    values = {"account": slug, "name": args.name or slug, "date": today}
    for sub in ("inbox", "archive", "episodes", "reviews"):
        (folder / sub).mkdir(parents=True)
        (folder / sub / ".gitkeep").touch()
    for tpl in sorted((REPO / "templates/account").glob("*.md")):
        (folder / tpl.name).write_text(fill(tpl.read_text(encoding="utf-8"), values), encoding="utf-8")
    commit(ws, f"new account: {slug}")
    print(f"Account created at {folder}")


def cmd_update(args: argparse.Namespace) -> None:
    ws: Path = args.workspace.expanduser()
    refuse_inside_repo(ws)
    if not (ws / "accounts").is_dir():
        sys.exit(f"{ws} does not look like a workspace (no accounts/ folder)")
    copy_rules(ws)
    commit(ws, "update rules and skills from Sales Copilot")
    print(f"Rules, skills, tools and templates refreshed in {ws}")


def parse_front_matter(text: str) -> tuple[dict[str, str], list[str]]:
    """Read the top-level keys of the YAML front matter with the standard library only.

    Returns (values, problems). It also reports plain values that a YAML parser would read
    differently from this one (": " or " #" inside an unquoted value), so that what is
    checked here is what the uploader sees.
    """
    if not text.startswith("---\n"):
        return {}, ["SKILL.md does not start with a '---' front matter line"]
    end = text.find("\n---", 3)
    if end == -1:
        return {}, ["front matter is not closed with a '---' line"]
    values: dict[str, str] = {}
    problems: list[str] = []
    key = None
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"([A-Za-z0-9_-]+):(?:\s+(.*))?$", line)
        if m and not line[0].isspace():
            key, value = m.group(1), (m.group(2) or "").strip()
            if key in values:
                problems.append(f"front matter key '{key}' appears twice")
            if value in (">", "|", ">-", "|-", ">+", "|+"):
                value = ""  # block scalar: the indented lines below are the value
            elif len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            elif value:
                if ": " in value or value.endswith(":") or " #" in value:
                    problems.append(f"{key}: an unquoted value must not contain ': ' or ' #' (YAML reads it differently)")
                if value[0] in "[{&*!|>'\"%@`":
                    problems.append(f"{key}: an unquoted value must not start with {value[0]!r}")
            values[key] = value
        elif line[0].isspace() and key:
            values[key] = (values[key] + " " + line.strip()).strip()
        else:
            problems.append(f"front matter line not understood: {line!r}")
    return values, problems


def upload_problems(folder: str, text: str) -> list[str]:
    """Limits the Claude skill upload enforces on SKILL.md (see FM_KEYS above for the sources)."""
    fm, problems = parse_front_matter(text)
    if not fm:
        return problems
    for key in sorted(set(fm) - FM_KEYS):
        problems.append(f"front matter key '{key}' is not allowed (allowed: {', '.join(sorted(FM_KEYS))})")
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not name:
        problems.append("name is missing or empty")
    else:
        if len(name) > NAME_MAX:
            problems.append(f"name has {len(name)} characters, the maximum is {NAME_MAX}")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
            problems.append(f"name '{name}' must be lowercase letters, digits and single hyphens, "
                            "not starting or ending with a hyphen")
        if name != folder:
            problems.append(f"name '{name}' differs from the folder name '{folder}'")
        for word in RESERVED_WORDS:
            if word in name:
                problems.append(f"name '{name}' contains the reserved word '{word}'")
    if not desc:
        problems.append("description is missing or empty")
    else:
        if len(desc) > DESCRIPTION_MAX:
            problems.append(f"description has {len(desc)} characters, the maximum is {DESCRIPTION_MAX}")
        if "<" in desc or ">" in desc:
            found = ", ".join(sorted(set(re.findall(r"<[^<>]*>|[<>]", desc))))
            problems.append(f"description contains angle brackets ({found}); the upload rejects them as XML tags")
    if len(fm.get("compatibility", "")) > COMPATIBILITY_MAX:
        problems.append(f"compatibility has {len(fm['compatibility'])} characters, the maximum is {COMPATIBILITY_MAX}")
    return problems


def zip_problems(target: Path) -> list[str]:
    """A skill zip as it is uploaded: one folder named like the zip, exactly one SKILL.md, valid front matter."""
    name = target.stem
    with zipfile.ZipFile(target) as zf:
        names = [n for n in zf.namelist() if not n.endswith("/")]
        outside = [n for n in names if not n.startswith(f"{name}/")]
        if outside:
            return [f"files outside the folder '{name}/': {', '.join(outside[:3])}"]
        skill_mds = [n for n in names if n.rsplit("/", 1)[-1] == "SKILL.md"]
        if skill_mds != [f"{name}/SKILL.md"]:
            return [f"expected exactly one SKILL.md at {name}/SKILL.md, found {skill_mds or 'none'}"]
        return upload_problems(name, zf.read(f"{name}/SKILL.md").decode("utf-8"))


def check_skills() -> list[str]:
    """Every skill must pass the upload limits, state the lock rule (CONVENTIONS §15) and carry the run report (§16)."""
    problems = []
    for skill in skills():
        text = (skill / "SKILL.md").read_text(encoding="utf-8")
        name = skill.name
        problems += [f"{name}: {p}" for p in upload_problems(name, text)]
        nested = [str(p.relative_to(skill)) for p in skill.rglob("SKILL.md") if p.parent != skill]
        if nested:
            problems.append(f"{name}: more than one SKILL.md in the skill folder ({', '.join(nested)})")
        if "CONVENTIONS §15" not in text:
            problems.append(f"{name}: no reference to the lock rule (CONVENTIONS §15)")
        if "CONVENTIONS §16" not in text:
            problems.append(f"{name}: no reference to the run report (CONVENTIONS §16)")
        blocks = re.findall(r"```text\n(RUN REPORT\n.*?)```", text, re.S)
        if len(blocks) != 1:
            problems.append(f"{name}: expected exactly one RUN REPORT block, found {len(blocks)}")
            continue
        lines = blocks[0].strip().splitlines()
        labels = [ln if ln == "RUN REPORT" else ln.split(":", 1)[0] + ":" for ln in lines]
        if tuple(labels) != REPORT_LINES:
            problems.append(f"{name}: RUN REPORT lines differ from CONVENTIONS §16: {labels}")
        elif lines[2] != f"skill: {name}":
            problems.append(f"{name}: RUN REPORT names '{lines[2]}'")
    return problems


def cmd_check(args: argparse.Namespace) -> None:
    problems = check_skills()
    zips: list[Path] = []
    if args.zips:
        folder = args.zips if args.zips.is_absolute() else REPO / args.zips
        zips = sorted(folder.glob("*.zip"))
        if not zips:
            problems.append(f"no skill zips found in {folder}")
        for z in zips:
            problems += [f"{z.name}: {p}" for p in zip_problems(z)]
    for p in problems:
        print(f"ERROR   {p}")
    print(f"{len(problems)} problem(s), {len(skills())} skill(s)" + (f", {len(zips)} zip(s)" if args.zips else ""))
    if problems:
        sys.exit(1)


def zip_dir(src: Path, target: Path, root_name: str) -> None:
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(src.rglob("*")):
            if f.name == ".lock":
                continue  # a lock left by a test run must never ship (CONVENTIONS §15)
            if f.is_file() and ".git" not in f.relative_to(src).parts:
                zf.write(f, Path(root_name) / f.relative_to(src))


def out_dir(arg: Path) -> Path:
    out = arg if arg.is_absolute() else REPO / arg
    out.mkdir(parents=True, exist_ok=True)
    return out


def package_skills(out: Path) -> list[Path]:
    made = []
    for skill in skills():
        target = out / f"{skill.name}.zip"
        zip_dir(skill, target, skill.name)
        made.append(target)
    # Never hand out a zip the Claude skill upload would reject.
    problems = [f"{z.name}: {p}" for z in made for p in zip_problems(z)]
    if problems:
        for p in problems:
            print(f"ERROR   {p}", file=sys.stderr)
        sys.exit(f"{len(problems)} problem(s): these skill zips would be rejected on upload")
    return made


def cmd_package(args: argparse.Namespace) -> None:
    for target in package_skills(out_dir(args.out)):
        print(f"packaged {target.name}")


def cmd_release(args: argparse.Namespace) -> None:
    out = out_dir(args.out)
    made = []
    skill_dir = out / "skills"
    skill_dir.mkdir(exist_ok=True)
    made += package_skills(skill_dir)
    with zipfile.ZipFile(out / "sales-copilot-skills.zip", "w", zipfile.ZIP_DEFLATED) as zf:
        for z in sorted(skill_dir.glob("*.zip")):
            zf.write(z, z.name)
    made.append(out / "sales-copilot-skills.zip")
    with tempfile.TemporaryDirectory() as tmp:
        empty, demo, rules = Path(tmp, "empty"), Path(tmp, "demo"), Path(tmp, "rules")
        for p in (empty, demo, rules):
            p.mkdir()
        build_empty(empty)
        build_demo(demo)
        copy_rules(rules)
        for src, name, root in ((empty, "sales-copilot-workspace.zip", "AccountDesk"),
                                (demo, "sales-copilot-demo-workspace.zip", "AccountDesk-demo"),
                                (rules, "sales-copilot-rules-update.zip", "AccountDesk")):
            zip_dir(src, out / name, root)
            made.append(out / name)
    for m in made:
        print(f"built {m.relative_to(out)}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("release"); p.add_argument("--out", type=Path, default=Path("dist"))
    p.set_defaults(fn=cmd_release)
    p = sub.add_parser("init"); p.add_argument("workspace", type=Path); p.set_defaults(fn=cmd_init)
    p = sub.add_parser("demo"); p.add_argument("workspace", type=Path); p.set_defaults(fn=cmd_demo)
    p = sub.add_parser("new-account"); p.add_argument("workspace", type=Path)
    p.add_argument("slug"); p.add_argument("--name"); p.set_defaults(fn=cmd_new_account)
    p = sub.add_parser("update"); p.add_argument("workspace", type=Path); p.set_defaults(fn=cmd_update)
    p = sub.add_parser("package"); p.add_argument("--out", type=Path, default=Path("dist"))
    p.set_defaults(fn=cmd_package)
    p = sub.add_parser("check"); p.add_argument("--zips", type=Path, help="also check the skill zips in this folder")
    p.set_defaults(fn=cmd_check)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
