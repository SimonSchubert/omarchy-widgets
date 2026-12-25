#!/usr/bin/env python3
"""Writes themes.json, the community themes themes.omarchy.org lists, for the
launcher's theme store: each theme's title, repo and screenshots as the
marketplace's catalog has them, in its order, with GitHub's numbers and files
for sorting and previews.

  GITHUB_TOKEN=... tools/themes.py themes.json [--previous old-themes.json]

The catalog is published by omacom/omarchy-theme-registry every 6 hours. Stars, creation dates and each
repo's head commit come from GitHub's GraphQL API, 50 repos a call. A repo's
files (its wallpapers, its colors file and their size) come from its git tree,
one REST call each, so only repos whose head moved since --previous are asked
again; the rest keep the previous answer. A repo GitHub doesn't answer about
keeps what --previous had, or goes out without numbers.

The format is read by launchers already installed: only add keys. A change
they couldn't read goes into a new file next to this one. Launchers up to 2.2.0
skip a theme whose "image" isn't on https://omarchy.org/, so it stays there
although the site no longer has those files; "thumb" (480 px wide) and "preview"
(1200 px) are the screenshots.

  {"version": 1, "generated": "2026-11-28T12:00:00Z", "source": "https://themes.omarchy.org/",
   "themes": [{"title": "Batman", "repo": "https://github.com/owner/name",
               "image": "https://omarchy.org/assets/themes/batman.webp",
               "thumb": "https://cdn.themes.omarchy.org/v1/previews/batman/<commit>/480.webp",
               "preview": "https://cdn.themes.omarchy.org/v1/previews/batman/<commit>/1200.webp",
               "created": "2025-09-01T10:00:00Z", "stars": 12,
               "colors": "colors.toml", "wallpapers": ["backgrounds/1.png"], "bytes": 3000000}]}

Every key but title, repo and image may be missing: unknown. When "bytes" is
there the files were read, and a missing "colors" means the repo has none.
Exits non-zero when the catalog has no themes in it or GitHub fails altogether; CI
then keeps the published copy.
"""
import json, os, re, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

PAGE = "https://themes.omarchy.org/"
CATALOG = "https://cdn.themes.omarchy.org/v1/catalog.json"
PREVIEWS = "https://cdn.themes.omarchy.org/v1/previews/"
OLD_IMAGES = "https://omarchy.org/assets/themes/"
SLUG = re.compile(r"^[A-Za-z0-9_-][A-Za-z0-9._-]*$")
REPO = re.compile(r"^https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:\.git)?/?$")
# The launcher's IMAGE_EXTENSIONS, and its order of colors files: colors.toml before alacritty.toml.
IMAGE_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}
COLORS_FILES = ["colors.toml", "alacritty.toml"]
BATCH = 50
READERS = 8
ASKERS = 3
TIMEOUT = 15
ATTEMPTS = 4
TOKEN = os.environ.get("GITHUB_TOKEN", "")


def get(url, body=None):
    headers = {"User-Agent": "omarchy-widgets-themes", "Accept": "application/vnd.github+json"}
    if TOKEN and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, data=body, headers=headers)
    for attempt in range(1, ATTEMPTS + 1):
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code < 500 or attempt == ATTEMPTS:
                raise
            time.sleep(5 * attempt)
        except OSError:
            if attempt == ATTEMPTS:
                raise


def listed_themes(previous):
    catalog = json.loads(get(CATALOG))
    if catalog.get("schema_version") != 1:
        sys.exit(f"{CATALOG} has schema_version {catalog.get('schema_version')}, this reads 1")
    out, seen = [], set()
    for t in catalog["themes"]:
        m = REPO.match(t["repo"])
        thumb, preview = t["preview"]["thumb"], t["preview"]["src"]
        if not m or not SLUG.match(t["slug"]) or not thumb.startswith(PREVIEWS) or not preview.startswith(PREVIEWS):
            print(f"skipped {t['slug']}: {t['repo']} {thumb}", file=sys.stderr)
            continue
        key = f"{m[1]}/{m[2]}".lower()
        if key in seen:
            continue
        seen.add(key)
        repo = f"https://github.com/{m[1]}/{m[2]}"
        # The address a launcher may have the old screenshot cached under.
        image = previous.get(repo.lower(), {}).get("image") or f"{OLD_IMAGES}{t['slug']}.webp"
        out.append({"title": t["name"].strip(), "repo": repo, "image": image, "thumb": thumb, "preview": preview, "_owner": m[1], "_name": m[2]})
    return out


def graphql_stats(themes):
    """Stars, creation date and head commit, by index into themes; GitHub's null for a repo that's gone."""
    def ask(start):
        fields = " ".join(
            f'r{start + i}: repository(owner: {json.dumps(t["_owner"])}, name: {json.dumps(t["_name"])}) '
            "{ createdAt stargazerCount defaultBranchRef { target { oid } } }"
            for i, t in enumerate(themes[start : start + BATCH])
        )
        answer = json.loads(get("https://api.github.com/graphql", json.dumps({"query": "{ " + fields + " }"}).encode()))
        if answer.get("data") is None:
            raise RuntimeError(f"GraphQL: {answer.get('errors')}")
        return {int(key[1:]): repo for key, repo in answer["data"].items() if repo}

    out = {}
    with ThreadPoolExecutor(ASKERS) as pool:
        for part in pool.map(ask, range(0, len(themes), BATCH)):
            out.update(part)
    return out


def repo_files(owner, name, oid):
    tree = json.loads(get(f"https://api.github.com/repos/{owner}/{name}/git/trees/{oid}?recursive=1"))
    sizes = {e["path"]: e.get("size", 0) for e in tree.get("tree", []) if e.get("type") == "blob"}
    wallpapers = sorted(
        p for p in sizes
        if p.startswith("backgrounds/") and "/" not in p[len("backgrounds/") :] and p.rsplit(".", 1)[-1].lower() in IMAGE_EXTENSIONS
    )
    files = {"wallpapers": wallpapers, "bytes": sum(sizes.values())}
    colors = next((f for f in COLORS_FILES if f in sizes), None)
    if colors:
        files["colors"] = colors
    return files


def files_or_none(theme, oid):
    try:
        return repo_files(theme["_owner"], theme["_name"], oid)
    except (OSError, ValueError) as e:
        print(f"no files for {theme['repo']}: {e}", file=sys.stderr)
        return None


def head_of(repo):
    return ((repo or {}).get("defaultBranchRef") or {}).get("target", {}).get("oid")


def main():
    args = sys.argv[1:]
    previous = {}
    if "--previous" in args:
        i = args.index("--previous")
        path = args[i + 1]
        del args[i : i + 2]
        try:
            with open(path) as f:
                previous = {t["repo"].lower(): t for t in json.load(f).get("themes", [])}
        except (OSError, ValueError) as e:
            print(f"no previous catalog: {e}", file=sys.stderr)
    if len(args) != 1 or not TOKEN:
        sys.exit(__doc__)
    themes = listed_themes(previous)
    if not themes:
        sys.exit(f"{CATALOG} has no themes this can read")
    stats = graphql_stats(themes)
    olds = [previous.get(t["repo"].lower(), {}) for t in themes]
    moved = [i for i, old in enumerate(olds) if head_of(stats.get(i)) and (head_of(stats[i]) != old.get("head") or "bytes" not in old)]
    with ThreadPoolExecutor(READERS) as pool:
        read = dict(zip(moved, pool.map(lambda i: files_or_none(themes[i], head_of(stats[i])), moved)))
    for i, t in enumerate(themes):
        old, repo = olds[i], stats.get(i)
        if repo is None:
            # Gone or not answered: what was known stays.
            t.update({k: v for k, v in old.items() if k not in t and k != "_head"})
            continue
        t["created"] = repo["createdAt"]
        t["stars"] = repo["stargazerCount"]
        head = head_of(repo)
        files = read.get(i)
        if files is None:
            files = {k: old[k] for k in ("colors", "wallpapers", "bytes") if head and k in old}
            head = head and old.get("head")
        t.update(files)
        if head:
            t["head"] = head
    for t in themes:
        del t["_owner"], t["_name"]
    catalog = {
        "version": 1,
        "generated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": PAGE,
        "themes": themes,
    }
    with open(args[0], "w") as f:
        json.dump(catalog, f, ensure_ascii=False, separators=(",", ":"))
    print(f"{len(themes)} themes, {len(stats)} answered by GitHub, {len(moved)} trees read", file=sys.stderr)


if __name__ == "__main__":
    main()
