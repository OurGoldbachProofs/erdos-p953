"""Build and check one finite instance of Sky.Pattern from P953.lean.

At k=1 columns 1 and 3 (zero-based) have the same height. Without the last offset,
points at the same level in those columns would be exactly 2048 units
apart after scaling.

>>> z = curve(1)
>>> z
[-1, 0, 1, 0]
>>> p = offsets(2, z)
>>> p
[0, 0, 0, 1]
>>> check(2, z, p)
>>> distance_bounds(5, -3, 1)
(29, 41)
>>> check(2, z, [0] * 4)
Traceback (most recent call last):
    ...
ValueError: offset constraint failed for columns 1 and 3
"""

import argparse
from fractions import Fraction

SCALE = 10**12
STRIDE = 1024


def curve(k: int) -> list[int]:
    """Iterate Sky.curve, preserving the order within all four blocks."""
    z = [0]
    for level in range(k):
        b = 2**level
        z = [y - b for y in z] + z + [y + b for y in z] + [-y for y in z]
    return z


def offsets(b: int, z: list[int]) -> list[int]:
    """Find the least nonnegative integer offsets allowed by earlier columns.

    Rearranging the second pair inequality in Sky.Pattern gives a lower
    bound on p[j] for each i < j. Each bound increases with p[i], so taking
    their maximum with zero gives the componentwise least solution by
    induction. This avoids computing the real supremum in Sky.pay.
    """
    p = []
    for j, y in enumerate(z):
        lower = 0
        for i in range(j):
            cost = 10**7 * b * (y - z[i]) ** 2 // (j - i)
            lower = max(lower, p[i] + 1 - cost)
        p.append(lower)
    return p


def distance_bounds(dx: int, dy: int, span: int) -> tuple[int, int]:
    """Extrema of dx² + (dy + v)² over all integers -span <= v <= span."""
    near = max(0, abs(dy) - span)
    far = abs(dy) + span
    return dx**2 + near**2, dx**2 + far**2


def check(b: int, z: list[int], p: list[int]) -> None:
    """Check Pattern, containment for t = 64b, and every Safe interval."""
    if b < 1 or len(z) != b**2 or len(p) != b**2:
        raise ValueError("expected b² columns for positive b")
    d = SCALE * b
    span = d // 4 - 1
    radius = d * (64 * b) ** 2
    # Within any one column, distinct points have distances 1 through span.
    if not 1 <= span <= d - 1:
        raise ValueError("same-column distance bound failed")

    for j in range(b**2):
        if abs(z[j]) > b or not 0 <= 8 * p[j] <= d:
            raise ValueError(f"coordinate bounds failed at column {j}")
        x = STRIDE * d * j + p[j]
        y = d * z[j]
        if x**2 + max(y**2, (y + span) ** 2) > radius**2:
            raise ValueError(f"radius bound failed at column {j}")

        for i in range(j):
            g, w = j - i, z[j] - z[i]
            if w**2 > 128 * g:
                raise ValueError(f"height constraint failed for columns {i} and {j}")
            if g * (p[i] + 1 - p[j]) > 10**7 * b * w**2:
                raise ValueError(f"offset constraint failed for columns {i} and {j}")

            # The two row indices independently range from 0 to span.
            # Their difference attains every integer from -span to span.
            m = STRIDE * g
            dx = d * m + p[j] - p[i]
            low, high = distance_bounds(dx, d * w, span)
            if low < (d * m + 1) ** 2 or high > (d * (m + 1) - 1) ** 2:
                raise ValueError(f"unsafe distance between columns {i} and {j}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Check a finite Erdős #953 pattern.")
    # There are b² columns and the pair check takes O(b⁴) time.
    parser.add_argument("k", type=int, choices=range(6), nargs="?", default=1)
    k = parser.parse_args().k
    b = 2**k
    z = curve(k)
    p = offsets(b, z)
    check(b, z, p)

    d = SCALE * b
    points = b**2 * (d // 4)
    print(f"b = {b}, d = {d}, columns = {b**2}, points = {points}")
    if k <= 2:
        print(f"z = {z}\np = {p}")
    area = Fraction(points, 16 * d**2)
    print(f"R = {(128 * b) ** 2}, area after thickening = {area}")


if __name__ == "__main__":
    main()
