# retro.stkgaming.us

Source for **STK Retro Lab**, the project site and build log for Jasper's retro
computer hardware and software.

It's a small static site. `build.py` turns Markdown into HTML in `dist/`, and a
GitHub Action publishes it to GitHub Pages every time you push to `main`.

## Write and preview locally

```bash
pip install -r requirements.txt
python build.py --serve      # http://localhost:8000
```

## Add a blog post

Create `content/posts/YYYY-MM-DD-short-name.md`:

```markdown
---
title: "What I fixed this week"
summary: "One or two sentences for the blog list and the feed."
projects: [pico506]          # project file names this post belongs to
draft: false                 # true keeps it off the site
---

Write the post in Markdown. Fenced code blocks and tables work.
Images go in static/img/ and are linked as ![alt](/img/photo.jpg).
```

A post shows up on the blog, on the home page, in `feed.xml`, and in the
"Build log" section of every project it lists.

## Add or edit a project

Each project is `content/projects/<name>.md`. The front matter controls the
listing and the page header:

| Field | Meaning |
|---|---|
| `title` | Page title |
| `machine` | One of the keys under `machines:` in `site.yml` |
| `kind` | e.g. `Hardware`, `Software`, `Hardware + Firmware` |
| `status` | Free text. Starting with "Working" shows green. "Beta", "known" or "Experimental" shows red. Anything else shows amber. |
| `order` | Sort order within its machine |
| `summary` | One-line description |
| `repo` | GitHub URL. Leave `""` to show "Repository coming soon". |
| `specs` | List of `["Label", "Value"]` pairs for the "At a glance" box |

Everything below the front matter is the write-up.

**Still to fill in:** `repo` links for the Kaypro HDMI adapter, Kaypro keyboard,
Apple IIe keyboard, CoCo 2 keyboard and video adapter, serial sound card,
CP/M-65 port and hddiag. The CoCo 2 keyboard has no write-up yet.

## Deploy to retro.stkgaming.us

1. Create a GitHub repo (for example `jasperhax0r/retro-site`) and push this
   folder to its `main` branch.
2. In the repo: **Settings → Pages → Build and deployment → Source: GitHub
   Actions**.
3. At your DNS provider for `stkgaming.us`, add a **CNAME** record:
   `retro` → `jasperhax0r.github.io`
4. Back in **Settings → Pages**, enter `retro.stkgaming.us` as the custom
   domain. Once the certificate is issued, tick **Enforce HTTPS**.

Each push to `main` then rebuilds and redeploys the site in about a minute.

### Hosting it somewhere else instead

Run `python build.py` and upload the contents of `dist/` to any web server.
Links are relative, so it works from any folder.
