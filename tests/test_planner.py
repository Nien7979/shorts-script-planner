import unittest
from src.planner import count_words, estimate_seconds, score_hook, make_srt, qc_score, plan_script

class TestPlanner(unittest.TestCase):
    def test_words_and_time(self):
        self.assertEqual(count_words("một hai  ba"), 3)
        self.assertAlmostEqual(estimate_seconds(" ".join(["từ"] * 26)), 10.0, delta=0.1)
    def test_hook(self):
        self.assertGreaterEqual(score_hook("Con muốn trả lại quà!")["diem"], 8)
        self.assertEqual(score_hook("")["diem"], 0)
        self.assertLess(score_hook(" ".join(["dài"] * 20))["diem"], 5)
    def test_srt(self):
        srt = make_srt(["Xin chào", "Cảm ơn bạn"])
        self.assertIn("00:00:00,000 -->", srt); self.assertIn("Xin chào", srt)
        with self.assertRaises(ValueError): make_srt([])
    def test_qc(self):
        ok = qc_score(duration_s=22, hook_score=10, has_music=True, subtitles_synced=True)
        self.assertTrue(ok["duoc_dang"])
        bad = qc_score(duration_s=22, hook_score=10, has_music=True,
                       subtitles_synced=True, copyright_clean=False)
        self.assertFalse(bad["duoc_dang"]); self.assertTrue(bad["loi_phu_quyet"])
    def test_plan(self):
        p = plan_script("Con muốn trả lại quà!", ["Ba ơi con không cần quà nữa đâu ạ"])
        self.assertIn("srt", p); self.assertGreater(p["tong_so_tu"], 5)

if __name__ == "__main__": unittest.main()
