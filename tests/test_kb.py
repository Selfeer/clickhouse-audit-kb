import contextlib, copy, io, json, os, shutil, sys, tempfile, unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(HERE)
sys.path.insert(0, REPO_ROOT)
import kb  # noqa: E402

URL = "https://github.com/Altinity/ClickHouse/pull"


def entry(**kw):
    e = {"pr": 100, "pr_title": "Some PR", "base": "antalya-26.8", "title": "Probe budget does not cover listing",
         "verdict": "expected", "finding": "The probe budget does not include ListObjects time for globs.",
         "dev_reasoning": "Listing is needed with or without the feature.", "dev_quote": "It must not be there.",
         "guidance": "Do not flag ListObjects time against the probe budget.",
         "finding_url": f"{URL}/100#issuecomment-1", "response_url": f"{URL}/100#issuecomment-2",
         "components": ["s3"], "paths": ["src/Storages/StorageObjectStorageCluster.cpp"],
         "settings": ["object_storage_cluster_local_read_probe_ms"], "keywords": ["probe", "ListObjects"]}
    e.update(kw)
    return e


def quiet(fn, *a, **kw):
    with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()) as out:
        fn(*a, **kw)
    return out.getvalue()


class TempKB(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.root, "entries"))
        os.makedirs(os.path.join(self.root, "site"))
        shutil.copy(os.path.join(REPO_ROOT, "site", "template.html"), os.path.join(self.root, "site"))
        self.old_root = kb.ROOT
        kb.set_root(self.root)

    def tearDown(self):
        kb.set_root(self.old_root)
        shutil.rmtree(self.root)

    def write_json(self, name, data):
        path = os.path.join(self.root, name)
        with open(path, "w") as f:
            json.dump(data, f)
        return path

    def import_(self, entries, **kw):
        return quiet(kb.import_entries, [self.write_json("new.json", entries)], **kw)


class Storage(TempKB):
    def test_round_trip(self):
        e = kb.normalize(entry(id="x", decided_at="2026-12-01", followup=f"{URL}/101", agreed=False,
                               dev_quote="line one\n> quoted line"))
        kb.write_entry(copy.deepcopy(e))
        got = kb.read_entry(os.path.join(self.root, "entries", "x.md"))
        for k in kb.FIELDS + [b for b, _ in kb.BODY]:
            self.assertEqual(got.get(k), e.get(k), k)

    def test_null_fields_are_normalized(self):
        e = {"id": "y", "pr": 1, "title": "t", "verdict": "expected", "components": None, "paths": None}
        kb.write_entry(e)
        got = kb.read_entry(os.path.join(self.root, "entries", "y.md"))
        self.assertEqual(got["paths"], [])
        self.assertEqual(got["settings"], [])
        self.assertEqual(got["pr_title"], "")
        self.assertEqual(got["status"], "active")


class Import(TempKB):
    def test_entry_without_optional_fields_works_everywhere(self):
        e = entry()
        for k in ("paths", "settings", "pr_title", "keywords", "base"):
            e.pop(k)
        self.import_([e])
        with mock.patch.object(kb, "gh_json", return_value={}):
            quiet(kb.enrich)
        self.assertEqual(kb.search(kb.load(), [], path="foo"), [])
        self.assertEqual(kb.search(kb.load(), [], setting="foo"), [])
        self.assertEqual(len(kb.search(kb.load(), ["probe"])), 1)

    def test_invalid_entry_is_rejected(self):
        with self.assertRaises(SystemExit):
            self.import_([entry(verdict="nope")])
        with self.assertRaises(SystemExit):
            self.import_([entry(paths="src/a.cpp")])

    def test_existing_entry_needs_update_and_keeps_metadata(self):
        self.import_([entry()])
        eid = kb.load()[0]["id"]
        quiet(kb.set_fields, eid, ["decided_at=2026-01-02", "followup=https://x/1"])
        added = kb.load()[0]["added"]
        self.import_([entry(guidance="Changed guidance.")])
        self.assertEqual(kb.load()[0]["guidance"], "Do not flag ListObjects time against the probe budget.")
        self.import_([entry(guidance="Changed guidance.", decided_at=None)], update=True)
        e = kb.load()[0]
        self.assertEqual(e["guidance"], "Changed guidance.")
        self.assertEqual(e["decided_at"], "2026-01-02")
        self.assertEqual(e["followup"], "https://x/1")
        self.assertEqual(e["added"], added)

    def test_duplicate_is_skipped_unless_forced(self):
        self.import_([entry()])
        dup = entry(title="Probe budget excludes object listing", finding_url=f"{URL}/100#issuecomment-9")
        self.import_([dup])
        self.assertEqual(len(kb.load()), 1)
        self.import_([dup], force=True)
        self.assertEqual(len(kb.load()), 2)

    def test_different_decision_on_same_pr_is_kept(self):
        self.import_([entry()])
        other = entry(title="Keeper session lost on restart", finding="Export manifests lose their Keeper lock.",
                      guidance="Do not flag Keeper lock loss on restart.", dev_reasoning="Locks are ephemeral.",
                      keywords=["keeper", "lock"], settings=[], paths=[], finding_url=f"{URL}/100#issuecomment-5")
        self.import_([other])
        self.assertEqual(len(kb.load()), 2)

    def test_set_validates(self):
        self.import_([entry()])
        eid = kb.load()[0]["id"]
        quiet(kb.set_fields, eid, ["status=resolved", "resolved_by=https://x/2", "last_verified_at=today"])
        e = kb.load()[0]
        self.assertEqual(e["status"], "resolved")
        with self.assertRaises(SystemExit):
            quiet(kb.set_fields, eid, ["status=gone"])
        self.assertEqual(kb.search(kb.load(), ["probe"]), [])
        self.assertEqual(len(kb.search(kb.load(), ["probe"], include_resolved=True)), 1)


class SplitFindings(unittest.TestCase):
    def test_numbered_findings_under_structural_heading(self):
        text = "## Findings\n\n1. **Data lost during database restart**\n2. **Missing records during table replication**\n"
        chunks = kb.split_findings(text)
        self.assertEqual(len(chunks), 2)
        self.assertIn("Data lost", chunks[0])
        self.assertIn("Missing records", chunks[1])

    def test_headings_and_severity_lines(self):
        text = ("# PR 1 audit\n\nConfirmed defects:\n\n    High: Crash on empty table\n        Impact: server dies\n\n"
                "    Medium: Wrong count after merge\n        Impact: wrong answer\n\nCoverage summary:\n\n"
                "## 3. Lock order inversion in reload\nDeadlock between A and B.\n")
        chunks = kb.split_findings(text)
        self.assertEqual([c.split()[0:2] for c in chunks],
                         [["High:", "Crash"], ["Medium:", "Wrong"], ["##", "3."]])

    def test_plain_numbered_repro_steps_are_not_findings(self):
        text = ("## 1. Local read skips files\nSteps:\n1. Write a non-empty object to the bucket\n"
                "2. Run a select over it with the setting\n3. The result is empty\n")
        self.assertEqual(len(kb.split_findings(text)), 1)


def gql_pr(number, comments_pages=1, thread_pages=1, base="antalya-26.8", body="desc"):
    """A pull request as returned by the first batch query, with more pages left when *_pages > 1."""
    page = lambda more, cur: {"hasNextPage": more, "endCursor": cur}
    c = lambda i: {"author": {"login": "dev" if i % 2 else "Selfeer"}, "body": f"comment {i} audit finding " + "x" * 300,
                   "createdAt": "2026-12-20T00:00:00Z", "url": f"{URL}/{number}#issuecomment-{i}"}
    return {
        "id": f"PR{number}", "number": number, "title": "t", "url": f"{URL}/{number}", "state": "OPEN",
        "baseRefName": base, "createdAt": "2026-12-20T00:00:00Z", "author": {"login": "dev"}, "body": body,
        "commits": {"totalCount": 0, "pageInfo": page(False, None), "nodes": []},
        "comments": {"pageInfo": page(comments_pages > 1, "c1"), "nodes": [c(0), c(1)]},
        "reviews": {"pageInfo": page(False, None), "nodes": []},
        "reviewThreads": {"pageInfo": page(False, None), "nodes": [{
            "id": f"T{number}", "isResolved": False, "path": "src/a.cpp",
            "comments": {"pageInfo": page(thread_pages > 1, "t1"), "nodes": [
                {"author": {"login": "chatgpt-codex-connector"}, "body": "finding", "createdAt": "2026-12-20T00:00:00Z",
                 "url": f"{URL}/{number}#discussion_r1"}]}}]},
    }


class FakeGitHub:
    def __init__(self, prs, list_bases=None, fail=()):
        self.prs = {p["number"]: p for p in prs}
        self.list_bases = list_bases or {n: p["baseRefName"] for n, p in self.prs.items()}
        self.fail = set(fail)
        self.calls = []

    def gh(self, *args):
        self.calls.append(args)
        if args[:2] == ("pr", "list"):
            return json.dumps([{"number": n, "baseRefName": b} for n, b in self.list_bases.items()])
        raise AssertionError(args)

    def graphql(self, q):
        if "node(id:" in q:
            if "PullRequestReviewThread" in q:
                return {"node": {"comments": {"pageInfo": {"hasNextPage": False, "endCursor": None}, "nodes": [
                    {"author": {"login": "dev"}, "body": "this is expected by design", "createdAt": "2026-12-21T00:00:00Z",
                     "url": f"{URL}/1#discussion_r2"}]}}}
            return {"node": {"comments": {"pageInfo": {"hasNextPage": False, "endCursor": None}, "nodes": [
                {"author": {"login": "dev"}, "body": "late reply on page two", "createdAt": "2026-12-21T00:00:00Z",
                 "url": f"{URL}/1#issuecomment-200"}]}}}
        nums = [int(x) for x in __import__("re").findall(r"pullRequest\(number:(\d+)\)", q)]
        if self.fail & set(nums):
            raise RuntimeError("HTTP 502")
        return {"repository": {f"p{n}": copy.deepcopy(self.prs[n]) for n in nums}}


class Harvest(TempKB):
    def run_harvest(self, fake, **kw):
        out = os.path.join(self.root, "c.json")
        with mock.patch.object(kb, "gh", fake.gh), mock.patch.object(kb, "graphql", fake.graphql):
            args = dict(since=None, prs=None, out=out, bases=None, full=False)
            args.update(kw)
            quiet(kb.harvest, **args)
        return out, json.loads(kb.read(out))

    def state(self):
        return kb.read_state()

    def set_state(self, **st):
        os.makedirs(os.path.dirname(kb.STATE), exist_ok=True)
        with open(kb.STATE, "w") as f:
            json.dump(st, f)

    def test_pagination_reaches_every_page(self):
        fake = FakeGitHub([gql_pr(1, comments_pages=2, thread_pages=2)])
        _, data = self.run_harvest(fake, prs=[1])
        urls = [m["url"] for t in data["candidates"] if "messages" in t for m in t["messages"]]
        self.assertIn(f"{URL}/1#issuecomment-200", urls)
        self.assertIn(f"{URL}/1#discussion_r2", urls)
        self.assertTrue(data["complete"])

    def test_filtered_harvest_does_not_move_global_checkpoint(self):
        self.set_state(last_harvest="2026-12-01")
        fake = FakeGitHub([gql_pr(1, base="antalya-26.8"), gql_pr(2, base="stable-26.3")])
        out, data = self.run_harvest(fake, bases=r"antalya-26\.8")
        self.assertEqual(data["prs_scanned"], 1)
        quiet(kb.mark_seen, out)
        self.assertEqual(self.state()["last_harvest"], "2026-12-01")
        self.assertEqual(self.state()["scoped"][r"antalya-26\.8"], data["harvested_at"])
        self.assertEqual(kb.scope_since(self.state(), None), "2026-11-28")

    def test_explicit_prs_do_not_move_checkpoints(self):
        self.set_state(last_harvest="2026-12-01")
        out, _ = self.run_harvest(FakeGitHub([gql_pr(1)]), prs=[1])
        quiet(kb.mark_seen, out)
        self.assertEqual(self.state(), {"last_harvest": "2026-12-01"})

    def test_incomplete_harvest_does_not_move_checkpoint(self):
        self.set_state(last_harvest="2026-12-01")
        out, data = self.run_harvest(FakeGitHub([gql_pr(1)], fail={1}))
        self.assertFalse(data["complete"])
        quiet(kb.mark_seen, out)
        self.assertEqual(self.state()["last_harvest"], "2026-12-01")

    def test_unrestricted_harvest_moves_global_checkpoint_and_ledger_filters(self):
        fake = FakeGitHub([gql_pr(1)])
        out, data = self.run_harvest(fake)
        self.assertTrue(data["candidates"])
        quiet(kb.mark_seen, out)
        self.assertEqual(self.state()["last_harvest"], data["harvested_at"])
        _, again = self.run_harvest(fake, full=True)
        self.assertEqual(again["candidates"], [])

    def test_edited_comment_comes_back(self):
        pr = gql_pr(1)
        out, _ = self.run_harvest(FakeGitHub([pr]), prs=[1])
        quiet(kb.mark_seen, out)
        pr["comments"]["nodes"][1]["body"] = "edited: you are right, this is a bug " + "x" * 300
        _, data = self.run_harvest(FakeGitHub([pr]), prs=[1])
        self.assertEqual([t["kind"] for t in data["candidates"]], ["top_level"])


class Generated(unittest.TestCase):
    def test_committed_files_match_a_fresh_build(self):
        tmp = tempfile.mkdtemp()
        try:
            shutil.copytree(os.path.join(REPO_ROOT, "entries"), os.path.join(tmp, "entries"))
            os.makedirs(os.path.join(tmp, "site"))
            shutil.copy(os.path.join(REPO_ROOT, "site", "template.html"), os.path.join(tmp, "site"))
            old = kb.ROOT
            kb.set_root(tmp)
            try:
                quiet(kb.build)
            finally:
                kb.set_root(old)
            for name in ("index.json", "INDEX.md", "llms.txt", os.path.join("site", "index.html")):
                with open(os.path.join(tmp, name)) as a, open(os.path.join(REPO_ROOT, name)) as b:
                    self.assertTrue(a.read() == b.read(), f"{name} is stale; run `python3 kb.py build`")
        finally:
            shutil.rmtree(tmp)


if __name__ == "__main__":
    unittest.main()
