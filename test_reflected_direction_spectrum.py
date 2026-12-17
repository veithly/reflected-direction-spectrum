import random
import unittest
from collections import defaultdict
from reflected_direction_spectrum import spectrum

class SpectrumTest(unittest.TestCase):
    def compare(self, pts, period, low, high, modulus, stride):
        expected=defaultdict(lambda:[0,0])
        for a in pts:
            for b in pts:
                d=(b-a)%period
                if low<=d<=high and d%stride==0:
                    expected[(d//stride)%modulus][b<a]+=1
        actual=spectrum(pts,period,low,high,modulus,stride)
        self.assertEqual({j:[v.plain,v.wrap] for j,v in actual.items()},dict(expected))
        for j,v in actual.items():
            a,b=v.example
            d=b-a
            self.assertIn(a,pts)
            self.assertIn(b%period,pts)
            self.assertTrue(low<=d<=high and d%stride==0 and (d//stride)%modulus==j)

    def test_random_finite_circles(self):
        rng=random.Random(65827)
        for _ in range(1600):
            k=rng.randrange(2,70)
            pts={rng.randrange(k) for _ in range(rng.randrange(k+1))}
            pts.update((-x)%k for x in tuple(pts))
            a=rng.randrange(1,k)
            self.compare(pts,k,a,rng.randrange(a,k),rng.randrange(1,20),rng.randrange(1,6))

    def test_zero_and_midpoint(self):
        for pts in ({0},{0,3},{3},{0,1,3,5},set(range(6))):
            self.compare(pts,6,1,5,3,1)

    def test_empty_and_duplicate(self):
        self.assertEqual(spectrum([],8,1,7,4),{})
        self.assertEqual(spectrum([1,1,7],8,1,7,4),spectrum([1,7],8,1,7,4))

    def test_large_sparse(self):
        p=10**30
        self.compare({0,1,p-1,p//2},p,1,p-1,59,1)

    def test_validation(self):
        for data in [({1},8,1,7,4,1),({-1},8,1,7,4,1),({False},8,1,7,4,1),
                     ({0},8,0,7,4,1),({0},8,1,8,4,1),({0},8,1,7,0,1)]:
            with self.assertRaises(ValueError):
                spectrum(*data)
