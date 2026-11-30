#!/usr/bin/env python3
"""Install the marketing system into a Claude Code project.

Usage: python3 install.py [TARGET] [--latest]

Copies this package's own skills and the context template, then fetches each source in
sources.json at its pinned commit and installs its skills as <id>--<folder>.
--latest ignores the pins and uses each repository's default branch.
"""
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PRUNE = {".git", "node_modules", "tests", "test", "fixtures", "examples", "docs",
         ".gemini", ".codex", ".cursor", ".agents", ".github", "__pycache__"}
LICENCE = re.compile(r"^(licen[cs]e|copying|notice)(\.[a-z]+)?$", re.I)


def git(*args):
    subprocess.run(["git", *args], check=True)


def fetch(repo, dest, latest):
    shutil.rmtree(dest, ignore_errors=True)
    if latest:
        git("clone", "-q", "--depth", "1", repo["url"], dest)
    else:
        os.makedirs(dest)
        git("-C", dest, "init", "-q")
        git("-C", dest, "fetch", "-q", "--depth", "1", repo["url"], repo["commit"])
        git("-C", dest, "checkout", "-q", "FETCH_HEAD")
    return subprocess.check_output(["git", "-C", dest, "rev-parse", "HEAD"], text=True).strip()


def skill_dirs(repo_dir, exclude):
    found = []
    for root, dirs, files in os.walk(repo_dir):
        dirs[:] = sorted(d for d in dirs if d not in PRUNE)
        rel = os.path.relpath(root, repo_dir).replace(os.sep, "/") + "/"
        if "SKILL.md" in files and not any(rel.startswith(p) for p in exclude):
            found.append((rel.count("/"), rel, root))
    return [(rel, root) for _, rel, root in sorted(found)]


def copy_if_missing(src, dest):
    if not os.path.exists(dest):
        shutil.copy2(src, dest)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    latest = "--latest" in sys.argv
    target = os.path.abspath(args[0] if args else os.getcwd())
    work = os.path.join(target, ".marketing")
    skills = os.path.join(target, ".claude", "skills")
    upstream = os.path.join(work, "upstream")
    for d in (skills, upstream, *(os.path.join(work, d) for d in
              ("research", "strategy", "production", "measurement"))):
        os.makedirs(d, exist_ok=True)

    # Package-owned skills and files. Existing context and unrelated skills are left alone.
    own = os.path.join(HERE, ".claude", "skills")
    for retired in ("hand-first",):  # renamed skills from earlier versions
        shutil.rmtree(os.path.join(skills, retired), ignore_errors=True)
    for name in sorted(os.listdir(own)):
        dest = os.path.join(skills, name)
        shutil.rmtree(dest, ignore_errors=True)
        shutil.copytree(os.path.join(own, name), dest)
    copy_if_missing(os.path.join(HERE, "templates", "context.md"), os.path.join(work, "context.md"))
    shutil.copy2(os.path.join(HERE, "CLAUDE.md"), os.path.join(target, "CLAUDE.marketing.md"))
    for name, line in (("CLAUDE.md", "@CLAUDE.marketing.md"), (".gitignore", ".marketing/upstream/")):
        path = os.path.join(target, name)
        text = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        if line not in text.splitlines():
            open(path, "a", encoding="utf-8").write(("\n" if text and not text.endswith("\n") else "") + line + "\n")

    ledger_path = os.path.join(work, "installed.json")
    ledger = json.load(open(ledger_path)) if os.path.exists(ledger_path) else {}
    sources = json.load(open(os.path.join(HERE, "sources.json"), encoding="utf-8"))["repositories"]
    out = ["# Installed sources", "",
           "Skills are installed as `<id>--<folder>`. Upstream files may name sibling skills by",
           "their original name; map them with the tables below.", ""]
    total = 0

    for repo in sources:
        rid = repo["id"]
        print(f"Fetching {rid} ...", flush=True)
        src = os.path.join(upstream, rid)
        sha = fetch(repo, src, latest)
        licences = [f for f in sorted(os.listdir(src)) if LICENCE.match(f)]
        if not licences:
            sys.exit(f"{rid} has no licence file; refusing to install it.")

        for slug in ledger.get(rid, []):  # replace only what this installer put there
            shutil.rmtree(os.path.join(skills, slug), ignore_errors=True)

        rows, done = [], []
        for rel, root in skill_dirs(src, repo.get("exclude", [])):
            leaf = os.path.basename(root) if rel != "./" else rid
            slug = re.sub(r"[^a-z0-9_-]", "-", f"{rid}--{leaf}".lower())
            dest = os.path.join(skills, slug)
            if os.path.exists(dest):
                continue
            shutil.copytree(root, dest, ignore=shutil.ignore_patterns(".git", "node_modules", "__pycache__"))
            for f in licences:
                shutil.copy2(os.path.join(src, f), os.path.join(dest, "UPSTREAM-" + f))
            md = os.path.join(dest, "SKILL.md")
            text = open(md, encoding="utf-8").read()
            m = re.search(r"(?m)^name:\s*([^\r\n]+)", text)
            original = m.group(1).strip().strip("'\"") if m else leaf
            text = re.sub(r"(?m)^name:\s*[^\r\n]+", f"name: {slug}", text, count=1)
            open(md, "w", encoding="utf-8", newline="").write(text)
            done.append(slug)
            rows.append(f"| `{slug}` | `{original}` |")

        ledger[rid] = done
        total += len(done)
        out += [f"## {rid}", f"{repo['url']} @ `{sha}` ({', '.join(licences)})", "",
                "| Installed | Original |", "|---|---|", *rows, ""]

    json.dump(ledger, open(ledger_path, "w"), indent=2)
    open(os.path.join(work, "SOURCES.md"), "w", encoding="utf-8").write("\n".join(out))
    print(f"\nInstalled {total} skills into {target}")
    print("Open it in Claude Code and ask: Set up this business in the marketing system.")


if __name__ == "__main__":
    main()
