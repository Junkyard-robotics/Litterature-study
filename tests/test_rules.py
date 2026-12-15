"""One passing and one failing example for each rule. No network."""
import copy, importlib.util, pathlib, re, shutil, subprocess, sys

import pytest
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build", ROOT / "scripts" / "build.py")
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)


def paper(**kw):
    row = dict(id="a", short="A", title="A paper", authors="Doe", year=2026, venue="arXiv",
               url="https://arxiv.org/abs/1", topic="01", priority="core", read="full", summary="Text.",
               result="r", limits="l", read_on="2026-12-15", version="arXiv v1")
    return {**row, **kw}


def repo(**kw):
    row = dict(repo="o/r", url="https://github.com/o/r", topic="01", priority="core",
               licence="MIT", last_commit="2026-01-01", summary="Text.")
    return {**row, **kw}


def resource(**kw):
    return {**dict(name="Thing", topic="01", priority="core", summary="Text."), **kw}


def topics():
    return {k: [{"key": "01", "title": "T", "covers": "c"}] for k in build.KINDS}


def run_check(papers=(), repos=(), resources=()):
    data = {"papers": list(papers), "repos": list(repos), "resources": list(resources)}
    meta = {"topics": topics(), "first": [], "reading_lists": []}
    return build.check(data, meta, False)


# I2: every entry has a link or, for a resource, a name
def test_i2_pass():
    assert run_check([paper()], [repo()], [resource()]) == []


def test_i2_resource_without_link_needs_name():
    assert run_check(resources=[resource()]) == []
    assert any("missing name" in e for e in run_check(resources=[resource(name="")]))


def test_i2_paper_without_link_fails():
    assert any("missing url" in e for e in run_check([paper(url=None)]))


# I3: no duplicate entry
def test_i3_pass():
    assert run_check([paper(), paper(id="b", url="https://arxiv.org/abs/2")]) == []


def test_i3_same_url_fails():
    errors = run_check([paper(), paper(id="b", url="https://arxiv.org/abs/1/")])
    assert any("duplicate" in e for e in errors)


def test_i3_same_id_fails():
    errors = run_check([paper(), paper(url="https://arxiv.org/abs/2")])
    assert any("duplicate" in e for e in errors)


# Private fields belong in the overlay
def test_overlay_field_pass():
    assert not any("overlay" in e for e in run_check([paper()]))


def test_overlay_field_fails(monkeypatch):
    bad = [paper(use="private note")]
    monkeypatch.setattr(build, "read_yaml", lambda p: {"papers": bad, "repos": [], "resources": [],
                                                       "topics": topics()}[p.stem] if p.stem != "meta" else
                        {"topics": topics(), "first": [], "reading_lists": [], "open": [], "checked": "x"})
    with pytest.raises(SystemExit) as exc:
        build.load()
    assert "belongs in the overlay" in str(exc.value)


# I5: generated files match the data
def copy_repo(tmp_path):
    dst = tmp_path / "repo"
    shutil.copytree(ROOT, dst, ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache"))
    return dst


def check_in(dst):
    return subprocess.run([sys.executable, "-I", str(dst / "scripts" / "build.py"), "--check"],
                          capture_output=True, text=True)


def test_i5_pass(tmp_path):
    assert check_in(copy_repo(tmp_path)).returncode == 0


def test_i5_stale_file_fails(tmp_path):
    dst = copy_repo(tmp_path)
    (dst / "README.md").write_text("edited by hand\n", encoding="utf-8")
    result = check_in(dst)
    assert result.returncode != 0 and "README.md" in result.stderr


# I6: every link in STUDY.md is an entry in the data
def data_urls(root):
    urls = set()
    for kind in build.KINDS:
        for r in yaml.safe_load((root / "data" / f"{kind}.yaml").read_text(encoding="utf-8")):
            if r.get("url"):
                urls.add(r["url"].rstrip("/").lower())
            if r.get("code"):
                urls.add(f"https://github.com/{r['code']}".lower())
    return urls


def study_missing(text, urls):
    links = re.findall(r"\]\((https?://[^)\s]+)\)", text)
    return [l for l in links if l.rstrip("/").lower() not in urls]


def test_i6_study_links_are_in_data():
    text = (ROOT / "STUDY.md").read_text(encoding="utf-8")
    assert study_missing(text, data_urls(ROOT)) == []


def test_i6_detects_unlisted_link():
    urls = {"https://arxiv.org/abs/1"}
    assert study_missing("[a](https://arxiv.org/abs/1)", urls) == []
    assert study_missing("[b](https://example.org/x)", urls) == ["https://example.org/x"]


# A paper read in full needs result, limits, read_on and version
def test_full_read_needs_four_fields():
    assert run_check([paper()]) == []
    errors = run_check([paper(limits=None, read_on=None, version="")])
    assert sorted(e.split(" but ")[1].split()[0] for e in errors) == ["limits", "read_on", "version"]


def test_abstract_read_needs_no_extra_fields():
    assert run_check([paper(read="abstract")]) == []
