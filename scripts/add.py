"""Add a source to data/ from an arXiv, DOI or GitHub link.

  python scripts/add.py https://arxiv.org/abs/2102.02202 --topic 01 --priority core

Reads title, authors, year and venue from arXiv or Crossref, and the licence and last commit date from GitHub.
Refuses a source that is already listed and prints the existing entry. Never writes a description:
the new entry has an empty `summary`, so `python scripts/build.py --check` fails until someone writes it.
"""
import argparse, json, os, pathlib, re, sys, urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
KINDS = ("papers", "repos", "resources")
ATOM = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}
ARXIV_ID = r"(\d{4}\.\d{4,5}|[a-z\-]+(?:\.[A-Za-z]{2})?/\d{7})"


def fetch(url):
    """Return the body of url as text. Raise LookupError on 404."""
    headers = {"User-Agent": "literature-add-script"}
    if "api.github.com" in url and os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as resp:
            return resp.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            raise LookupError(url) from e
        raise


def parse_link(link):
    """Return (kind, id) with kind in arxiv, doi, github."""
    link = link.strip()
    if m := re.search(r"github\.com/([\w.\-]+)/([\w.\-]+)", link):
        name = m[2][:-4] if m[2].endswith(".git") else m[2]
        return "github", f"{m[1]}/{name}"
    if m := re.search(r"arxiv\.org/(?:abs|pdf)/" + ARXIV_ID, link, re.I) or re.match(r"arxiv:\s*" + ARXIV_ID, link, re.I):
        return "arxiv", m[1]
    if m := re.search(r"(10\.\d{4,9}/[^\s?#]+)", link):
        doi = m[1].rstrip(".,;)")
        if a := re.fullmatch(r"10\.48550/arxiv\.(.+)", doi, re.I):
            return "arxiv", a[1]
        return "doi", doi
    raise ValueError(f"Not an arXiv, DOI or GitHub link: {link}")


def canon(kind, ident):
    ident = re.sub(r"v\d+$", "", ident) if kind == "arxiv" else ident
    return f"{kind}:{ident.lower().rstrip('/')}"


def canon_url(url):
    try:
        return canon(*parse_link(url))
    except ValueError:
        return None


def load_entries(data_dir):
    return [(k, r) for k in KINDS for r in yaml.safe_load((data_dir / f"{k}.yaml").read_text(encoding="utf-8")) or []]


def find_existing(entries, keys):
    for kind, r in entries:
        mine = {canon_url(r.get("url") or ""), canon("github", r["repo"]) if r.get("repo") else None}
        if mine & keys:
            return kind, r


def arxiv_record(ident, fetch):
    root = ET.fromstring(fetch("https://export.arxiv.org/api/query?id_list=" + urllib.parse.quote(ident)))
    entry = root.find("a:entry", ATOM)
    if entry is None or entry.find("a:title", ATOM) is None or entry.find("a:title", ATOM).text.strip().lower() == "error":
        raise LookupError(f"arXiv has no record {ident}")
    doi = entry.find("x:doi", ATOM)
    return {
        "title": " ".join(entry.find("a:title", ATOM).text.split()),
        "names": [a.find("a:name", ATOM).text.split()[-1] for a in entry.findall("a:author", ATOM)],
        "year": int(entry.find("a:published", ATOM).text[:4]),
        "venue": "arXiv",
        "url": f"https://arxiv.org/abs/{ident}",
        "linked": {canon("doi", doi.text.strip())} if doi is not None and doi.text else set(),
    }


def arxiv_ids_for_doi(doi, fetch):
    root = ET.fromstring(fetch("https://export.arxiv.org/api/query?search_query=" + urllib.parse.quote(f'doi:"{doi}"') + "&max_results=3"))
    ids = (e.find("a:id", ATOM).text for e in root.findall("a:entry", ATOM))
    return {canon("arxiv", m[1]) for i in ids if (m := re.search(r"arxiv\.org/abs/" + ARXIV_ID, i))}


def crossref_record(doi, fetch):
    m = json.loads(fetch("https://api.crossref.org/works/" + urllib.parse.quote(doi)))["message"]
    date = (m.get("issued") or m.get("published") or m.get("created"))["date-parts"][0][0]
    linked = {canon("arxiv", i["id"]) for i in m.get("relation", {}).get("has-preprint", []) if i.get("id-type") == "arxiv"}
    return {
        "title": " ".join(re.sub(r"<[^>]+>", "", m["title"][0]).split()),
        "names": [a["family"] for a in m.get("author", []) if a.get("family")],
        "year": int(date),
        "venue": (m.get("container-title") or [m.get("publisher", "")])[0],
        "url": "https://doi.org/" + m["DOI"],
        "linked": linked | arxiv_ids_for_doi(m["DOI"], fetch),
    }


def github_record(repo, fetch):
    try:
        commits = json.loads(fetch(f"https://api.github.com/repos/{repo}/commits?per_page=1"))
    except LookupError:
        raise LookupError(f"GitHub has no repository {repo}")
    try:
        lic = json.loads(fetch(f"https://api.github.com/repos/{repo}/license"))["license"]
        licence = lic["name"] if lic["spdx_id"] in (None, "NOASSERTION") else lic["spdx_id"]
    except LookupError:
        licence = "No licence file"
    return {"repo": repo, "url": f"https://github.com/{repo}", "licence": licence,
            "last_commit": commits[0]["commit"]["committer"]["date"][:10]}


def authors(names):
    if len(names) > 2:
        return names[0] + " et al."
    return " and ".join(names)


def slug(title):
    words = re.findall(r"[a-z0-9]+", title.lower())
    out = ""
    for w in words:
        if len(out) + len(w) > 60:
            break
        out += ("-" if out else "") + w
    return out


def short(title):
    head = title.split(":")[0] if ":" in title else title
    return " ".join(head.split()[:6])


def append(path, entry):
    text = path.read_text(encoding="utf-8")
    text += "" if text.endswith("\n") else "\n"
    path.write_text(text + yaml.safe_dump([entry], sort_keys=False, allow_unicode=True, width=120), encoding="utf-8")


def add(link, topic="", priority="context", read="notes", data_dir=ROOT / "data", fetch=fetch):
    """Return (message, exit code)."""
    kind, ident = parse_link(link)
    entries = load_entries(data_dir)
    keys = {canon(kind, ident)}
    if hit := find_existing(entries, keys):
        return "Already listed:\n" + yaml.safe_dump(hit[1], sort_keys=False, allow_unicode=True, width=120), 1
    try:
        if kind == "github":
            rec = github_record(ident, fetch)
            entry = {"repo": rec["repo"], "url": rec["url"], "topic": topic, "priority": priority,
                     "licence": rec["licence"], "last_commit": rec["last_commit"], "summary": ""}
            file = "repos.yaml"
        else:
            rec = arxiv_record(ident, fetch) if kind == "arxiv" else crossref_record(ident, fetch)
            if hit := find_existing(entries, keys | rec["linked"]):
                return "Already listed (the record links both):\n" + yaml.safe_dump(hit[1], sort_keys=False, allow_unicode=True, width=120), 1
            entry = {"id": slug(rec["title"]), "short": short(rec["title"]), "title": rec["title"], "authors": authors(rec["names"]),
                     "year": rec["year"], "venue": rec["venue"], "url": rec["url"], "topic": topic, "priority": priority,
                     "read": read, "summary": "", "code": None}
            file = "papers.yaml"
    except LookupError as e:
        return f"No such record: {e}", 2
    append(data_dir / file, entry)
    return (f"Added to data/{file} with an empty summary. Write the summary in your own words, set topic and importance, "
            "then run `python scripts/build.py`."), 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("link")
    ap.add_argument("--topic", default="", help="topic key, for example 03")
    ap.add_argument("--priority", default="context", choices=("core", "useful", "context"))
    ap.add_argument("--read", default="notes", choices=("full", "abstract", "notes"), help="how far you read it (papers only)")
    args = ap.parse_args(argv)
    try:
        message, code = add(args.link, args.topic, args.priority, args.read)
    except (ValueError, urllib.error.URLError) as e:
        message, code = str(e), 2
    print(message, file=sys.stderr if code else sys.stdout)
    sys.exit(code)


if __name__ == "__main__":
    main()
