# Reflected direction spectrum

Count gaps on a finite circle whose designated sites are closed under reflection through the origin. For each forward-gap residue, report separate direct and wraparound counts, and an exact directed witness. Useful for finite cyclic geometry, spacing diagnostics and reflection-symmetric point patterns. The gap band is inclusive, with an optional exact divisibility condition (stride) before reducing a gap modulo the chosen direction count.

A witness is `(start, unrolled_end)`: the start is in the base period and a wrapped end lies in the following period. The wraparound branch uses the positive sum of the reflected start and arrival point. Boundary fixed points are handled explicitly. All operations are integer-only; the implementation is quadratic in the number of distinct points and doesn't allocate by the circumference.

    >>> from reflected_direction_spectrum import spectrum
    >>> result = spectrum({1, 7}, 8, 1, 7, 4)
    >>> [(j, d.plain, d.wrap) for j, d in result.items()]
    [(2, 1, 1)]

Run `python3 -m unittest` and `python3 -m doctest README.md reflected_direction_spectrum.py`. MIT, no dependencies beyond Python 3.10+.
