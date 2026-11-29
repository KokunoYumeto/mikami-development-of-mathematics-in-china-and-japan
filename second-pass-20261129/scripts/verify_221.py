"""Check the printed PDF221 rind data and editorial decimal expansions."""
from decimal import Decimal, localcontext
from fractions import Fraction
import json
import mpmath as mp

mp.mp.dps = 80
values = {}
for increment in ('0.01', '0.0001', '0.0000001', '0.000001'):
    d = mp.mpf(increment)
    # Difference of sphere volumes divided by radial, not diametral, thickness.
    direct = ((mp.pi / 6) * ((10 + d) ** 3 - 10 ** 3)) / (d / 2)
    reduced = mp.pi * (100 + 10 * d + d * d / 3)
    assert abs(direct - reduced) < mp.mpf('1e-65')
    values[increment] = mp.nstr(reduced, 70)

a, b, c = map(Fraction, ('314.473529344', '314.162406984', '314.15929677'))
rectified = b - (a - b) * (b - c) / ((a - b) - (b - c))
with localcontext() as ctx:
    ctx.prec = 75
    rectified_decimal = str(Decimal(rectified.numerator) / Decimal(rectified.denominator))
assert values['0.0001'].startswith('314.162406962104889')
assert values['0.0000001'].startswith('314.159268500571987')
assert rectified_decimal.startswith('314.159265363994582')
print(json.dumps({'rind_quotients': values,
                  'rectified_exact': str(rectified),
                  'rectified_decimal': rectified_decimal}, indent=2))
