# Reproducing the sign counts

Run from this directory after following the [repository setup](../../README.md). The short command checks the analytic range, the two output tables and the three displayed sharpness examples.

```sh
nice -n 15 uv run --frozen python -I verify.py
```

To regenerate the main table with C++20, use a fresh work directory. Keep assertions enabled.

```sh
work=$(nice -n 15 mktemp -d)
nice -n 15 clang++ -O3 -Wall -Wextra -Werror -std=c++20 count.cpp -o "$work/count"
nice -n 15 "$work/count" < cases.txt > "$work/minima.csv"
nice -n 15 cmp "$work/minima.csv" minima.csv
```

For sustained jobs on macOS add `taskpolicy -b` after `nice -n 15`. The [second implementation](independent/README.md) regenerates a separate table with no symmetry reduction.

**Files.** [bounds.py](bounds.py) tests the squared inequalities and compares the result with [cases.txt](cases.txt). Each case gives the field size followed by its characteristic. The analytic tail is proved separately in Section 3 of the paper.

[The main table](minima.csv) records the size, characteristic, generator count, minimum, witnessing coefficients b and c of X²+bX+c, and the two sign counts at that polynomial. For q=p^d elements are numbered by base-p digits in ascending degree. In degree two the square of T is the least positive nonsquare. In degrees three and four the field has characteristic three and T³=T+1 or T⁴=2T+1 respectively. A full multiplicative cycle is checked in each quotient. The independent search uses a different representation, so compare minima and counts rather than coefficient labels.

The comparison covers every analytic exception. Seeing a positive sign in a sample of arguments would not by itself prove a proportion bound.
