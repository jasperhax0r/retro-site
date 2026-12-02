#!/usr/bin/env python3
"""Build the STK Retro Lab site into ./dist.

Usage:
    pip install -r requirements.txt
    python build.py            # build once
    python build.py --serve    # build and serve on http://localhost:8000

Content lives in:
    site.yml                 site title, intro, machine labels/colours
    content/projects/*.md    one file per project (front matter + write-up)
    content/posts/*.md       blog posts, named YYYY-MM-DD-slug.md
    static/                  copied as-is (CSS, images, CNAME)
"""
import datetime as dt
import html
import re
import shutil
import sys
from pathlib import Path

import markdown
import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).parent
OUT = ROOT / "dist"
FRONT = re.compile(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", re.S)


def read_md(path):
    text = path.read_text(encoding="utf-8")
    m = FRONT.match(text)
    meta, body = (yaml.safe_load(m.group(1)) or {}, m.group(2)) if m else ({}, text)
    md = markdown.Markdown(extensions=["fenced_code", "tables", "codehilite", "toc", "sane_lists"],
                           extension_configs={"codehilite": {"guess_lang": False}})
    meta["html"] = md.convert(body).strip()
    meta["text"] = body
    return meta


def load_projects(machines):
    projects = []
    for p in sorted((ROOT / "content/projects").glob("*.md")):
        d = read_md(p)
        d["slug"] = p.stem
        d["url"] = f"/projects/{p.stem}/"
        d["machine_info"] = machines.get(d.get("machine"), {"name": d.get("machine", ""), "color": "#aaa"})
        d.setdefault("specs", [])
        d.setdefault("repo", "")
        projects.append(d)
    projects.sort(key=lambda d: d.get("order", 99))
    return projects


def load_posts(projects_by_slug):
    posts = []
    for p in (ROOT / "content/posts").glob("*.md"):
        m = re.match(r"(\d{4}-\d{2}-\d{2})-(.+)", p.stem)
        if not m:
            print(f"skipping {p.name}: name must be YYYY-MM-DD-slug.md")
            continue
        d = read_md(p)
        if d.get("draft"):
            continue
        d["date"] = dt.date.fromisoformat(m.group(1))
        d["slug"] = m.group(2)
        d["url"] = f"/blog/{m.group(2)}/"
        refs = d.get("projects") or []
        if isinstance(refs, str):
            refs = [refs]
        d["project_refs"] = [projects_by_slug[r] for r in refs if r in projects_by_slug]
        for r in refs:
            if r not in projects_by_slug:
                print(f"warning: {p.name} references unknown project '{r}'")
        words = len(re.findall(r"\w+", d["text"]))
        d["minutes"] = max(1, round(words / 220))
        posts.append(d)
    posts.sort(key=lambda d: d["date"], reverse=True)
    return posts


def build():
    site = yaml.safe_load((ROOT / "site.yml").read_text(encoding="utf-8"))
    site["year"] = dt.date.today().year
    machines = site.get("machines", {})
    projects = load_projects(machines)
    by_slug = {p["slug"]: p for p in projects}
    posts = load_posts(by_slug)
    for p in projects:
        p["posts"] = [x for x in posts if p in x["project_refs"]]

    env = Environment(loader=FileSystemLoader(ROOT / "templates"),
                      autoescape=select_autoescape(["html", "xml"]))
    env.globals.update(site=site, machines=machines)

    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "static", OUT)

    preview = "--preview" in sys.argv  # explicit index.html links, for hosts without directory indexes

    def render(template, path, **ctx):
        dest = OUT / path.lstrip("/")
        if path.endswith("/"):
            dest = dest / "index.html"
        depth = len(dest.relative_to(OUT).parts) - 1
        root = "../" * depth

        def u(url):
            """Turn a site path like /projects/x/ into a link relative to this page."""
            if url.startswith(("http://", "https://", "#", "mailto:")):
                return url
            url, _, frag = url.partition("#")
            rel = root + url.lstrip("/")
            if preview and (rel == "" or rel.endswith("/")):
                rel += "index.html"
            rel = rel or "./"
            return rel + ("#" + frag if frag else "")

        out = env.get_template(template).render(u=u, path=path, **ctx)
        if not path.endswith((".xml", "404.html")):
            # site-absolute links written in Markdown (e.g. /projects/) become relative too
            out = re.sub(r'(href|src)="(/(?!/)[^"]*)"', lambda m: f'{m[1]}="{u(m[2])}"', out)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(out, encoding="utf-8")

    # Group projects by machine, keeping the order machines appear in site.yml
    groups = []
    for key, info in machines.items():
        items = [p for p in projects if p.get("machine") == key]
        if items:
            groups.append({"key": key, "info": info, "projects": items})

    render("index.html", "/", projects=projects, posts=posts[:4], groups=groups, page="home")
    render("projects.html", "/projects/", groups=groups, projects=projects, page="projects",
           title="Projects")
    for p in projects:
        render("project.html", p["url"], project=p, page="projects", title=p["title"],
               description=p.get("summary", ""))
    render("blog.html", "/blog/", posts=posts, page="blog", title="Blog")
    for i, post in enumerate(posts):
        newer = posts[i - 1] if i > 0 else None
        older = posts[i + 1] if i + 1 < len(posts) else None
        render("post.html", post["url"], post=post, newer=newer, older=older, page="blog",
               title=post["title"], description=post.get("summary", ""))
    render("about.html", "/about/", page="about", title="About")
    render("404.html", "/404.html", page="", title="Not found")
    render("feed.xml", "/feed.xml", posts=posts[:20],
           now=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))

    print(f"built {len(projects)} projects, {len(posts)} posts -> {OUT}")


if __name__ == "__main__":
    build()
    if "--serve" in sys.argv:
        import functools
        import http.server
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))
        print("serving on http://localhost:8000")
        http.server.ThreadingHTTPServer(("", 8000), handler).serve_forever()
