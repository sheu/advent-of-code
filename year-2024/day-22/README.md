# 2024 Day 22: Monkey Market

[Puzzle](https://adventofcode.com/2024/day/22). Python 3.9+, standard library only.

## Techniques

Simulate a 24-bit xorshift pseudorandom generator. Multiplication by 64
and 2048 becomes left shifts by 6 and 11; integer division by 32 becomes
a right shift by 5. XOR mixes each intermediate value, and masking with
`(1 << 24) - 1` implements modulo `16777216` after each operation.

For Part 1, evolve each buyer's secret exactly 2000 times and sum the final
values. The official example gives `37327623`. Runtime is linear in
buyers times iterations; one buyer's evolution needs constant extra space.

Part 2 turns secrets into prices with modulo 10. Maintain a rolling window
of four price differences, including the difference from the initial
price to the first generated price. For each buyer, store only the first
price offered for each window, even when that price is zero. Aggregate
those first-sale prices across buyers and maximize the total. Buyers with
identical initial secrets are still distinct buyers.

This is streaming sequence processing with hash-map aggregation, not
enumeration of negotiation strategies. Runtime is linear in generated
prices; the global table has at most `19^4` possible difference windows.
The official Part 2 example yields `23` bananas.

## Running and tests

```bash
python3 year-2024/day-22/solution.py
python3 year-2024/day-22/solution.py --part 2
python3 -m unittest discover -s year-2024/day-22 -v
```

From `year-2024`, use `python3 day-22/solution.py`. The default `input.txt`
is beside the script and is Git-ignored. An alternative path can be supplied.
The solver itself does not submit answers.
