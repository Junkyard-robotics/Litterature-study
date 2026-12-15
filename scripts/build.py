"""Build and check the reading pages from data/*.yaml.

  python scripts/build.py                          rebuild the pages, literature.json and references.bib
  python scripts/build.py --check                  fail if the data is invalid or a generated file is out of date
  python scripts/build.py --overlay DIR --out DIR  write an internal copy that adds the private notes in an overlay folder
  python scripts/build.py --leaks DIR              fail if a file in this repository holds a link or note from the overlay
"""
import argparse, collections, json, pathlib, re, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
PRIO = {"core": "Core", "useful": "Useful", "context": "Context"}
READ = {"full": "In full", "abstract": "Abstract", "notes": "Notes"}
KINDS = ("papers", "repos", "resources")
NEED = {
    "papers": ["id", "short", "title", "authors", "year", "venue", "url", "topic", "priority", "read", "summary"],
    "repos": ["repo", "url", "topic", "priority", "licence", "last_commit", "summary"],
    "resources": ["name", "topic", "priority", "summary"],
}
INTERNAL = {"use", "private", "origin"}
FULL_READ = ("result", "limits", "read_on", "version")


def read_yaml(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def key(row):
    return row.get("id") or row.get("repo") or row["name"]


def load(overlay=None):
    data = {k: read_yaml(ROOT / "data" / f"{k}.yaml") for k in KINDS}
    meta = read_yaml(ROOT / "data" / "meta.yaml")
    errors = [f"{k}: {key(r)}: field {f} belongs in the overlay" for k in KINDS for r in data[k] for f in sorted(INTERNAL & set(r))]
    if overlay:
        extra = read_yaml(overlay / "meta.yaml")
        for k in ("repos", "resources"):
            data[k] += read_yaml(overlay / f"{k}.yaml")
        for k, topics in extra["topics"].items():
            meta["topics"][k] = sorted(meta["topics"][k] + topics, key=lambda t: t["key"])
        meta["first"], meta["open"] = extra["first"], meta["open"] + extra["open"]
        uses = read_yaml(overlay / "uses.yaml")
        known = {key(r) for k in KINDS for r in data[k]}
        errors += [f"uses.yaml: {k} is not in the data" for k in uses if k not in known]
        for k in KINDS:
            for r in data[k]:
                r["use"] = uses.get(key(r), {}).get("use", "")
    errors += check(data, meta, bool(overlay))
    if errors:
        sys.exit("\n".join(errors))
    return data, meta


def check(data, meta, full):
    errors, seen = [], set()
    for kind in KINDS:
        topics = {t["key"] for t in meta["topics"][kind]}
        for r in data[kind]:
            name = f"{kind}: {key(r) if any(r.get(f) for f in ('id', 'repo', 'name')) else r}"
            errors += [f"{name}: missing {f}" for f in NEED[kind] if r.get(f) in (None, "")]
            if r.get("topic") not in topics:
                errors.append(f"{name}: unknown topic {r.get('topic')}")
            if r.get("priority") not in PRIO:
                errors.append(f"{name}: unknown priority {r.get('priority')}")
            if kind == "papers" and r.get("read") not in READ:
                errors.append(f"{name}: unknown read level {r.get('read')}")
            if kind == "papers" and r.get("read") == "full":
                errors += [f"{name}: read is full but {f} is missing" for f in FULL_READ if r.get(f) in (None, "")]
            for value in {str(key(r)).lower(), str(r.get("url") or key(r)).lower().rstrip("/")}:
                if value in seen:
                    errors.append(f"{name}: duplicate {value}")
                seen.add(value)
    names = {key(r) for k in KINDS for r in data[k]}
    errors += [f"papers: {p['id']}: {p['code']} is not in repos.yaml" for p in data["papers"] if p.get("code") and p["code"] not in names]
    errors += [f"meta: {i} is not in the data" for i, _ in meta["first"] if i not in names]
    errors += [f"reading list {l['slug']}: {i} is not in the data" for l in meta["reading_lists"] for s in l["stages"] for i in s[2] if i not in names]
    return errors


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def table(head, rows):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + " --- |" * len(head)] + ["| " + " | ".join(cell(c) for c in r) + " |" for r in rows])


def slug(topic):
    return topic["key"] + "-" + "-".join(re.findall(r"\w+", topic["title"].lower()))


def link(r):
    name = r.get("short") or key(r)
    return f"[{name}]({r['url']})" if r.get("url") else name


def what(r):
    """Description, plus the result and limits of a paper that was read in full."""
    extra = "".join(f"<br>**{h}:** {r[f]}" for f, h in (("result", "Result"), ("limits", "Limits")) if r.get(f))
    return r["summary"] + extra


def paper_page(topic, rows, full):
    out = [f"# {topic['title']}", "", topic["covers"] + ".", ""]
    for prio, name in PRIO.items():
        part = sorted((r for r in rows if r["priority"] == prio), key=lambda r: (-r["year"], r["short"].lower()))
        if part:
            body = [[f"**{link(r)}**<br>{r['title']}. {r['authors']}, {r['venue']}", r["year"], what(r)] + ([r["use"]] if full else [])
                    + [READ[r["read"]], f"[repo](https://github.com/{r['code']})" if r.get("code") else ""] for r in part]
            out += [f"## {name}", "", table(["Paper", "Year", "What it is"] + (["Use for Junkyard"] if full else []) + ["Read", "Code"], body), ""]
    return "\n".join(out + ["[Back to the index](../README.md)", ""])


def list_page(title, intro, topics, rows, full, extra):
    out = [f"# {title}", "", intro, ""]
    for t in topics:
        part = sorted((r for r in rows if r["topic"] == t["key"]), key=lambda r: (list(PRIO).index(r["priority"]), key(r).split("/")[-1].lower()))
        if part:
            body = [[link(r), PRIO[r["priority"]], r["summary"]] + ([r["use"]] if full else []) + [r[f] for f, _ in extra] for r in part]
            out += [f"## {t['title']}", "", t["covers"], "", table(["Name", "Importance", "What it is"] + (["Use for Junkyard"] if full else []) + [h for _, h in extra], body), ""]
    return "\n".join(out + ["[Back to the index](README.md)", ""])


def reading_page(entry, by_key):
    out = [f"# {entry['title']}", "", entry["intro"], ""]
    for title, take, items in entry["stages"]:
        out += [f"## {title}", "", take, ""] + [f"- {link(by_key[i])}: {by_key[i]['summary']}" for i in items] + [""]
    return "\n".join(out + ["[Back to the index](../README.md)", ""])


def bibtex(papers):
    out = []
    for p in papers:
        fields = {"title": "{" + p["title"] + "}", "author": re.sub(r" et al\.$", " and others", p["authors"]), "year": p["year"], "howpublished": p["venue"], "url": p["url"]}
        out.append("@misc{" + p["id"] + ",\n" + "".join(f"  {k} = {{{v}}},\n" for k, v in fields.items()).replace("&", "\\&") + "}\n")
    return "\n".join(out)


def readme(data, meta, full):
    papers = data["papers"]
    count = collections.Counter(p["topic"] for p in papers)
    core = collections.Counter(p["topic"] for p in papers if p["priority"] == "core")
    read = collections.Counter(p["read"] for p in papers)
    by_key = {key(r): r for k in KINDS for r in data[k]}
    rows = [[f"[{t['title']}](papers/{slug(t)}.md)", t["covers"], count[t["key"]], core[t["key"]]] for t in meta["topics"]["papers"]]
    out = ["# Junkyard literature study", "",
           f"{len(papers)} papers, {len(data['repos'])} repositories and {len(data['resources'])} other sources on designing robots and their mechanics with AI agents. Each has a short description. Last checked on {meta['checked']}.", ""]
    if full:
        out += ["**Internal copy. Do not publish.** It adds the private entries and the “Use for Junkyard” notes. The internal notes are in INTERNAL.md of the overlay folder.", ""]
    out += ["## Contents", ""]
    if not full:
        out += ["- [Literature study](STUDY.md): what the papers say together, and what is missing"]
    out += ["- [Repositories](repos.md), with licence and last commit", "- [Other sources](resources.md): datasets, parts databases, standards and tools"]
    out += [f"- [{l['title']}](reading-lists/{l['slug']}.md): a reading list by step" for l in meta["reading_lists"]]
    out += ["", table(["Papers by topic", "Covers", "Papers", "Core"], rows), "",
            "## Read these first", "", table(["Paper", "Why"], [[link(by_key[i]), why] for i, why in meta["first"]]), "",
            "## How it is sorted", "", "By topic, then by importance. Papers are then sorted newest first, and repositories by name.", "",
            "- **Core:** most important for open robot mechanics.", "- **Useful:** a method, dataset or tool to reach for.", "- **Context:** background.", "",
            "## How far each paper was read", "",
            f"- **In full:** {read['full']} papers.", f"- **Abstract:** {read['abstract']}. The description comes from the abstract.",
            f"- **Notes:** {read['notes']}. Title, authors and link were checked. The description comes from earlier notes, a page about the paper or general knowledge.", "",
            "Read a paper in full before a decision depends on it.", "",
            "## Known limits", ""] + [f"- {x}" for x in meta["open"]]
    out += ["", "## For AI agents", "", "Read [literature.json](literature.json) for every entry in one file. [references.bib](references.bib) has the papers for a reference manager; check author lists before citing, because long ones are shortened.", "",
            "## Add an entry", "", "1. Run `pip install pyyaml`, then `python scripts/add.py <arXiv, DOI or GitHub link> --topic 03`. It fills in title, authors, year and venue (or licence and last commit), and refuses a source that is already listed. For anything else, add the entry to `data/resources.yaml` by hand.",
            "2. Write the description in your own words in the new entry. It is left empty, and `python scripts/build.py --check` fails until you do.",
            "3. Run `python scripts/build.py`, then commit the data and the rebuilt files together.", "",
            "## Licence", "", "Code is Apache-2.0 and the list is CC BY 4.0. The works listed keep their own licences.", ""]
    return "\n".join(out)


def render(data, meta, full):
    by_key = {key(r): r for k in KINDS for r in data[k]}
    files = {f"papers/{slug(t)}.md": paper_page(t, [p for p in data["papers"] if p["topic"] == t["key"]], full) for t in meta["topics"]["papers"]}
    files["repos.md"] = list_page("Repositories", "Sorted by what they do, then by importance, then by name. Licences and last commits were read from each repository.", meta["topics"]["repos"], data["repos"], full, [("licence", "Licence"), ("last_commit", "Last commit")])
    files["resources.md"] = list_page("Other sources", "Sources that are neither papers nor GitHub repositories.", meta["topics"]["resources"], data["resources"], full, [])
    for entry in meta["reading_lists"]:
        files[f"reading-lists/{entry['slug']}.md"] = reading_page(entry, by_key)
    files["README.md"] = readme(data, meta, full)
    files["references.bib"] = bibtex(data["papers"])
    names = {k: {t["key"]: t["title"] for t in meta["topics"][k]} for k in KINDS}
    files["literature.json"] = json.dumps({"checked": meta["checked"], **{k: [{**r, "topic": names[k][r["topic"]]} for r in data[k]] for k in KINDS}}, ensure_ascii=False, indent=1) + "\n"
    return files


def generated_on_disk():
    return {p.relative_to(ROOT).as_posix() for d in ("papers", "reading-lists") for p in (ROOT / d).glob("*.md")}


def leaks(overlay):
    secrets = {}
    for k in ("repos", "resources"):
        for r in read_yaml(overlay / f"{k}.yaml"):
            for value in (r.get("url"), key(r)):
                if value:
                    secrets[re.sub(r"^https?://(www\.)?", "", value).rstrip("/").lower()] = key(r)
    secrets.update({v["use"].lower(): f"use note of {k}" for k, v in read_yaml(overlay / "uses.yaml").items() if len(v["use"]) > 25})
    found = []
    for p in ROOT.rglob("*"):
        if p.is_file() and ".git" not in p.relative_to(ROOT).parts and p.suffix in {".md", ".yaml", ".yml", ".json", ".bib", ".py", ".txt", ".html"}:
            text = " ".join(p.read_text(encoding="utf-8").lower().split())
            found += [f"{p.relative_to(ROOT)}: {why}" for s, why in secrets.items() if re.search(r"(?<!\w)" + re.escape(s) + r"(?!\w)", text)]
    return found


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--overlay", type=pathlib.Path)
    ap.add_argument("--out", type=pathlib.Path)
    ap.add_argument("--leaks", type=pathlib.Path)
    args = ap.parse_args()
    if args.leaks:
        found = leaks(args.leaks)
        sys.exit("\n".join(found)) if found else print("No leaks")
        return
    if args.overlay and (not args.out or args.out.resolve() == ROOT or (ROOT in args.out.resolve().parents and args.out.resolve() != ROOT / "internal")):
        sys.exit("--overlay needs --out, outside this repository or in its ignored internal/ folder")
    files = render(*load(args.overlay), full=bool(args.overlay))
    if args.check:
        stale = [n for n, t in files.items() if not (ROOT / n).exists() or (ROOT / n).read_text(encoding="utf-8") != t] + sorted(generated_on_disk() - set(files))
        sys.exit("Out of date, run scripts/build.py: " + ", ".join(stale)) if stale else print("OK")
        return
    out = args.out or ROOT
    if out == ROOT:
        for name in generated_on_disk() - set(files):
            (ROOT / name).unlink()
    for name, text in files.items():
        (out / name).parent.mkdir(parents=True, exist_ok=True)
        (out / name).write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
