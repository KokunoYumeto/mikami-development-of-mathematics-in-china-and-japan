"""Recheck the keg interpolation and numerical examples on PDF83."""
import json
import sympy as z
from computations import page083
m,s,d,w=z.symbols("m s d w",nonzero=True)
a=2*w/d-1
printed=m+a*(s-m)
geometric=s+a*(m-s)
assert z.factor(printed-geometric)==(s-m)*(4*w-3*d)/d
assert z.simplify((printed-geometric).subs(w,3*d/4))==0
print(json.dumps(page083(),indent=2))
