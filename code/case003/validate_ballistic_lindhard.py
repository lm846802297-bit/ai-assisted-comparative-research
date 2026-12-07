#!/usr/bin/env python3
"""Independent quadrature check of the 1D ballistic Lindhard/Doppler identity."""
import json
import math
from pathlib import Path
import numpy as np
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parent
p = json.loads((ROOT / "../../data/CASE-003_lindhard_input.json").read_text(encoding="utf-8"))
hbar = float(p["hbar"])
m = float(p["mass"])
gs = float(p["spin_degeneracy"])
mu_l = float(p["mu_left"])
mu_r = float(p["mu_right"])
e0 = float(p["band_edge"])
q = float(p["q"])
omega = float(p["omega"])
eta = float(p["eta"])

if not (mu_l > e0 and mu_r > e0):
    raise ValueError("Both reservoir chemical potentials must exceed the subband edge.")

kfl = math.sqrt(2.0 * m * (mu_l - e0)) / hbar
kfr = math.sqrt(2.0 * m * (mu_r - e0)) / hbar
kd = 0.5 * (kfl - kfr)
kf = 0.5 * (kfl + kfr)
vd = hbar * kd / m


def energy(k):
    return e0 + hbar * hbar * k * k / (2.0 * m)


def f_bias(k):
    return 1.0 if (-kfr <= k <= kfl) else 0.0


def pi_integral(qv, wv, kmin, kmax, occ, broadening, breaks=()):
    def integrand(k):
        den = hbar * wv + energy(k) - energy(k + qv) + 1j * broadening
        return (occ(k) - occ(k + qv)) / den
    points = sorted(set([x for x in breaks if kmin < x < kmax]))
    re = quad(lambda x: integrand(x).real, kmin, kmax, points=points, epsabs=1e-10, epsrel=1e-10, limit=1000)[0]
    im = quad(lambda x: integrand(x).imag, kmin, kmax, points=points, epsabs=1e-10, epsrel=1e-10, limit=1000)[0]
    return gs * (re + 1j * im) / (2.0 * math.pi)


# Finite-bias direct integral and the exact Doppler-shifted equilibrium integral.
lo = -kfr - q - 1.0
hi = kfl + 1.0
pi_bias = pi_integral(q, omega, lo, hi, f_bias, eta, breaks=(-kfr, kfl, -kfr - q, kfl - q))


def f_eq(k):
    return 1.0 if abs(k) <= kf else 0.0


pi_shift = pi_integral(q, omega - vd * q, -kf - q - 1.0, kf + 1.0, f_eq, eta, breaks=(-kf, kf, -kf - q, kf - q))

# Equilibrium closed form versus direct quadrature for an independent benchmark.
eq = p["equilibrium_check"]
kf0 = float(eq["kF"])
q0 = float(eq["q"])
w0 = float(eq["omega"])
e0b = float(eq["eta"])
C = hbar * hbar * q0 * q0 / (2.0 * m)
B = hbar * hbar * q0 / m
Omega = hbar * w0 + 1j * e0b
ratio = (Omega * Omega - (C - B * kf0) ** 2) / (Omega * Omega - (C + B * kf0) ** 2)
pi_closed = gs * m / (2.0 * math.pi * hbar * hbar * q0) * np.log(ratio)
pi_quad = pi_integral(q0, w0, -kf0 - q0 - 1.0, kf0 + 1.0, lambda k: 1.0 if abs(k) <= kf0 else 0.0, e0b, breaks=(-kf0, kf0, -kf0 - q0, kf0 - q0))

static = []
for qs in p["static_small_q"]:
    Cs = hbar * hbar * qs * qs / (2.0 * m)
    Bs = hbar * hbar * qs / m
    rr = ((Cs - Bs * kf0) ** 2) / ((Cs + Bs * kf0) ** 2)
    val = gs * m / (2.0 * math.pi * hbar * hbar * qs) * math.log(rr)
    target = -gs * m / (math.pi * hbar * hbar * kf0)
    static.append({"q": qs, "pi_static": val, "compressibility_limit": target, "abs_error": abs(val - target)})

out = {
    "kF_left": kfl,
    "kF_right": kfr,
    "k_drift": kd,
    "kF_shifted": kf,
    "drift_velocity": vd,
    "pi_finite_bias_direct": [float(pi_bias.real), float(pi_bias.imag)],
    "pi_doppler_shifted_equilibrium": [float(pi_shift.real), float(pi_shift.imag)],
    "doppler_identity_abs_error": float(abs(pi_bias - pi_shift)),
    "equilibrium_pi_direct": [float(pi_quad.real), float(pi_quad.imag)],
    "equilibrium_pi_closed_form": [float(pi_closed.real), float(pi_closed.imag)],
    "equilibrium_closed_form_abs_error": float(abs(pi_quad - pi_closed)),
    "static_compressibility_checks": static,
}
(ROOT / "../../data/CASE-003_lindhard_output.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")

assert out["doppler_identity_abs_error"] < 1e-8
assert out["equilibrium_closed_form_abs_error"] < 1e-8
assert static[-1]["abs_error"] < 1e-6
print(json.dumps(out, indent=2))
