"""Exact forward-gap residues for reflection-invariant finite circle sets."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Direction:
    """Per-residue directed multiplicities split at the period boundary."""
    plain: int
    wrap: int
    example: tuple[int, int]

def spectrum(points, period, low, high, modulus, stride=1):
    """Map integer directions to counts and unrolled witnesses.

    The reflected set must contain -x modulo period whenever it contains x.
    A directed gap d is eligible if low <= d <= high and stride divides d.
    Its direction is (d // stride) modulo modulus.

    >>> x = spectrum({2, 5, 7, 10}, 12, 2, 5, 4)
    >>> sum(v.plain + v.wrap for v in x.values())
    6
    >>> x[2]
    Direction(plain=1, wrap=0, example=(5, 7))
    """
    arguments=(period,low,high,modulus,stride)
    if any(type(v) is not int for v in arguments) or not (
        0 < low <= high < period and modulus > 0 and stride > 0
    ):
        raise ValueError("require integer 0 < low <= high < period, modulus and stride > 0")
    pts=set(points)
    if any(type(x) is not int or not 0 <= x < period for x in pts):
        raise ValueError("point outside integer coordinates of one period")
    if any((-x) % period not in pts for x in pts):
        raise ValueError("points must be closed under reflection")
    data={}
    def hit(a,b,wrapped):
        d=b-a
        if low<=d<=high and d%stride==0:
            j=(d//stride)%modulus
            cell=data.setdefault(j,[0,0,(a,b)])
            cell[wrapped]+=1
    ordered=sorted(pts)
    for i,u in enumerate(ordered):
        for v in ordered[i:]:
            if u<v:
                hit(u,v,0)
            # The wrap branch is a positive sum after reflecting the start.
            # u=0 has reflected start 0, so its wrap is not possible.
            if u and v and u+v<period:
                hit(period-u,period+v,1)
                if u!=v:
                    hit(period-v,period+u,1)
    # When the arrival point is 0 its representative in the next period is period.
    if 0 in pts:
        for u in ordered:
            if u:
                hit(period-u,period,1)
    return {j:Direction(*cell) for j,cell in sorted(data.items())}
