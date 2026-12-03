#!/usr/bin/env python3
"""Exact checks of the mixed torus variation and its uniform mass bound.

This checks algebraic identities, not the physical admissibility of a
compactification or a numerical approximation to its infinite winding sum.
"""
from fractions import Fraction as Q
from math import isqrt
import sympy as sp


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


r, t, u = sp.symbols("r t u", real=True)
c = (8 + 10*r)/9
mu = 2*(28*r + 17)/(11*(5*r + 4))
v = (1-r)/9
# Metric flow: normal line exp(4u), transverse metric exp(2u).
# The external Weyl prefactor contributes exp(-18u).
winding = sp.exp(-18*u)*((1-t)*sp.exp(4*u)+t*sp.exp(2*u))**(-sp.Rational(11, 2))
second = sp.expand(sp.diff(winding, u, 2).subs(u, 0))
require(second == 1600 - 902*t + 143*t*t, "mixed winding derivative")
require(2**2+7+ (2+7)**2 == 92, "mixed kinetic norm")
upper = sp.factor(28**2 + 32**2*r - c*(1600-902*mu+143*mu**2))
h = sp.factor(upper/(92*v))
g = -16*(3262*r*r+397*r-1391)/(693*(5*r+4)*(1-r))
require(sp.factor(h-2*(6308*r*r-331*r-4681)/(253*(1-r)*(5*r+4))) == 0,
        "mixed Rayleigh bound")
require(sp.factor(sp.diff(h,r)-18*(517*r*r+406*r+373)/(253*(1-r)**2*(5*r+4)**2)) == 0,
        "mixed bound increases")
require(sp.factor(sp.diff(g,r)+16*(583*r*r+1354*r+331)/(77*(1-r)**2*(5*r+4)**2)) == 0,
        "transverse bound decreases")
P = 90692*r*r+4745*r-50077
require(sp.factor(h-g-2*P/(1449*(1-r)*(5*r+4))) == 0, "crossing polynomial")
root = (-4745+27*sp.sqrt(24950409))/181384
kappa = sp.Rational(5098,385)-6*sp.sqrt(24950409)/4235
require(sp.simplify(P.subs(r,root)) == 0, "exact crossing root")
require(sp.simplify(h.subs(r,root)+kappa) == 0, "exact uniform mass constant")
# Rational enclosure of the radical certifies the displayed decimals.
scale = 10**12
lower_integer = isqrt(24950409*scale*scale)
lo, hi = Q(lower_integer,scale), Q(lower_integer+1,scale)
require(lo*lo < 24950409 < hi*hi, "radical enclosure")
root_lo=(-4745+27*lo)/181384
root_hi=(-4745+27*hi)/181384
k_lo=Q(5098,385)-6*hi/4235
k_hi=Q(5098,385)-6*lo/4235
require(Q(71737880,10**8) < root_lo < root_hi < Q(71737882,10**8), "root decimal enclosure")
require(Q(616476254,10**8) < k_lo < k_hi < Q(616476255,10**8), "mass decimal enclosure")
require(k_lo > 6, "simple mass bound")
radial_at_zero = (24**2-27**2*sp.Rational(8,9))/(72*sp.Rational(1,9))
require(radial_at_zero == -9 and radial_at_zero < -kappa, "zero-electric radial boundary")
print("Mixed winding second derivative: 1600 - 902*t + 143*t^2")
print("Mixed kinetic norm: 92; variance contribution: -143*C*Var(t)")
print("Monotonicity and crossing polynomial 90692*r^2+4745*r-50077: PASS")
print("0.71737880 < r_star < 0.71737882")
print("6.16476254 < kappa < 6.16476255")
print("Uniform torus mass bound: m_min^2/H^2 <= -kappa < -6")
print("Zero-electric branch: radial m_min^2/H^2 <= -9 < -kappa")
