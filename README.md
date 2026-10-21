# integer-multiplier

A bit-level simulation of a **32-bit sequential (shift-and-add) hardware multiplier** in Python. It produces a 64-bit product in exactly 32 clock cycles, without using `+`, `-`, `*` or `/`.

Built for a Computer Organization course. The handout is in [PROJECT.md](PROJECT.md) and [ASSIGNMENT.md](ASSIGNMENT.md).

## How it works

The circuit has three registers: a 64-bit **multiplicand**, a 32-bit **multiplier** and a 64-bit **product** that starts at 0. Each clock cycle:

1. If the lowest bit of the multiplier is `1`, add the multiplicand to the product.
2. Shift the multiplicand **left** by 1 (masked to 64 bits).
3. Shift the multiplier **right** by 1 (logical shift).

After 32 cycles every bit of the multiplier has been examined, and the product register holds `a × b`.

Addition itself is done in `alu.py` with only bitwise logic, the way a ripple-carry adder works: `sum = a XOR b`, `carry = (a AND b) << 1`, repeated until the carry is 0. A static check in the grader rejects the submission if it uses normal arithmetic operators.

Inputs and outputs are binary strings; `codec_student.py` converts them to fixed-width unsigned integers and back.

## Run

```bash
python run_student.py   # writes results to student_outputs/
python run_grader.py    # checks for banned operators, then scores 50 test cases
```

All 50 test cases pass (100/100).
