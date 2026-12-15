"""scripts/add.py with saved responses. Any network call fails the test."""
import importlib.util, pathlib, re, socket, urllib.parse

import pytest
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIX = pathlib.Path(__file__).resolve().parent / "fixtures"
spec = importlib.util.spec_from_file_location("add", ROOT / "scripts" / "add.py")
add = importlib.util.module_from_spec(spec)
spec.loader.exec_module(add)

RESPONSES = {
    "https://export.arxiv.org/api/query?id_list=2102.02202": "arxiv_2102.02202.xml",
    "https://export.arxiv.org/api/query?id_list=9999.99999": "arxiv_9999.99999.xml",
    "https://export.arxiv.org/api/query?search_query=" + urllib.parse.quote('doi:"10.1038/s41467-021-25874-z"') + "&max_results=3": "arxiv_search_doi_s41467-021-25874-z.xml",
    "https://export.arxiv.org/api/query?search_query=" + urllib.parse.quote('doi:"10.1000/none-existing"') + "&max_results=3": "arxiv_search_doi_none-existing.xml",
    "https://api.crossref.org/works/" + urllib.parse.quote("10.1038/s41467-021-25874-z"): "crossref_s41467-021-25874-z.json",
    "https://api.crossref.org/works/" + urllib.parse.quote("10.1000/none-existing"): None,
    "https://api.github.com/repos/allanzhao/RoboGrammar/commits?per_page=1": "github_RoboGrammar_commits.json",
    "https://api.github.com/repos/allanzhao/RoboGrammar/license": "github_RoboGrammar_license.json",
    "https://api.github.com/repos/nobody/missing/commits?per_page=1": None,
}


def fake_fetch(url):
    if url not in RESPONSES:
        raise AssertionError(f"unexpected request: {url}")
    if RESPONSES[url] is None:
        raise LookupError(url)
    return (FIX / RESPONSES[url]).read_text(encoding="utf-8")


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    def refuse(*a, **k):
        raise AssertionError("network call")
    monkeypatch.setattr(socket.socket, "connect", refuse)


def data_dir(tmp_path, papers=(), repos=()):
    for name, rows in (("papers", papers), ("repos", repos), ("resources", [])):
        (tmp_path / f"{name}.yaml").write_text(yaml.safe_dump(list(rows)) if rows else "", encoding="utf-8")
    return tmp_path


def run(tmp_path, link, **kw):
    return add.add(link, data_dir=tmp_path, fetch=fake_fetch, **kw)


def rows(tmp_path, name):
    return yaml.safe_load((tmp_path / f"{name}.yaml").read_text(encoding="utf-8")) or []


ARXIV_PAPER = {"id": "x", "short": "X", "title": "X", "url": "https://arxiv.org/abs/2102.02202"}
DOI_PAPER = {"id": "y", "short": "Y", "title": "Y", "url": "https://doi.org/10.1038/s41467-021-25874-z"}


@pytest.mark.parametrize("link", ["https://arxiv.org/abs/2102.02202v3", "https://arxiv.org/pdf/2102.02202.pdf", "arXiv:2102.02202"])
def test_arxiv_link_adds_entry_with_empty_summary(tmp_path, link):
    data_dir(tmp_path)
    message, code = run(tmp_path, link, topic="01")
    assert code == 0
    [entry] = rows(tmp_path, "papers")
    assert entry["title"] == "Embodied Intelligence via Learning and Evolution"
    assert entry["authors"] == "Gupta et al." and entry["year"] == 2021 and entry["venue"] == "arXiv"
    assert entry["url"] == "https://arxiv.org/abs/2102.02202"
    assert entry["summary"] == "" and entry["topic"] == "01"


def test_doi_link_adds_entry(tmp_path):
    data_dir(tmp_path)
    message, code = run(tmp_path, "https://doi.org/10.1038/s41467-021-25874-z")
    assert code == 0
    [entry] = rows(tmp_path, "papers")
    assert entry["venue"] == "Nature Communications" and entry["year"] == 2021
    assert entry["url"].lower() == "https://doi.org/10.1038/s41467-021-25874-z" and entry["summary"] == ""


def test_github_link_reads_licence_and_last_commit(tmp_path):
    data_dir(tmp_path)
    message, code = run(tmp_path, "https://github.com/allanzhao/RoboGrammar")
    assert code == 0
    [entry] = rows(tmp_path, "repos")
    assert entry["repo"] == "allanzhao/RoboGrammar" and entry["licence"] == "MIT"
    assert entry["last_commit"] == "2022-09-18" and entry["summary"] == ""


def test_same_arxiv_link_is_refused_and_entry_printed(tmp_path):
    data_dir(tmp_path, papers=[ARXIV_PAPER])
    message, code = run(tmp_path, "https://arxiv.org/abs/2102.02202v2")
    assert code == 1 and "Already listed" in message and "id: x" in message
    assert len(rows(tmp_path, "papers")) == 1


def test_same_repo_is_refused(tmp_path):
    data_dir(tmp_path, repos=[{"repo": "allanzhao/robogrammar", "url": "https://github.com/allanzhao/RoboGrammar"}])
    message, code = run(tmp_path, "https://github.com/allanzhao/RoboGrammar.git")
    assert code == 1 and len(rows(tmp_path, "repos")) == 1


def test_arxiv_link_matches_listed_doi_when_the_record_links_them(tmp_path):
    data_dir(tmp_path, papers=[DOI_PAPER])
    message, code = run(tmp_path, "https://arxiv.org/abs/2102.02202")
    assert code == 1 and "id: y" in message


def test_doi_link_matches_listed_arxiv_when_the_record_links_them(tmp_path):
    data_dir(tmp_path, papers=[ARXIV_PAPER])
    message, code = run(tmp_path, "https://doi.org/10.1038/s41467-021-25874-z")
    assert code == 1 and "id: x" in message


@pytest.mark.parametrize("link", ["arXiv:9999.99999", "https://doi.org/10.1000/none-existing", "https://github.com/nobody/missing"])
def test_missing_record_writes_nothing(tmp_path, link):
    data_dir(tmp_path)
    message, code = run(tmp_path, link)
    assert code == 2 and "No such record" in message
    assert rows(tmp_path, "papers") == [] and rows(tmp_path, "repos") == []


def test_unsupported_link_is_an_error(tmp_path):
    data_dir(tmp_path)
    with pytest.raises(ValueError):
        run(tmp_path, "https://example.org/paper")


def test_appended_entry_fails_check_until_summary_is_written(tmp_path):
    """The entry must trip build.py --check, so nobody forgets the description."""
    spec = importlib.util.spec_from_file_location("build", ROOT / "scripts" / "build.py")
    build = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(build)
    data_dir(tmp_path)
    run(tmp_path, "arXiv:2102.02202", topic="01", priority="core")
    meta = {"topics": {k: [{"key": "01", "title": "T", "covers": "c"}] for k in build.KINDS}, "first": [], "reading_lists": []}
    errors = build.check({"papers": rows(tmp_path, "papers"), "repos": [], "resources": []}, meta, False)
    assert errors == [errors[0]] and "missing summary" in errors[0]
