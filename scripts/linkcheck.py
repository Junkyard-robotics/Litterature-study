"""Open every link in data/ and print a Markdown report. Never edits data, never fails the build.

  python scripts/linkcheck.py >> "$GITHUB_STEP_SUMMARY"

202 (bot challenge), 403 and 429 count as "not checked", not as dead.
"""
import concurrent.futures, pathlib, sys, urllib.error, urllib.request
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
NOT_CHECKED = {202, 403, 429}


def links():
    seen = {}
    for kind in ("papers", "repos", "resources"):
        for r in yaml.safe_load((ROOT / "data" / f"{kind}.yaml").read_text(encoding="utf-8")):
            if r.get("url"):
                seen.setdefault(r["url"], r.get("id") or r.get("repo") or r["name"])
    return seen


def probe(url):
    headers = {"User-Agent": "literature-linkcheck"}
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers=headers)
            with urllib.request.urlopen(req, timeout=20) as resp:
                return resp.status
        except urllib.error.HTTPError as e:
            if method == "GET" or e.code not in (403, 404, 405, 429, 501):
                return e.code
        except Exception as e:
            if method == "GET":
                return type(e).__name__
    return "error"


def main():
    seen = links()
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        results = dict(zip(seen, pool.map(probe, seen)))
    ok = [u for u, s in results.items() if s == 200]
    skipped = {u: s for u, s in results.items() if s in NOT_CHECKED}
    dead = {u: s for u, s in results.items() if u not in ok and u not in skipped}
    print(f"## Link report\n\n{len(ok)} open, {len(skipped)} not checked (202, 403 or 429), {len(dead)} dead or failing.\n")
    for title, rows in (("Dead or failing", dead), ("Not checked", skipped)):
        if rows:
            print(f"### {title}\n")
            print("\n".join(f"- {s}: {u} ({seen[u]})" for u, s in sorted(rows.items(), key=lambda x: x[1].__str__())) + "\n")


if __name__ == "__main__":
    main()
