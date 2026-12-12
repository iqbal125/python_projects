"""16 - Math and numbers: math module, big ints, modular arithmetic, Fraction/Decimal, random."""

import math
import random
import statistics
from decimal import ROUND_HALF_UP, Decimal, getcontext
from fractions import Fraction

MOD = 10**9 + 7  # standard prime modulus in counting problems


def demo_math_module():
    assert math.inf > 10**100 and -math.inf < -(10**100)
    assert float("inf") == math.inf  # sentinel for min-tracking: best = float("inf")
    assert math.gcd(12, 18) == 6 and math.gcd(12, 18, 27) == 3  # variadic 3.9+
    assert math.lcm(4, 6) == 12  # 3.9+
    assert math.isqrt(17) == 4  # exact integer sqrt (no float error)
    n = 10**30 + 1
    assert math.isqrt(n) ** 2 <= n < (math.isqrt(n) + 1) ** 2
    is_square = lambda x: math.isqrt(x) ** 2 == x
    assert is_square(144) and not is_square(145)
    assert math.comb(5, 2) == 10 and math.perm(5, 2) == 20 and math.factorial(5) == 120
    assert math.ceil(2.1) == 3 and math.floor(-2.1) == -3
    # integer ceil division without floats: -(-a // b)
    a, b = 7, 2
    assert -(-a // b) == 4 == (a + b - 1) // b
    assert math.log2(1024) == 10 and math.log10(1000) == 3 and math.log(8, 2) == 3
    assert math.isclose(math.log(math.e), 1)
    assert math.prod([1, 2, 3, 4]) == 24  # 3.8+
    assert math.dist((0, 0), (3, 4)) == 5.0 and math.hypot(3, 4) == 5.0
    assert (10).bit_length() == 4  # bits needed; ~ floor(log2)+1
    assert math.copysign(3, -0.0) == -3


def demo_big_ints():
    # Python ints are arbitrary precision: no overflow (but big ops are slower).
    big = 2**200
    assert big > 10**60 and len(str(math.factorial(100))) == 158
    # Simulate 32-bit overflow when a problem requires it:
    INT_MAX = 2**31 - 1
    assert (INT_MAX + 1) & 0xFFFFFFFF == 2**31
    to_signed32 = lambda x: ((x + 2**31) % 2**32) - 2**31
    assert to_signed32(INT_MAX + 1) == -(2**31)
    # bit tricks
    x = 0b10110
    assert x & -x == 0b10  # lowest set bit
    assert x & (x - 1) == 0b10100  # clear lowest set bit
    assert (x >> 2) & 1 == 1  # test bit 2
    assert x | (1 << 0) == 0b10111  # set bit 0
    assert 16 & 15 == 0  # power of two check: n & (n-1) == 0
    assert ~5 == -6  # bitwise NOT: -(x+1)


def demo_modular():
    # Reduce at each step to keep numbers small.
    total = 0
    for i in range(1, 101):
        total = (total * 31 + i) % MOD
    assert 0 <= total < MOD
    assert (-3) % MOD == MOD - 3  # Python % is always non-negative for positive MOD
    assert pow(2, 10**18, MOD) == pow(2, 10**18 % (MOD - 1), MOD)  # Fermat's little theorem
    # modular inverse (MOD prime): pow(a, -1, MOD) (3.8+) == pow(a, MOD-2, MOD)
    inv3 = pow(3, -1, MOD)
    assert inv3 == pow(3, MOD - 2, MOD) and (3 * inv3) % MOD == 1
    # modular division: a / b mod p = a * inv(b)
    assert (12 * pow(4, -1, MOD)) % MOD == 3

    # nCr mod p with precomputed factorials
    N = 1000
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (N + 1)
    inv_fact[N] = pow(fact[N], -1, MOD)
    for i in range(N, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD

    def ncr(n, r):
        return 0 if r < 0 or r > n else fact[n] * inv_fact[r] % MOD * inv_fact[n - r] % MOD

    assert ncr(10, 3) == 120 and ncr(1000, 500) == math.comb(1000, 500) % MOD


def demo_fraction_decimal():
    # Fraction: exact rationals (e.g., slopes as dict keys without float error)
    assert Fraction(1, 3) + Fraction(1, 6) == Fraction(1, 2)
    assert Fraction(6, 4) == Fraction(3, 2) and Fraction("0.25") == Fraction(1, 4)
    assert Fraction(0.1) != Fraction(1, 10)  # constructing from a float keeps the float error
    slopes = {Fraction(2, 4), Fraction(1, 2), Fraction(3, 6)}
    assert len(slopes) == 1
    # Decimal: exact base-10 (money). Construct from STRINGS.
    assert Decimal("0.1") + Decimal("0.2") == Decimal("0.3")
    assert Decimal(0.1) != Decimal("0.1")
    assert Decimal("2.675").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) == Decimal("2.68")
    assert round(2.675, 2) == 2.67  # float can't represent 2.675 exactly
    assert getcontext().prec == 28  # default significant digits


def demo_random_and_stats():
    rng = random.Random(42)  # seeded, isolated generator -> reproducible tests
    a = [rng.randint(1, 6) for _ in range(5)]  # inclusive both ends
    rng2 = random.Random(42)
    assert a == [rng2.randint(1, 6) for _ in range(5)]
    assert all(1 <= x <= 6 for x in a)
    r = rng.randrange(0, 10, 2)  # like range(): stop exclusive
    assert r in {0, 2, 4, 6, 8}
    deck = list(range(10))
    rng.shuffle(deck)  # in place
    assert sorted(deck) == list(range(10))
    assert rng.choice("abc") in "abc"
    assert len(set(rng.sample(range(100), 5))) == 5  # without replacement
    assert len(rng.choices("ab", weights=[9, 1], k=10)) == 10  # with replacement
    assert 0 <= rng.random() < 1
    # statistics basics
    assert statistics.mean([1, 2, 3, 4]) == 2.5 and statistics.median([3, 1, 2]) == 2
    assert statistics.mode([1, 1, 2]) == 1


if __name__ == "__main__":
    demo_math_module()
    demo_big_ints()
    demo_modular()
    demo_fraction_decimal()
    demo_random_and_stats()
    print("16_math_and_numbers: all checks passed")
