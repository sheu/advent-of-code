import unittest

from solution import parse_input, part1, part2


EXAMPLE = """\
kh-tc
qp-kh
de-cg
ka-co
yn-aq
qp-ub
cg-tb
vc-aq
tb-ka
wh-tc
yn-cg
kh-ub
ta-co
de-co
tc-td
tb-wq
wh-td
ta-ka
td-qp
aq-cg
wq-ub
ub-vc
de-ta
wq-aq
wq-vc
wh-yn
ka-de
kh-ta
co-tc
wh-qp
tb-vc
td-yn
"""


class SolutionTests(unittest.TestCase):
    def test_official_example(self):
        self.assertEqual(part1(EXAMPLE), 7)

    def test_duplicate_and_reversed_edges_do_not_duplicate_triangles(self):
        self.assertEqual(part1("ta-aa\naa-bb\nbb-ta\naa-ta\nta-aa"), 1)

    def test_triangle_without_t_does_not_count(self):
        self.assertEqual(part1("aa-bb\nbb-cc\ncc-aa"), 0)

    def test_official_maximum_clique(self):
        self.assertEqual(part2(EXAMPLE), "co,de,ka,ta")

    def test_maximum_clique_is_not_the_highest_degree_vertex(self):
        text = "ta-aa\nta-ab\nta-ac\nta-ad\nta-ae\nda-db\nda-dc\nda-dd\ndb-dc\ndb-dd\ndc-dd"
        self.assertEqual(part2(text), "da,db,dc,dd")

    def test_tied_maximum_cliques_are_deterministic(self):
        self.assertEqual(part2("cc-dd\naa-bb"), "aa,bb")

    def test_invalid_network(self):
        for text in ("", "aa-aa", "aa", "aa-bb\n\n"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_input(text)


if __name__ == "__main__":
    unittest.main()
