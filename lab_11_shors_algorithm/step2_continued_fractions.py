import math
from fractions import Fraction

N = 15
a = 7
measured_phase = 4 / 16  # From measurement '0100'
frac = Fraction(measured_phase).limit_denominator(N)
r = frac.denominator

print(f"Extracted period r = {r}")
if r % 2 == 0:
    factor1 = math.gcd(a ** (r // 2) - 1, N)
    factor2 = math.gcd(a ** (r // 2) + 1, N)
    print(f"Non-trivial factors of {N}: {factor1} and {factor2}")
