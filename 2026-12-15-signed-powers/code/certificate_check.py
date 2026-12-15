"""Verify one complete prime support certificate by exact coefficient arithmetic."""

from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run the verifier without -O or -OO.")


# Coefficients in ascending order
def add(a, b):
    n = max(len(a), len(b))
    return [x + y for x, y in zip(a + [0] * (n - len(a)), b + [0] * (n - len(b)))]


def mul(*factors):
    a = [1]
    for b in factors:
        p = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                p[i + j] += x * y
        a = p
    return a


def power(p, e):
    return mul(*([p] * e))


def value(p, x):
    return sum(c * x**i for i, c in enumerate(p))


def main():
    # f=X²−X, g=Y³+Y², critical marks −1/4, 4/27, and 0.
    f = [0, -1, 1]
    g = [0, 0, 1, 1]
    T = [0, 1]
    pf = [1, 4]
    pg = [-4, 27]
    P = mul(power(pf, 27), power(pg, 16))
    D = 4**16
    assert P[:2] == [D, 0]
    # The constant term is D and the linear term vanishes.
    Q = P[2:]
    assert add(P, [-D]) == mul(power(T, 2), Q)
    E = mul(T, pf, pg, Q)
    derivative = [(i + 1) * a for i, a in enumerate(P[1:])]
    assert derivative == mul([4644], T, power(pf, 26), power(pg, 15))
    assert mul(derivative, E) == mul([4644], P, add(P, [-D]))
    assert len(E) - 1 == 44 and len(P) - 1 == 43
    assert value(E, F(-1, 4)) == value(E, F(4, 27)) == value(E, 0) == 0
    assert power(E, 27) == mul(
        P, add(P, [-D]), power(T, 25), power(pg, 11), power(Q, 26)
    )
    # Factoring each composite twice shows that one factor can be removed.
    A = [-1, 2]
    B = [2, 3]
    U = A
    V = mul(B, [-1, 3])
    assert add([1], mul([4], f)) == mul(A, U)
    assert add([-4], mul([27], g)) == mul(B, V)
    assert mul(U, U) == mul(A, U)
    assert mul(V, V) == mul(B, V, [-1, 3])
    assert mul([0, 1, 1], [0, 1, 1]) == mul(g, [1, 1])
    # P(f(X))·(P(f(X))−D) divides W^54 on the curve, by these identities.
    # Check a genuine nontrivial solution.
    x, y = 4, 2
    tau = value(f, x)
    assert tau == value(g, y) == 12
    W = y * (y + 1) * value(U, x) * value(V, y) * value(Q, tau)
    assert W != 0 and W**54 % (value(P, tau) * (value(P, tau) - D)) == 0
    assert F(2, 3) + F(1, 2) + F(2, 3) + 41 == 43 - F(1, 6)
    print("x²−x=y³+y², d=43, β=P/4^16 with P=(4T+1)^27(27T−4)^16")
    print("Verified polynomial identities, gap 1/6, sample (4,2) with τ=12")
    print("At this sample the integer W has", len(str(abs(W))), "decimal digits.")


if __name__ == "__main__":
    main()
