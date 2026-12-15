import importlib.util
import pathlib
import sys
import unittest


def _load_module(module_name: str, path: pathlib.Path):
    spec = importlib.util.spec_from_file_location(module_name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


class SelectPapersIdentityTest(unittest.TestCase):
    """论文身份归一（版本号剥离）回归：bioRxiv v1/v2 不得再同时入选或绕过 seen。"""

    @classmethod
    def setUpClass(cls):
        root = pathlib.Path(__file__).resolve().parents[1]
        src_dir = root / "src"
        if str(src_dir) not in sys.path:
            sys.path.insert(0, str(src_dir))
        cls.mod = _load_module("select_identity_mod", src_dir / "5.select_papers.py")

    def test_canonical_unifies_biorxiv_versions(self):
        v1 = "biorxiv-10-64898-2026-12-09-772087-v1"
        v2 = "biorxiv-10-64898-2026-12-09-772087-v2"
        self.assertEqual(self.mod.canonical_paper_id(v1), self.mod.canonical_paper_id(v2))
        self.assertEqual(self.mod.canonical_paper_id(v2), "biorxiv-10-64898-2026-12-09-772087")

    def test_canonical_unifies_medrxiv_versions(self):
        self.assertEqual(
            self.mod.canonical_paper_id("medrxiv-10-1101-2026.01.01-123-v3"),
            self.mod.canonical_paper_id("medrxiv-10-1101-2026.01.01-123"),
        )

    def test_canonical_keeps_arxiv_behavior(self):
        self.assertEqual(self.mod.canonical_paper_id("2611.20575v1"), "2611.20575")
        self.assertEqual(self.mod.canonical_paper_id("2611.20575"), "2611.20575")
        self.assertEqual(self.mod.canonical_paper_id("arxiv:2401.12345v2"), "2401.12345")
        self.assertEqual(self.mod.canonical_paper_id("https://arxiv.org/pdf/2611.20575v1"), "2611.20575")
        self.assertEqual(self.mod.canonical_paper_id("physics/0501001v2"), "physics/0501001")

    def test_canonical_leaves_unknown_ids_untouched(self):
        self.assertEqual(self.mod.canonical_paper_id("weird-id"), "weird-id")
        self.assertEqual(self.mod.canonical_paper_id(""), "")

    def test_version_number_prefers_newer_preprint_version(self):
        self.assertEqual(self.mod.arxiv_version_number("biorxiv-10-64898-2026-12-09-772087-v2"), 2)
        self.assertEqual(self.mod.arxiv_version_number("biorxiv-10-64898-2026-12-09-772087-v1"), 1)
        self.assertEqual(self.mod.arxiv_version_number("2611.20575v3"), 3)
        self.assertEqual(self.mod.arxiv_version_number("2611.20575"), 0)

    def test_build_candidates_merges_biorxiv_version_twins(self):
        scored = [
            {"id": "biorxiv-10-64898-2026-12-09-772087-v1", "title": "same paper", "llm_score": 9.0},
            {"id": "biorxiv-10-64898-2026-12-09-772087-v2", "title": "same paper", "llm_score": 9.0},
        ]
        out = self.mod.build_candidates(scored, [], set())
        self.assertEqual(len(out), 1)
        # 同分时偏好更高版本号（论文当前版本）
        self.assertEqual(out[0]["id"], "biorxiv-10-64898-2026-12-09-772087-v2")

    def test_build_candidates_seen_blocks_version_twins_across_days(self):
        # 跨天场景：v1 已在之前的日报里推荐过（seen 记 v1），v2 发布后召回，
        # 必须被 seen 过滤掉，而不是再次推荐同一篇论文。
        scored = [{"id": "biorxiv-10-64898-2026-12-09-772087-v2", "title": "same paper", "llm_score": 9.5}]
        seen = {"biorxiv-10-64898-2026-12-09-772087-v1"}
        out = self.mod.build_candidates(scored, [], seen)
        self.assertEqual(out, [])

    def test_build_candidates_keeps_higher_scored_version(self):
        scored = [
            {"id": "biorxiv-10-64898-2026-12-04-771423-v1", "title": "same paper", "llm_score": 7.0},
            {"id": "biorxiv-10-64898-2026-12-04-771423-v2", "title": "same paper", "llm_score": 6.0},
        ]
        out = self.mod.build_candidates(scored, [], set())
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0]["id"], "biorxiv-10-64898-2026-12-04-771423-v1")


if __name__ == "__main__":
    unittest.main()
