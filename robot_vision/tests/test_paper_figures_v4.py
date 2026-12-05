"""Display labels of the paper figures (AUDIT.md 16.41 f): every known look has a label, no label is a code name, an unmapped name raises."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import make_paper_figures_v4 as mf  # noqa: E402

LOOKS = ("sunbox_f1", "sunbox_f2", "sunbox_f_dress_red", "sunbox_f_shirt_plaid", "sunbox_f_shirt_white", "sunbox_m1", "sunbox_m2", "sunbox_m_shirt_plaid",
         "sunbox_m_shirt_white", "sunbox_m_tshirt_black", "anime_f_01", "anime_f_02_outfit_short", "anime_f_03_bangs_parted", "mixamo_worker", "cartoon_boxo_01")


class DisplayLabels(unittest.TestCase):
    def test_every_look_has_a_label_and_no_label_is_a_code_name(self):
        labels = [mf.display(l) for l in LOOKS]
        self.assertEqual(len(set(labels)), 15)
        for lab in labels + [mf.kind_display(k) for k in ("stylised_human", "realistic_human", "cartoon_non_human", "anime")]:
            self.assertNotIn("_", lab)
            for code in ("sunbox", "mixamo", "boxo"):
                self.assertNotIn(code, lab.lower())

    def test_aliases(self):
        self.assertEqual(mf.display("mixamo"), "Realistic human")
        self.assertEqual(mf.display("boxo"), "Cartoon")
        self.assertEqual(mf.display("anime_01"), "Anime 1")
        self.assertEqual(mf.display("anime_02"), "Anime 2")

    def test_an_unmapped_name_raises(self):
        with self.assertRaises(ValueError):
            mf.display("sunbox_new_look")
        with self.assertRaises(ValueError):
            mf.kind_display("robot")


if __name__ == "__main__":
    unittest.main()
