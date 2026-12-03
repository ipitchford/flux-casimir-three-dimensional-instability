"""Exact algebra used in the three-dimensional no-go paper. Run with Python and SymPy."""
from itertools import combinations
from math import comb
from fractions import Fraction
import sympy as sp


def require(condition, message):
    """Fail explicitly; verification remains active under Python -O."""
    if not condition:
        raise RuntimeError(message)

a, b, e, c, p, r = sp.symbols("a b e c p r", real=True)
terms = [(a,(4,-6)), (b,(4,-4)), (e,(8,0)), (-c,(6,-3))]
v = sp.Matrix([3,-2])
require([v.dot(sp.Matrix(k)) for _,k in terms] == [24,20,24,24], 'four exponential weights')
grad = sum((weight*sp.Matrix(k) for weight,k in terms), sp.zeros(2,1))
sol = sp.solve(grad, (e,c))
hess = sum((weight*sp.Matrix(k)*sp.Matrix(k).T for weight,k in terms), sp.zeros(2))
hs = sp.simplify(hess.subs(sol))
value = sum(weight for weight,_ in terms).subs(sol).expand()
require(value == b/6, 'stationary energy')
require(sp.expand((v.T*hs*v)[0]+480*value) == 0, 'mixed directional Hessian')
require(sp.factor(hs.det()) == -32*b*(5*a+2*b), 'Hessian determinant')
# Uniform internal derivative energy (possibly signed).
w = 16
require((w-20)*(w-24) == 32, 'weight-16 operator factor')
require(sp.expand(-480*((b+2*p)/6)+32*p + 384*((b+2*p)/6)+16*b)==0, 'weight-16 correction identity')
# Independent Lorentzian test on every external/internal decomposable basis pair.
def exterior(left, right):
    if set(left).intersection(right):
        return 0, ()
    sign = (-1)**sum(i>j for i in left for j in right)
    return sign, tuple(sorted(left+right))
def star(indices, dimension, lorentz=False):
    other = tuple(i for i in range(dimension) if i not in indices)
    sign,_ = exterior(indices, other)
    return sign * (-1 if lorentz and 0 in indices else 1), other
def coefficient_wedge(left,right):
    out={}
    for i,vi in left.items():
        for j,vj in right.items():
            sign,k=exterior(i,j)
            if sign:
                out[k]=out.get(k,0)+sign*vi*vj
    return {k:v for k,v in out.items() if v}
def hodged(form):
    return {star(k,10,True)[1]:star(k,10,True)[0]*v for k,v in form.items()}
v3=(0,1,2)
checked=0
for internal_H in combinations(range(3,10),3):
    H={v3:1, internal_H:1}
    for E in [()] + [(i,) for i in range(3,10) if i not in internal_H]:
        s,B=exterior(internal_H,E)
        _,external=exterior(v3,E)
        G={B:s,external:1}
        require(not coefficient_wedge(H,G), 'first Lorentzian wedge constraint')
        require(not coefficient_wedge(H,hodged(G)), 'second Lorentzian wedge constraint')
        require(sum(n*n*(-1 if 0 in k else 1) for k,n in G.items())==0, 'null Lorentzian norm')
        checked+=1
require(checked==175, 'basis example count')
# Torus stationary constraints, radius and shear traces.
c_ratio = (8+10*r)/9
v_ratio = sp.factor(1+r-c_ratio)
require(sp.simplify(v_ratio - (1-r)/9) == 0, 'torus stationary energy')
mu = sp.factor((13*c_ratio-4-2*r)/(11*c_ratio))
shape_trace = sp.factor(sp.Rational(216,7) - 22*c_ratio*(39*mu**2-27*mu)/7)
expected = -16*(3262*r**2+397*r-1391)/(231*(5*r+4))
require(sp.simplify(shape_trace-expected) == 0, 'transverse trace formula')
radial = sp.factor((24**2+30**2*r-27**2*c_ratio)/(72*v_ratio))
shear = sp.factor(shape_trace/(27*v_ratio))
require(sp.simplify(sp.diff(shear,r) +
    16*(583*r**2+1354*r+331)/(77*(1-r)**2*(5*r+4)**2)) == 0, 'transverse monotonicity')
# Independent full-shape comparison at the point where the radial test vanishes.
# For a p-form in eight dimensions the shape trace is four times the
# diagonal contribution p-p^2/8 plus the off-diagonal contribution p(8-p)/2.
flux_shape = lambda degree: 4*(sp.Rational(degree)-sp.Rational(degree**2,8)+sp.Rational(degree*(8-degree),2))
casimir_shape = 4*sp.Rational(11,2)*(sp.Rational(13,2)*sp.Rational(7,8)-sp.Rational(35,8))
full_shape = sp.factor(flux_shape(4)+r*flux_shape(7)-casimir_shape*c_ratio)
require(sp.expand(full_shape-(sp.Rational(43,3)-sp.Rational(175,12)*r)) == 0, "full shape trace")
probe=sp.Rational(4,5)
require(radial.subs(r,probe) == 0, "radial test at r=4/5")
require(full_shape.subs(r,probe) == sp.Rational(8,3), "positive full shape trace at r=4/5")
require(shape_trace.subs(r,probe) == -sp.Rational(50714,5775), "negative transverse trace at r=4/5")
# trace on exterior powers for each coordinate basis form.
for I in combinations(range(7),3):
    diag_norm = len(I)-Fraction(len(I)**2,7)
    off_diag = Fraction(sum((i in I)!=(j in I) for i,j in combinations(range(7),2)),2)
    require(4*(diag_norm+off_diag)==Fraction(216,7), 'exterior-cube diagonal coefficient')
print("Half-maximal mixed Hessian, determinant, correction identity: PASS")
print(f"Lorentzian exterior/Hodge tests on {checked} nonzero flux pairs: PASS")
print("Half-maximal bounds for D=7,8,9,10: " + ", ".join(str(-sp.Rational(120,D+6)) for D in range(7,11)))
print("T8 at r=4/5: radial ratio=0; full shape trace/A=8/3; transverse trace/A <= -50714/5775")
print(f"Transverse exterior-power trace on all {comb(7,3)} coordinate 3-forms: PASS")
