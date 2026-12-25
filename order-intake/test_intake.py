import unittest
from types import SimpleNamespace

from intake import read_order
from readers import claude_reader, rules_reader


def row(**changes):
    base = dict(glass="clear", thickness_mm=12, width_mm=1200, height_mm=2100, quantity=8,
                source="12 mm clear 1200 x 2100 qty 8")
    return {**base, **changes}


def reader(*rows, ref="PO-1"):
    return lambda text: {"customer_ref": ref, "lines": list(rows)}


TEXT = "PO-1\n12 mm clear 1200 x 2100 qty 8"


class RulesReader(unittest.TestCase):
    def test_clean_line_is_ready(self):
        draft = read_order("PO-77\n12 mm clear toughened 1,200 x 2,100 mm, qty 8, 20.16 sqm", rules_reader)
        self.assertTrue(draft.ready, [l.problems for l in draft.lines] + draft.problems)
        self.assertEqual(draft.customer_ref, "PO-77")
        self.assertEqual(draft.total_area_sqm, 20.16)

    def test_centimetres_and_inches_are_converted(self):
        draft = read_order("PO-1\n10 mm frosted 90 x 210 cm, qty 4\n6 mm clear 24 x 36 inch, 2 pcs", rules_reader)
        self.assertEqual([(l.width_mm, l.height_mm) for l in draft.lines], [(900, 2100), (609.6, 914.4)])
        self.assertTrue(draft.ready)

    def test_missing_quantity_stays_empty_and_hides_the_total(self):
        draft = read_order("PO-1\n8 mm grey 1500 x 1000 mm", rules_reader)
        self.assertIsNone(draft.lines[0].quantity)
        self.assertIn("The quantity could not be read.", draft.lines[0].problems)
        self.assertIsNone(draft.total_area_sqm)

    def test_nothing_readable(self):
        draft = read_order("Please call me about some glass", rules_reader)
        self.assertFalse(draft.ready)
        self.assertIn("No order lines were found.", draft.problems)


class Checks(unittest.TestCase):
    def problems(self, **changes):
        return read_order(TEXT, reader(row(**changes))).lines[0].problems

    def test_good_row_passes(self):
        self.assertEqual(self.problems(), [])

    def test_invented_row_is_caught(self):
        self.assertIn("The source text for this line is not in the document.",
                      self.problems(source="12 mm clear 1200 x 2100 qty 80"))

    def test_changed_number_is_caught(self):
        self.assertIn("The quantity 80 is not in the source text.", self.problems(quantity=80))

    def test_part_of_a_longer_number_does_not_count(self):
        self.assertIn("The width 120 is not in the source text.", self.problems(width_mm=120))

    def test_area_must_agree_with_the_sizes(self):
        text = "PO-1\n12 mm clear 900 x 2100 6 nos 13.34 sqm"
        draft = read_order(text, rules_reader)
        self.assertTrue(any("the sizes give 11.34 sqm" in p for p in draft.lines[0].problems))

    def test_odd_thickness_and_size(self):
        text = "PO-1\n7 mm clear 60 x 600 mm qty 1"
        problems = read_order(text, rules_reader).lines[0].problems
        self.assertIn("7 mm is not a standard thickness.", problems)
        self.assertTrue(any("Check the unit" in p for p in problems))

    def test_repeated_line_is_flagged(self):
        draft = read_order(TEXT, reader(row(), row()))
        self.assertTrue(draft.lines[0].ready)
        self.assertFalse(draft.lines[1].ready)

    def test_invented_reference_is_dropped(self):
        draft = read_order(TEXT, reader(row(), ref="PO-999"))
        self.assertIsNone(draft.customer_ref)
        self.assertFalse(draft.ready)


class ClaudeReader(unittest.TestCase):
    """The model is replaced by a stand-in, so these run without a key."""

    def client(self, blocks):
        self.sent = {}

        def create(**kwargs):
            self.sent = kwargs
            return SimpleNamespace(content=blocks)

        return SimpleNamespace(messages=SimpleNamespace(create=create))

    def test_model_output_goes_through_the_same_checks(self):
        wrong = {"customer_ref": "PO-1", "lines": [row(quantity=9)]}
        client = self.client([SimpleNamespace(type="tool_use", name="save_order", input=wrong)])
        draft = read_order(TEXT, claude_reader(client))
        self.assertFalse(draft.ready)
        self.assertEqual(self.sent["tool_choice"]["name"], "save_order")

    def test_no_answer_is_an_error_not_an_empty_order(self):
        with self.assertRaises(ValueError):
            read_order(TEXT, claude_reader(self.client([SimpleNamespace(type="text", text="Hi")])))


if __name__ == "__main__":
    unittest.main()
