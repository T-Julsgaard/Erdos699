"""Position patterns of the 127 open classes at index eight (queue review after B9, 5 December 2026).

The residues are the list for i = 8 in Chhoda's paper (Theorem 1.3 and Section 8; Zenodo 23217290, TeX MD5
2c5174553812ffdb7a641e3d1b9215e8). For each class the row of p in (2, 3, 5, 7) is n mod 8, 9, 25, 49, which lies in
0..7 for every class: the largest power of p divides n - row. The script counts the classes whose four primes lie on
four different rows and lists the others. The identity (n-1)^2 - n(n-2) = 1 applies when two primes share row 1 and
the other two sit on rows 0 and 2.

Usage: python verification/check-octic-class-patterns.py   (instant)
"""

from collections import Counter

CLASSES = [
    50, 100, 1377, 1425, 2107, 3577, 3627, 3726, 5050, 6225, 7155, 7301, 7400, 8478,
    9752, 9850, 10928, 11125, 11225, 12105, 13377, 13528, 13576, 13626, 14456, 14652, 14752, 15778,
    16025, 18326, 19504, 19552, 19650, 22150, 23032, 23177, 24354, 25677, 25825, 25976, 26705, 27882,
    28377, 29351, 29352, 30331, 32050, 33026, 33176, 34353, 35379, 35577, 35625, 36702, 37828, 38225,
    38907, 40329, 40376, 40475, 40626, 41752, 42680, 42826, 45129, 45376, 46504, 47530, 47727, 47728,
    48853, 49050, 50376, 51256, 51500, 52578, 52626, 54929, 55027, 55176, 56106, 58457, 58555, 58851,
    59050, 60176, 61104, 62525, 62577, 63553, 64976, 65025, 65225, 66052, 67131, 67329, 67376, 68553,
    68752, 69876, 70904, 72177, 72226, 72425, 73451, 73550, 74432, 74628, 74776, 74826, 75754, 77077,
    77275, 79480, 79528, 80802, 80901, 81977, 83153, 84330, 84476, 84576, 85653, 86681, 86779, 87176,
    88102,
]
assert len(CLASSES) == len(set(CLASSES)) == 127 and 67376 in CLASSES and 20826 not in CLASSES
patterns = {n: tuple(n % m for m in (8, 9, 25, 49)) for n in CLASSES}
assert all(max(p) <= 7 for p in patterns.values())
distinct = [n for n, p in patterns.items() if len(set(p)) == 4]
shared = {n: p for n, p in patterns.items() if len(set(p)) < 4}
centred = [n for n, p in shared.items() if sorted(p) == [0, 1, 1, 2]]
assert len(distinct) == 119 and len(shared) == 8 and centred == [67376, 72226]
print(f"127 classes: {len(distinct)} with four distinct rows, {len(shared)} with a shared row:")
for n, p in shared.items():
    print(f"  {n}: rows of (2,3,5,7) = {p}" + ("  centred, (n-1)^2 - n(n-2) = 1" if n in centred else ""))
print("All checks passed.")
