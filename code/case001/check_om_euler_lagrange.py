"""Symbolically verify the energy-vs-Onsager-Machlup Euler-Lagrange equations.

Model: dX_t = b(X_t) dt + sigma dW_t, with constant scalar sigma > 0.
The OM convention follows Brocker (2018) and Huang et al. (2025):
S_OM = 1/2 int [ (xdot-b(x))**2/sigma**2 + b'(x) ] dt.
"""
import sympy as sp

t = sp.symbols("t", real=True)
sigma = sp.symbols("sigma", positive=True)
x = sp.Function("x")(t)
b = sp.Function("b")
xdot = sp.diff(x, t)

L_energy = (xdot - b(x))**2 / (2 * sigma**2)
L_om = L_energy + sp.diff(b(x), x) / 2


def euler_lagrange(L):
    return sp.simplify(sp.diff(sp.diff(L, xdot), t) - sp.diff(L, x))


EL_energy = sp.simplify(sigma**2 * euler_lagrange(L_energy))
EL_om = sp.simplify(sigma**2 * euler_lagrange(L_om))
expected_energy = sp.diff(x, t, 2) - b(x) * sp.diff(b(x), x)
expected_om = expected_energy - sigma**2 * sp.diff(b(x), x, 2) / 2

assert sp.simplify(EL_energy - expected_energy) == 0
assert sp.simplify(EL_om - expected_om) == 0

# Nonlinear drift b(x) = -x^3: the divergence correction changes the EL equation.
b1 = sp.diff(b(x), x)
b2 = sp.diff(b(x), x, 2)
nonlinear_subs = {
    b(x): -x**3,
    b1: -3*x**2,
    b2: -6*x,
}
EL_energy_nonlinear = sp.simplify(expected_energy.subs(nonlinear_subs))
EL_om_nonlinear = sp.simplify(expected_om.subs(nonlinear_subs))
expected_energy_nonlinear = sp.diff(x, t, 2) - 3*x**5
expected_om_nonlinear = sp.diff(x, t, 2) - 3*x**5 + 3*sigma**2*x

assert sp.simplify(EL_energy_nonlinear - expected_energy_nonlinear) == 0
assert sp.simplify(EL_om_nonlinear - expected_om_nonlinear) == 0
assert sp.simplify(EL_om_nonlinear - EL_energy_nonlinear - 3*sigma**2*x) == 0

# For affine drift b(x)=a*x+c, b'(x)=a is constant, so the OM correction
# is a path-independent additive constant on a fixed time interval.
a, c, T = sp.symbols("a c T", real=True)
constant_divergence_correction = sp.simplify(sp.integrate(a / 2, (t, 0, T)))
assert sp.simplify(constant_divergence_correction - a*T/2) == 0

print("PASS: general Euler-Lagrange identities verified")
print("PASS: b(x)=-x^3 gives distinct energy and OM equations")
print("Energy EL: ", expected_energy_nonlinear)
print("OM EL:     ", expected_om_nonlinear)
print("PASS: affine drift adds only a path-independent constant on fixed [0,T]")
print("OM correction for b(x)=a*x+c: ", constant_divergence_correction)
