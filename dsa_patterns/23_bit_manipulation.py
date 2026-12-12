"""
Bit Manipulation

When to use (signals in the problem statement):
    - "Every element appears twice except one" -> XOR
    - "Count set bits", "power of two", "reverse bits"
    - "Without using + or -" (add with XOR/AND)
    - Small set of items (n <= 20) where a subset can be an integer mask
    - DP over subsets (bitmask DP), toggling states
Core idea:
    Common tricks:
      x & (x - 1)   clears the lowest set bit     (x & (x-1) == 0 -> power of two)
      x & -x        isolates the lowest set bit
      a ^ a = 0, a ^ 0 = a, XOR is commutative  -> pairs cancel out
      x >> i & 1    reads bit i;  x | (1 << i) sets it;  x & ~(1 << i) clears it;
      x ^ (1 << i)  toggles it
      (1 << n) - 1  mask with the lowest n bits set
Complexity: O(1) per op on fixed-width ints; O(bits) loops; subsets O(2^n * n)
Common pitfalls (Python specific):
    - Python ints are ARBITRARY PRECISION: negative numbers have infinitely many
      leading 1s, so `while x: x >>= 1` never ends for x < 0. Mask to 32 bits:
      x & 0xFFFFFFFF, and convert back: x if x < 2**31 else x - 2**32
    - bin(-5) is '-0b101' (sign + magnitude), not two's complement
    - Operator precedence: `x & 1 == 0` means `x & (1 == 0)`; use parentheses
Practice (NeetCode 150): Single Number, Number of 1 Bits, Counting Bits, Reverse Bits,
    Missing Number, Sum of Two Integers, Reverse Integer
"""

MASK32 = 0xFFFFFFFF


# ---------------------------------------------------------------------------
# TEMPLATE: iterate over set bits / basic bit ops
# ---------------------------------------------------------------------------
def count_bits_kernighan(x: int) -> int:
    count = 0
    while x:                                  # 1. loop runs once per SET bit
        x &= x - 1                            # 2. drop the lowest set bit
        count += 1
    return count                              # builtin: x.bit_count() (3.10+)


def get_bit(x: int, i: int) -> int:
    return (x >> i) & 1


def set_bit(x: int, i: int) -> int:
    return x | (1 << i)


def clear_bit(x: int, i: int) -> int:
    return x & ~(1 << i)


def is_power_of_two(x: int) -> bool:
    return x > 0 and x & (x - 1) == 0         # exactly one set bit


def lowest_set_bit(x: int) -> int:
    return x & -x                             # e.g. 12 (1100) -> 4 (100)


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def single_number(nums: list[int]) -> int:
    """XOR pairing: duplicates cancel, the single one remains."""
    result = 0
    for x in nums:
        result ^= x
    return result


def missing_number(nums: list[int]) -> int:
    """XOR all indices 0..n with all values; the missing one has no partner."""
    result = len(nums)
    for i, x in enumerate(nums):
        result ^= i ^ x
    return result


def counting_bits(n: int) -> list[int]:
    """bits[i] = bits[i >> 1] + (i & 1): i is i//2 shifted left plus its last bit."""
    bits = [0] * (n + 1)
    for i in range(1, n + 1):
        bits[i] = bits[i >> 1] + (i & 1)
    return bits


def reverse_bits(n: int) -> int:
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)      # shift result left, append n's last bit
        n >>= 1
    return result


def get_sum(a: int, b: int) -> int:
    """Add without + : XOR = sum without carry, AND << 1 = carry.
    Mask to 32 bits so negative numbers terminate (Python caveat)."""
    a, b = a & MASK32, b & MASK32
    while b:
        a, b = (a ^ b) & MASK32, ((a & b) << 1) & MASK32
    return a if a < 2**31 else a - 2**32      # reinterpret as signed 32-bit


def subsets_bitmask(nums: list[int]) -> list[list[int]]:
    """Each mask in [0, 2^n) picks the items whose bits are set."""
    n = len(nums)
    return [[nums[i] for i in range(n) if mask >> i & 1] for mask in range(1 << n)]


if __name__ == "__main__":
    assert count_bits_kernighan(11) == 3 == (11).bit_count()
    assert get_bit(0b1010, 1) == 1 and get_bit(0b1010, 0) == 0
    assert set_bit(0b1000, 1) == 0b1010 and clear_bit(0b1010, 3) == 0b0010
    assert is_power_of_two(64) and not is_power_of_two(0) and not is_power_of_two(6)
    assert lowest_set_bit(12) == 4
    assert single_number([4, 1, 2, 1, 2]) == 4
    assert missing_number([3, 0, 1]) == 2 and missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
    assert counting_bits(5) == [0, 1, 1, 2, 1, 2]
    assert reverse_bits(0b00000010100101000001111010011100) == 964176192
    assert get_sum(1, 2) == 3 and get_sum(-2, 3) == 1 and get_sum(-5, -7) == -12
    assert sorted(subsets_bitmask([1, 2, 3])) == sorted(
        [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]])
    # Python negative-number caveats
    assert bin(-5) == "-0b101"
    assert -5 & MASK32 == 0xFFFFFFFB          # two's complement view in 32 bits
    assert -1 >> 10 == -1                     # arithmetic shift: never reaches 0
    print("23_bit_manipulation.py: all examples passed")
