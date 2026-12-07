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


class Heatmap(unittest.TestCase):
    """AUDIT.md 16.42: the heatmap's cells are the per_look.csv means; every look is a row; a missing or unknown cell raises."""
    def rows(self):
        return [{"look": l, "command": c, "distance_m": "2", "person_mean": "0.5", "hand_linked_mean": "" if c == "NONE" else "0.25"}
                for l in LOOKS for c in ("POINT", "WAIT", "STOP", "PROCEED", "NONE")]

    def test_rows_columns_and_values(self):
        self.assertEqual(sorted(l for block in mf.HEATMAP_BLOCKS for l in block), sorted(LOOKS))
        v = mf.heatmap_values(self.rows(), 2)
        self.assertEqual(len(v), 15 * 5 + 15 * 4)
        self.assertEqual((v[("person", "mixamo_worker", "NONE")], v[("hand_linked", "anime_f_01", "STOP")]), (0.5, 0.25))
        self.assertNotIn(("hand_linked", "anime_f_01", "NONE"), v)

    def test_a_missing_or_unknown_cell_raises(self):
        with self.assertRaises(ValueError):
            mf.heatmap_values(self.rows()[1:], 2)
        with self.assertRaises(ValueError):
            mf.heatmap_values(self.rows() + [{"look": "new_look", "command": "POINT", "distance_m": "2"}], 2)


if __name__ == "__main__":
    unittest.main()
