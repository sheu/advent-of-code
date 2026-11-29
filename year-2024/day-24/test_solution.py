import unittest

from solution import Gate, apply_swaps, evaluate, output_value, parse_input, part1, repair_adder


SMALL_EXAMPLE = """\
x00: 1
x01: 1
x02: 1
y00: 0
y01: 1
y02: 0

x00 AND y00 -> z00
x01 XOR y01 -> z01
x02 OR y02 -> z02
"""

LARGE_EXAMPLE = """\
x00: 1
x01: 0
x02: 1
x03: 1
x04: 0
y00: 1
y01: 1
y02: 1
y03: 1
y04: 1

ntg XOR fgs -> mjb
y02 OR x01 -> tnw
kwq OR kpj -> z05
x00 OR x03 -> fst
tgd XOR rvg -> z01
vdt OR tnw -> bfw
bfw AND frj -> z10
ffh OR nrd -> bqk
y00 AND y03 -> djm
y03 OR y00 -> psh
bqk OR frj -> z08
tnw OR fst -> frj
gnj AND tgd -> z11
bfw XOR mjb -> z00
x03 OR x00 -> vdt
gnj AND wpb -> z02
x04 AND y00 -> kjc
djm OR pbm -> qhw
nrd AND vdt -> hwm
kjc AND fst -> rvg
y04 OR y02 -> fgs
y01 AND x02 -> pbm
ntg OR kjc -> kwq
psh XOR fgs -> tgd
qhw XOR tgd -> z09
pbm OR djm -> kpj
x03 XOR y03 -> ffh
x00 XOR y04 -> ntg
bfw OR bqk -> z06
nrd XOR fgs -> wpb
frj XOR qhw -> z04
bqk OR frj -> z07
y03 OR x01 -> nrd
hwm AND bqk -> z03
tgd XOR rvg -> z12
tnw OR pbm -> gnj
"""

def make_adder(width):
    initial = {f"{prefix}{bit:02}": 0 for prefix in ("x", "y") for bit in range(width)}
    gates = {
        "z00": Gate("x00", "XOR", "y00"),
        "c01": Gate("x00", "AND", "y00"),
    }
    for bit in range(1, width):
        p, g, h, carry = f"p{bit:02}", f"g{bit:02}", f"h{bit:02}", f"c{bit:02}"
        gates[p] = Gate(f"x{bit:02}", "XOR", f"y{bit:02}")
        gates[g] = Gate(f"x{bit:02}", "AND", f"y{bit:02}")
        gates[f"z{bit:02}"] = Gate(p, "XOR", carry)
        gates[h] = Gate(p, "AND", carry)
        output = f"z{width:02}" if bit == width - 1 else f"c{bit + 1:02}"
        gates[output] = Gate(g, "OR", h)
    return initial, gates


class SolutionTests(unittest.TestCase):
    def test_official_examples(self):
        self.assertEqual(part1(SMALL_EXAMPLE), 4)
        self.assertEqual(part1(LARGE_EXAMPLE), 2024)

    def test_missing_wire_and_cycle_are_explicit_errors(self):
        for text in ("a: 1\n\na XOR missing -> z00", "a: 1\n\na XOR z00 -> z00"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                part1(text)

    def test_duplicate_drivers_are_rejected(self):
        with self.assertRaises(ValueError):
            parse_input("a: 1\n\na AND a -> z00\na OR a -> z00")

    def test_repairs_internal_and_output_swaps_for_every_input(self):
        initial, original = make_adder(4)
        pairs = (("z00", "p01"), ("z02", "g02"), ("c02", "h03"), ("g01", "p03"))
        broken = apply_swaps(original, pairs)
        found = repair_adder(initial, broken)
        self.assertEqual({wire for pair in found for wire in pair},
                         {wire for pair in pairs for wire in pair})
        fixed = apply_swaps(broken, found)
        for x in range(16):
            for y in range(16):
                values = {f"{prefix}{bit:02}": (number >> bit) & 1
                          for prefix, number in (("x", x), ("y", y)) for bit in range(4)}
                self.assertEqual(output_value(evaluate(values, fixed)), x + y)

    def test_correct_adder_and_wrong_swap_count(self):
        initial, gates = make_adder(3)
        self.assertEqual(repair_adder(initial, gates, swaps=0), ())
        with self.assertRaises(ValueError):
            repair_adder(initial, gates, swaps=1)


if __name__ == "__main__":
    unittest.main()
