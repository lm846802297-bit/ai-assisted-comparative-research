#!/usr/bin/env python3
"""Independent multi-subband ballistic Keldysh/Lindhard and gate-RPA pilot.

The model is an illustrative separable rectangular channel.  The Keldysh
energy integral is evaluated in its exact ballistic spectral form; an
independent interval Gauss rule and adaptive quadrature are compared.
"""
from __future__ import annotations
import json, math, hashlib, platform, os, sys, subprocess
from pathlib import Path
import numpy as np
import scipy
from scipy.integrate import quad
from scipy.special import roots_legendre
from scipy.optimize import minimize_scalar

ROOT = Path(__file__).resolve().parent
INPUT_PATH = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "input.json"
OUTDIR = INPUT_PATH.parent
P = json.loads(INPUT_PATH.read_text())
C = P["constants"]
CH = P["channel"]
RES = P["reservoirs"]
RSP = P["response"]
GATE = P["gate"]
NUM = P["numerics"]

HBAR = C["hbar_eVs"]
ME = C["electron_mass_kg"]
E_CHARGE = C["elementary_charge_C"]
EPS0 = C["epsilon0_F_per_m"]
EVJ = C["eV_J"]
MX = CH["m_x_over_me"]
MZ = CH["m_z_over_me"]
GS = CH["spin_degeneracy"]
Z0, Z1 = CH["z_min_nm"], CH["z_max_nm"]
LZ = Z1 - Z0
WY = CH["y_width_nm"]
NS = CH["n_subbands"]
MU_L, MU_R = RES["mu_left_eV"], RES["mu_right_eV"]
Q0, OMEGA0, ETA0 = RSP["q_nm_inv"], RSP["omega_eV"], RSP["eta_eV"]

# hbar^2/(2m) in eV nm^2.
a_x = HBAR**2 * EVJ * 1e18 / (2.0 * MX * ME)
# Infinite-well transverse subband edges.
En = np.array([HBAR**2 * EVJ * 1e18 * (n * math.pi / LZ)**2 /
               (2.0 * MZ * ME) for n in range(1, NS + 1)])
# At T=0 the occupied momentum interval is [-kF_R,n, kF_L,n].
# A reservoir below a subband edge simply contributes a zero endpoint.
kFL = np.sqrt(np.maximum(MU_L - En, 0.0) / a_x)
kFR = np.sqrt(np.maximum(MU_R - En, 0.0) / a_x)
kD = 0.5 * (kFL - kFR)
kF = 0.5 * (kFL + kFR)
vD_hbar = 2.0 * a_x * kD  # hbar*v_d in eV nm
pairs = [(n, m) for n in range(NS) for m in range(NS)]
pair_index = {p: i for i, p in enumerate(pairs)}


def occ(n: int, k: float, mu_l: float = MU_L, mu_r: float = MU_R) -> float:
    # Ideal ballistic two-reservoir injection at T=0.
    if k >= 0.0:
        return 1.0 if En[n] + a_x * k * k < mu_l else 0.0
    return 1.0 if En[n] + a_x * k * k < mu_r else 0.0


def intervals_for_difference(n: int, m: int, q: float):
    # f_n(k)=1 on [-kFR_n,kFL_n]; f_m(k+q)=1 on [-kFR_m-q,kFL_m-q].
    A = (-kFR[n], kFL[n])
    B = (-kFR[m] - q, kFL[m] - q)
    cuts = sorted(set(A + B))
    pieces = []
    for lo, hi in zip(cuts[:-1], cuts[1:]):
        mid = 0.5 * (lo + hi)
        fa = 1.0 if A[0] < mid < A[1] else 0.0
        fb = 1.0 if B[0] < mid < B[1] else 0.0
        if fa != fb:
            pieces.append((lo, hi, fa - fb))
    return pieces


def chi_adaptive(n: int, m: int, q: float, omega_e: float, eta: float,
                 mu_l: float = MU_L, mu_r: float = MU_R) -> complex:
    # Use interval endpoints derived from the reservoir occupations.  This
    # implementation uses adaptive quadrature on the original k variable.
    kfl = math.sqrt(max(mu_l - En[n], 0.0) / a_x)
    kfr = math.sqrt(max(mu_r - En[n], 0.0) / a_x)
    kflm = math.sqrt(max(mu_l - En[m], 0.0) / a_x)
    kfrm = math.sqrt(max(mu_r - En[m], 0.0) / a_x)
    A = (-kfr, kfl)
    B = (-kfrm - q, kflm - q)
    cuts = list(A + B)
    if abs(q) > 1e-15:
        k_res=(omega_e+En[n]-En[m]-a_x*q*q)/(2.0*a_x*q)
        if min(A[0],B[0]) < k_res < max(A[1],B[1]):
            cuts.append(k_res)
    cuts = sorted(set(cuts))
    re = 0.0
    im = 0.0
    for lo, hi in zip(cuts[:-1], cuts[1:]):
        mid = 0.5 * (lo + hi)
        fa = 1.0 if A[0] < mid < A[1] else 0.0
        fb = 1.0 if B[0] < mid < B[1] else 0.0
        coeff = fa - fb
        if coeff == 0.0:
            continue
        def f(k):
            den = omega_e + En[n] - En[m] + a_x * (k*k - (k+q)*(k+q)) + 1j*eta
            return coeff / den
        re += quad(lambda k: f(k).real, lo, hi, epsabs=2e-11, epsrel=2e-11, limit=300)[0]
        im += quad(lambda k: f(k).imag, lo, hi, epsabs=2e-11, epsrel=2e-11, limit=300)[0]
    return GS * (re + 1j*im) / (2.0*math.pi)



def chi_log(n: int, m: int, q: float, omega_e: float, eta: float,
            mu_l: float = MU_L, mu_r: float = MU_R) -> complex:
    """Exact piecewise integral of the 1D parabolic-band ballistic bubble."""
    kfl = math.sqrt(max(mu_l - En[n], 0.0) / a_x)
    kfr = math.sqrt(max(mu_r - En[n], 0.0) / a_x)
    kflm = math.sqrt(max(mu_l - En[m], 0.0) / a_x)
    kfrm = math.sqrt(max(mu_r - En[m], 0.0) / a_x)
    A = (-kfr, kfl)
    Bint = (-kfrm - q, kflm - q)
    cuts = sorted(set(A + Bint))
    C0 = omega_e + En[n] - En[m] - a_x*q*q + 1j*eta
    slope = 2.0*a_x*q
    total = 0.0 + 0.0j
    for lo, hi in zip(cuts[:-1], cuts[1:]):
        mid = 0.5*(lo+hi)
        fa = 1.0 if A[0] < mid < A[1] else 0.0
        fb = 1.0 if Bint[0] < mid < Bint[1] else 0.0
        coeff = fa-fb
        if coeff == 0.0:
            continue
        if abs(slope) < 1e-15:
            total += coeff*(hi-lo)/C0
        else:
            total += coeff/slope*np.log((C0-slope*lo)/(C0-slope*hi))
    return GS*total/(2.0*math.pi)

def chi_gauss(n: int, m: int, q: float, omega_e: float, eta: float,
              order: int = 256, mu_l: float = MU_L, mu_r: float = MU_R) -> complex:
    # Independent composite Gauss-Legendre integration over exact occupation intervals.
    kfl = math.sqrt(max(mu_l - En[n], 0.0) / a_x)
    kfr = math.sqrt(max(mu_r - En[n], 0.0) / a_x)
    kflm = math.sqrt(max(mu_l - En[m], 0.0) / a_x)
    kfrm = math.sqrt(max(mu_r - En[m], 0.0) / a_x)
    A = (-kfr, kfl)
    B = (-kfrm - q, kflm - q)
    cuts = list(A + B)
    if abs(q) > 1e-15:
        k_res=(omega_e+En[n]-En[m]-a_x*q*q)/(2.0*a_x*q)
        if min(A[0],B[0]) < k_res < max(A[1],B[1]):
            cuts.append(k_res)
    cuts = sorted(set(cuts))
    xg, wg = roots_legendre(order)
    total = 0.0 + 0.0j
    for lo, hi in zip(cuts[:-1], cuts[1:]):
        mid = 0.5*(lo+hi)
        fa = 1.0 if A[0] < mid < A[1] else 0.0
        fb = 1.0 if B[0] < mid < B[1] else 0.0
        coeff = fa - fb
        if coeff == 0.0:
            continue
        k = 0.5*(hi-lo)*xg + 0.5*(hi+lo)
        den = omega_e + En[n] - En[m] + a_x*(k*k-(k+q)*(k+q)) + 1j*eta
        total += coeff * 0.5*(hi-lo) * np.sum(wg/den)
    return GS * total/(2.0*math.pi)


def chi_relative_shift(n: int, m: int, q: float, omega_e: float, eta: float) -> complex:
    # Same integral after p=k-kD_n. This independently tests the exact identity.
    dn = kD[n] - kD[m]
    lo = -kF[n]
    hi = kF[n]
    cuts = [lo, hi, -kF[m]-q-dn, kF[m]-q-dn]
    if abs(q) > 1e-15:
        p_res=(omega_e-vD_hbar[n]*q+En[n]-En[m]-a_x*q*q)/(2.0*a_x*q)
        if min(lo,-kF[m]-q-dn) < p_res < max(hi,kF[m]-q-dn):
            cuts.append(p_res)
    cuts = sorted(set(cuts))
    xg, wg = roots_legendre(512)
    total = 0.0 + 0.0j
    for l, u in zip(cuts[:-1], cuts[1:]):
        mid = 0.5*(l+u)
        fa = 1.0 if lo < mid < hi else 0.0
        fb = 1.0 if (-kF[m]-q-dn) < mid < (kF[m]-q-dn) else 0.0
        coeff = fa-fb
        if coeff == 0.0:
            continue
        p = 0.5*(u-l)*xg + 0.5*(u+l)
        den = (omega_e - vD_hbar[n]*q + En[n]-En[m]
               + a_x*(p*p-(p+q)*(p+q)) + 1j*eta)
        total += coeff*0.5*(u-l)*np.sum(wg/den)
    return GS*total/(2.0*math.pi)



def chi_pairmean(n: int, m: int, q: float, omega_e: float, eta: float) -> complex:
    """Pair-mean-drift approximation, preserving each subband Fermi radius."""
    kdbar=0.5*(kD[n]+kD[m])
    vdbar_hbar=2.0*a_x*kdbar
    A=(-kF[n],kF[n])
    B=(-kF[m]-q,kF[m]-q)
    cuts=sorted(set(A+B))
    C0=omega_e-vdbar_hbar*q+En[n]-En[m]-a_x*q*q+1j*eta
    slope=2.0*a_x*q
    total=0.0+0.0j
    for lo,hi in zip(cuts[:-1],cuts[1:]):
        mid=0.5*(lo+hi)
        fa=1.0 if A[0]<mid<A[1] else 0.0
        fb=1.0 if B[0]<mid<B[1] else 0.0
        co=fa-fb
        if co==0.0: continue
        if abs(slope)<1e-15:
            total += co*(hi-lo)/C0
        else:
            total += co/slope*np.log((C0-slope*lo)/(C0-slope*hi))
    return GS*total/(2.0*math.pi)

def pi_pairmean(q: float, omega_e: float, eta: float) -> np.ndarray:
    out=np.zeros((len(pairs),len(pairs)),dtype=complex)
    for n,m in pairs:
        out[pair_index[(n,m)],pair_index[(m,n)]]=chi_pairmean(n,m,q,omega_e,eta)
    return out

def pi_matrix(q: float, omega_e: float, eta: float,
              mu_l: float = MU_L, mu_r: float = MU_R, method: str = "gauss") -> np.ndarray:
    Np = len(pairs)
    out = np.zeros((Np, Np), dtype=complex)
    for n in range(NS):
        for m in range(NS):
            if method == "adaptive":
                val = chi_adaptive(n,m,q,omega_e,eta,mu_l,mu_r)
            elif method == "log":
                val = chi_log(n,m,q,omega_e,eta,mu_l,mu_r)
            else:
                val = chi_gauss(n,m,q,omega_e,eta,512,mu_l,mu_r)
            out[pair_index[(n,m)], pair_index[(m,n)]] = val
    return out

# --- Gate stack DtN and 3D Coulomb projection ---
def dtn_y(layers, q):
    q = abs(float(q))
    if q == 0.0:
        return 1.0 / sum(t/eps for t,eps in layers)
    t, eps = layers[-1]
    y = eps*q/math.tanh(q*t)
    for t, eps in reversed(layers[:-1]):
        z = eps*q
        tau = math.tanh(q*t)
        y = (y + z*tau)/(1.0 + (y/z)*tau)
    return y


def gate_V(qx: float, layers, ky_order: int = 360, ky_max: float = 40.0,
           z_order: int = 96, y_order: int = 96) -> np.ndarray:
    # Transverse infinite-well states: common lateral ground mode, NS vertical modes.
    xz, wz0 = roots_legendre(z_order)
    z = 0.5*LZ*xz + 0.5*(Z0+Z1)
    wz = 0.5*LZ*wz0
    phi_z = np.array([math.sqrt(2.0/LZ)*np.sin(n*math.pi*(z-Z0)/LZ)
                      for n in range(1,NS+1)])
    rho = np.array([phi_z[n]*phi_z[m] for n,m in pairs])
    R = rho*wz[None,:]
    dz = np.abs(z[:,None]-z[None,:])

    xy, wy0 = roots_legendre(y_order)
    ycoord = 0.5*WY*(xy+1.0)
    wy = 0.5*WY*wy0
    phi_y_sq = 2.0/WY*np.sin(math.pi*ycoord/WY)**2

    xk, wk0 = roots_legendre(ky_order)
    ky = 0.5*ky_max*(xk+1.0)
    wk = 0.5*ky_max*wk0
    phase = np.exp(1j*np.outer(ky, ycoord))
    Fy = phase @ (wy*phi_y_sq)
    absFy2 = np.abs(Fy)**2

    pref = E_CHARGE**2/(2.0*EPS0*GATE["epsilon_r_semiconductor"])/(EVJ*1e-9)
    V = np.zeros((len(pairs),len(pairs)),dtype=float)
    for ik, kval in enumerate(ky):
        kap = math.sqrt(qx*qx + kval*kval)
        ygate = dtn_y(layers, kap)
        rr = (GATE["epsilon_r_semiconductor"]*kap - ygate)/(GATE["epsilon_r_semiconductor"]*kap + ygate)
        direct = np.exp(-kap*dz)
        A = R @ direct @ R.T
        b = R @ np.exp(kap*z)
        M = A + rr*np.outer(b,b)
        V += wk[ik]*absFy2[ik]/(math.pi*kap)*M
    V *= pref
    return 0.5*(V+V.T)


def rpa_matrix(V: np.ndarray, Pi: np.ndarray) -> tuple[np.ndarray,np.ndarray]:
    D = np.eye(len(pairs),dtype=complex) - V @ Pi
    W = np.linalg.solve(D, V.astype(complex))
    return D,W

# --- Main calculations ---
q = Q0
eta = ETA0
Pi = pi_matrix(q,OMEGA0,eta,method="gauss")
Pi_ad = pi_matrix(q,OMEGA0,eta,method="adaptive")
Pi_log = pi_matrix(q,OMEGA0,eta,method="log")
Pi_eq = pi_matrix(q,OMEGA0,eta,mu_l=0.5*(MU_L+MU_R),mu_r=0.5*(MU_L+MU_R),method="gauss")
Pi_eq_ad = pi_matrix(q,OMEGA0,eta,mu_l=0.5*(MU_L+MU_R),mu_r=0.5*(MU_L+MU_R),method="adaptive")
Pi_rel = np.zeros_like(Pi)
for n,m in pairs:
    Pi_rel[pair_index[(n,m)],pair_index[(m,n)]] = chi_relative_shift(n,m,q,OMEGA0,eta)

# Exact transformation residual and independent quadrature residual.
rel_err = float(np.max(np.abs(Pi-Pi_rel)))
quad_err = float(np.max(np.abs(Pi-Pi_ad)))
log_err = float(np.max(np.abs(Pi-Pi_log)))
eq_err = float(np.max(np.abs(Pi_eq-Pi_eq_ad)))

# Intraband Doppler checks against a symmetric Fermi sea with the exact
# shifted-sea radius kF_n.  Its effective chemical potential is subband-specific:
# mu_eff,n = E_n + a_x*kF_n^2, not the arithmetic mean of reservoir mu's.
def chi_symmetric_kf(n, qv, omega_e, eta_e, kf_n, order=256):
    cuts = [-kf_n, kf_n, -kf_n-qv, kf_n-qv]
    if abs(qv) > 1e-15:
        k_res=(omega_e-a_x*qv*qv)/(2.0*a_x*qv)
        if min(-kf_n,-kf_n-qv) < k_res < max(kf_n,kf_n-qv):
            cuts.append(k_res)
    cuts = sorted(set(cuts))
    xg, wg = roots_legendre(order)
    total = 0.0 + 0.0j
    for lo, hi in zip(cuts[:-1], cuts[1:]):
        mid = 0.5*(lo+hi)
        fa = 1.0 if -kf_n < mid < kf_n else 0.0
        fb = 1.0 if -kf_n-qv < mid < kf_n-qv else 0.0
        co = fa-fb
        if co == 0.0:
            continue
        kk = 0.5*(hi-lo)*xg + 0.5*(hi+lo)
        den = omega_e + a_x*(kk*kk-(kk+qv)*(kk+qv)) + 1j*eta_e
        total += co*0.5*(hi-lo)*np.sum(wg/den)
    return GS*total/(2.0*math.pi)

intra_doppler = []
for n in range(NS):
    shifted = chi_symmetric_kf(n,q,OMEGA0-vD_hbar[n]*q,eta,kF[n])
    val = Pi[pair_index[(n,n)],pair_index[(n,n)]]
    intra_doppler.append(float(abs(val-shifted)/max(abs(val),1e-30)))

# Longitudinal Ward identity for each subband transition.  The current vertex
# is hbar*v_avg = 2*a_x*(k+q/2), so (Omega+i*eta) chi = q*chi_(hbar v).
ward_residuals = []
for n,m in pairs:
    A=(-kFR[n],kFL[n]); B=(-kFR[m]-q,kFL[m]-q)
    cuts=list(A+B)
    if abs(q)>1e-15:
        k_res=(OMEGA0+En[n]-En[m]-a_x*q*q)/(2.0*a_x*q)
        if min(A[0],B[0])<k_res<max(A[1],B[1]): cuts.append(k_res)
    cuts=sorted(set(cuts)); xg,wg=roots_legendre(512); jtot=0j
    for lo,hi in zip(cuts[:-1],cuts[1:]):
        mid=.5*(lo+hi)
        fa=1.0 if A[0]<mid<A[1] else 0.0
        fb=1.0 if B[0]<mid<B[1] else 0.0
        co=fa-fb
        if co==0: continue
        kk=.5*(hi-lo)*xg+.5*(hi+lo)
        den=OMEGA0+En[n]-En[m]+a_x*(kk*kk-(kk+q)*(kk+q))+1j*eta
        hbar_v=2.0*a_x*(kk+0.5*q)
        jtot += co*.5*(hi-lo)*np.sum(wg*hbar_v/den)
    jtot *= GS/(2.0*math.pi)
    chi=Pi[pair_index[(n,m)],pair_index[(m,n)]]
    equal_time = GS*(kF[n]-kF[m])/math.pi
    ward_residuals.append(float(abs((OMEGA0+En[n]-En[m]+1j*eta)*chi-q*jtot-equal_time)))

# Bias reversal: reverse reservoirs and q -> -q.
Pi_rev = pi_matrix(-q,OMEGA0,eta,mu_l=MU_R,mu_r=MU_L,method="gauss")
bias_rev_err = float(np.max(np.abs(Pi-Pi_rev)))

# Subband drift table and exact-vs-pair-mean-drift diagnostic.
mean_drift_errors = {}
for n,m in pairs:
    if n == m:
        continue
    # Approximation: replace both participating drift momenta by their pair
    # average, preserving each centered Fermi radius.  In p=k-kd_bar coordinates
    # the two occupation intervals are centered at 0 and -q.
    kdbar = 0.5*(kD[n]+kD[m])
    vdbar_hbar = 2.0*a_x*kdbar
    cuts = sorted(set([-kF[n],kF[n],-kF[m]-q,kF[m]-q]))
    xg,wg=roots_legendre(256); total=0j
    for lo,hi in zip(cuts[:-1],cuts[1:]):
        mid=.5*(lo+hi)
        fa=1.0 if -kF[n]<mid<kF[n] else 0.0
        fb=1.0 if -kF[m]-q<mid<kF[m]-q else 0.0
        co=fa-fb
        if co==0: continue
        p=.5*(hi-lo)*xg+.5*(hi+lo)
        den=OMEGA0-vdbar_hbar*q+En[n]-En[m]+a_x*(p*p-(p+q)*(p+q))+1j*eta
        total += co*.5*(hi-lo)*np.sum(wg/den)
    approx=GS*total/(2*math.pi)
    exact=Pi[pair_index[(n,m)],pair_index[(m,n)]]
    mean_drift_errors[f"{n+1}->{m+1}"]=float(abs(approx-exact)/max(abs(exact),1e-30))

# Gate projected interaction matrices for the two equal-EOT stacks.
Vs={}
Vconv={}
for name,layers in GATE["stacks"].items():
    V=gate_V(q,layers)
    Vs[name]=V
    Vlo=gate_V(q,layers,ky_order=240,ky_max=30.0,z_order=80,y_order=80)
    Vconv[name]=float(np.linalg.norm(V-Vlo)/np.linalg.norm(V))

# RPA real-axis diagnostics.  The minimum singular value and spectral peaks
# locate real-frequency response features; no complex-pole claim is made.
energies=np.linspace(float(NUM.get("rpa_energy_range_eV",[0.125,0.19])[0]),
                     float(NUM.get("rpa_energy_range_eV",[0.125,0.19])[1]),
                     int(NUM.get("rpa_scan_points",261)))
mode_results={}
eta_values=[float(x) for x in NUM["eta_scan_eV"]]
# Transverse dipole probe vector in the ordered pair-density basis.
xz,wz0=roots_legendre(160)
zprobe=0.5*LZ*xz+0.5*(Z0+Z1)
wprobe=0.5*LZ*wz0
phiprobe=np.array([math.sqrt(2.0/LZ)*np.sin(n*math.pi*(zprobe-Z0)/LZ)
                   for n in range(1,NS+1)])
zc=0.5*(Z0+Z1)
dipole=np.array([np.sum(wprobe*phiprobe[n]*(zprobe-zc)*phiprobe[m])
                 for n,m in pairs])

def dielectric_smin(om, V, eta_scan, mul, mur):
    pim=pi_matrix(q,float(om),eta_scan,mu_l=mul,mu_r=mur,method="log")
    D=np.eye(len(pairs),dtype=complex)-V@pim
    return float(np.linalg.svd(D,compute_uv=False)[-1]), pim, D

for name,V in Vs.items():
    state_results={}
    for state,(mul,mur) in {"finite_bias":(MU_L,MU_R),
                            "equilibrium":(0.5*(MU_L+MU_R),0.5*(MU_L+MU_R))}.items():
        eta_results=[]
        for eta_scan in eta_values:
            smin=[]; charge_loss=[]
            for om in energies:
                sv,pim,D=dielectric_smin(om,V,eta_scan,mul,mur)
                smin.append(sv)
                W=np.linalg.solve(D,V.astype(complex))
                charge_loss.append(float(-np.imag(np.trace(W))))
            smin=np.array(smin); charge_loss=np.array(charge_loss)
            i_s=int(np.argmin(smin)); i_c=int(np.argmax(charge_loss))
            lo=max(float(energies[0]),float(energies[i_s]-0.0015))
            hi=min(float(energies[-1]),float(energies[i_s]+0.0015))
            opt=minimize_scalar(lambda om: dielectric_smin(om,V,eta_scan,mul,mur)[0],
                                bounds=(lo,hi),method="bounded",options={"xatol":1e-11})
            sref,pref,Dref=dielectric_smin(opt.x,V,eta_scan,mul,mur)
            U,S,Vh=np.linalg.svd(Dref)
            vec=Vh.conj().T[:,-1]
            diag_ids=[pair_index[(n,n)] for n in range(NS)]
            off_ids=[i for i,pair in enumerate(pairs) if pair[0]!=pair[1]]
            diag_norm=float(np.linalg.norm(vec[diag_ids]))
            off_norm=float(np.linalg.norm(vec[off_ids]))
            eta_results.append({
                "eta_eV":eta_scan,
                "min_singular_value":float(sref),
                "min_singular_value_energy_eV":float(opt.x),
                "coarse_grid_min_energy_eV":float(energies[i_s]),
                "max_trace_loss":float(charge_loss[i_c]),
                "max_trace_loss_energy_eV":float(energies[i_c]),
                "charge_mode_vector_diagonal_norm":diag_norm,
                "charge_mode_vector_offdiagonal_norm":off_norm,
                "frequency_scan_points":len(energies)
            })
        # Linear extrapolation in eta^2 of the min-singular-value feature energy.
        xx=np.array([x["eta_eV"]**2 for x in eta_results])
        yy=np.array([x["min_singular_value_energy_eV"] for x in eta_results])
        slope,intercept=np.polyfit(xx,yy,1)
        state_results[state]={"eta_scan":eta_results,
                              "min_singular_energy_eta0_eV":float(intercept)}
    mode_results[name]=state_results

# Dipole spectra are scanned over a wider energy interval than the charge-mode
# window.  The maximum is a response feature, not automatically a dielectric pole.
dipole_scan=np.linspace(0.02,0.45,301)
dipole_results={}
for name,V in Vs.items():
    by_state={}
    for state,(mul,mur) in {"finite_bias":(MU_L,MU_R),
                            "equilibrium":(0.5*(MU_L+MU_R),0.5*(MU_L+MU_R))}.items():
        vals=[]
        for om in dipole_scan:
            pim=pi_matrix(q,float(om),ETA0,mu_l=mul,mu_r=mur,method="log")
            chi_rpa=np.linalg.solve(np.eye(len(pairs),dtype=complex)-pim@V,pim)
            vals.append(float(-np.imag(np.vdot(dipole,chi_rpa@dipole))))
        vals=np.array(vals); ix=int(np.argmax(vals))
        by_state[state]={"peak_energy_eV":float(dipole_scan[ix]),
                         "peak_absorption":float(vals[ix]),
                         "scan_points":len(dipole_scan)}
    dipole_results[name]=by_state

# Remove off-diagonal polarization channels and refine the real-axis feature
# with bounded minimization.  This quantifies the inter-subband contribution to
# the longitudinal charge-mode feature at eta=ETA0.
offdiag_effects={}
for name,V in Vs.items():
    vals={}
    for state,(mul,mur) in {"finite_bias":(MU_L,MU_R),
                            "equilibrium":(0.5*(MU_L+MU_R),0.5*(MU_L+MU_R))}.items():
        sfull=[]
        for om in energies:
            pim=pi_matrix(q,float(om),ETA0,mu_l=mul,mu_r=mur,method="log")
            Dfull=np.eye(len(pairs),dtype=complex)-V@pim
            sfull.append(float(np.linalg.svd(Dfull,compute_uv=False)[-1]))
        ef0=float(energies[int(np.argmin(sfull))])
        def diag_smin(om):
            pim=pi_matrix(q,float(om),ETA0,mu_l=mul,mu_r=mur,method="log")
            Pdiag=np.zeros_like(pim)
            for n in range(NS):
                ix=pair_index[(n,n)]
                Pdiag[ix,ix]=pim[ix,ix]
            Ddiag=np.eye(len(pairs),dtype=complex)-V@Pdiag
            return float(np.linalg.svd(Ddiag,compute_uv=False)[-1])
        def full_smin(om):
            pim=pi_matrix(q,float(om),ETA0,mu_l=mul,mu_r=mur,method="log")
            Dfull=np.eye(len(pairs),dtype=complex)-V@pim
            return float(np.linalg.svd(Dfull,compute_uv=False)[-1])
        lo=max(float(energies[0]),ef0-0.002)
        hi=min(float(energies[-1]),ef0+0.002)
        ef=minimize_scalar(full_smin,bounds=(lo,hi),method="bounded",options={"xatol":1e-11})
        ed=minimize_scalar(diag_smin,bounds=(lo,hi),method="bounded",options={"xatol":1e-11})
        vals[state]={"full_feature_eV":float(ef.x),
                     "intraband_only_feature_eV":float(ed.x),
                     "shift_eV":float(ed.x-ef.x),
                     "full_min_singular_value":float(ef.fun),
                     "intraband_only_min_singular_value":float(ed.fun)}
    offdiag_effects[name]=vals

# Hermiticity/PSD and gate-stack difference.
Vmetrics={}
for name,V in Vs.items():
    eig=np.linalg.eigvalsh(V)
    Vmetrics[name]={"min_eigenvalue_eV_nm":float(eig.min()),
                    "max_eigenvalue_eV_nm":float(eig.max()),
                    "symmetry_residual":float(np.max(np.abs(V-V.T))),
                    "quadrature_relative_change":Vconv[name]}
Vdiff=float(np.linalg.norm(Vs["A"]-Vs["B"])/np.linalg.norm(Vs["A"]))
Vcut_convergence={}
for name,layers in GATE["stacks"].items():
    V20=gate_V(q,layers,ky_order=360,ky_max=20.0,z_order=96,y_order=96)
    V30=gate_V(q,layers,ky_order=360,ky_max=30.0,z_order=96,y_order=96)
    V40=Vs[name]
    Vcut_convergence[name]={
        "relative_20_to_30":float(np.linalg.norm(V30-V20)/np.linalg.norm(V30)),
        "relative_30_to_40":float(np.linalg.norm(V40-V30)/np.linalg.norm(V40)),
        "relative_20_to_40":float(np.linalg.norm(V40-V20)/np.linalg.norm(V40))
    }

# Compare exact pair-dependent drift with the pair-mean-drift approximation in
# the transverse dipole response, where inter-subband channels are directly probed.
pairmean_dipole_results={}
for name,V in Vs.items():
    ex_vals=[]; av_vals=[]
    for om in dipole_scan:
        pex=pi_matrix(q,float(om),ETA0,method="log")
        pav=pi_pairmean(q,float(om),ETA0)
        chiex=np.linalg.solve(np.eye(len(pairs),dtype=complex)-pex@V,pex)
        chiav=np.linalg.solve(np.eye(len(pairs),dtype=complex)-pav@V,pav)
        ex_vals.append(np.vdot(dipole,chiex@dipole))
        av_vals.append(np.vdot(dipole,chiav@dipole))
    ex_vals=np.asarray(ex_vals); av_vals=np.asarray(av_vals)
    ex_loss=-np.imag(ex_vals); av_loss=-np.imag(av_vals)
    ie=int(np.argmax(ex_loss)); ia=int(np.argmax(av_loss))
    fixed={}
    for om in (0.21,0.25):
        pex=pi_matrix(q,om,ETA0,method="log")
        pav=pi_pairmean(q,om,ETA0)
        chiex=np.linalg.solve(np.eye(len(pairs),dtype=complex)-pex@V,pex)
        chiav=np.linalg.solve(np.eye(len(pairs),dtype=complex)-pav@V,pav)
        rex=np.vdot(dipole,chiex@dipole); rav=np.vdot(dipole,chiav@dipole)
        fixed[str(om)]={"exact_real":float(rex.real),"exact_imag":float(rex.imag),
                        "pairmean_real":float(rav.real),"pairmean_imag":float(rav.imag),
                        "relative_complex_difference":float(abs(rex-rav)/max(abs(rex),1e-30))}
    pairmean_dipole_results[name]={
        "exact_peak_energy_eV":float(dipole_scan[ie]),
        "pairmean_peak_energy_eV":float(dipole_scan[ia]),
        "exact_peak_absorption":float(ex_loss[ie]),
        "pairmean_peak_absorption":float(av_loss[ia]),
        "fixed_frequency_comparison":fixed
    }

out={
 "model":{
  "a_x_eV_nm2":a_x,"subband_edges_eV":En.tolist(),"kF_left_nm_inv":kFL.tolist(),
  "kF_right_nm_inv":kFR.tolist(),"k_drift_nm_inv":kD.tolist(),
  "hbar_v_drift_eV_nm":vD_hbar.tolist(),"pairs_1based":[[n+1,m+1] for n,m in pairs],
  "q_nm_inv":q,"omega_eV":OMEGA0,"eta_eV":eta,
  "mu_left_eV":MU_L,"mu_right_eV":MU_R
 },
 "polarization_checks":{
  "relative_drift_transform_max_abs":rel_err,
  "adaptive_vs_gauss_max_abs":quad_err,
  "analytic_log_vs_gauss_max_abs":log_err,
  "equilibrium_adaptive_vs_gauss_max_abs":eq_err,
  "intraband_doppler_relative_errors":intra_doppler,
  "ward_identity_max_abs":max(ward_residuals),
  "bias_reversal_max_abs":bias_rev_err,
  "pair_mean_drift_relative_errors":mean_drift_errors
 },
 "gate_interaction":{
  "V_metrics":Vmetrics,"A_vs_B_relative_frobenius_difference":Vdiff,
  "cutoff_convergence":Vcut_convergence,
  "matrices_eV_nm":{"A":Vs["A"].tolist(),"B":Vs["B"].tolist()}
 },
 "polarization_matrices_complex":{
  "finite_bias_gauss":[[[float(z.real),float(z.imag)] for z in row] for row in Pi],
  "equilibrium_gauss":[[[float(z.real),float(z.imag)] for z in row] for row in Pi_eq],
  "finite_bias_analytic_log":[[[float(z.real),float(z.imag)] for z in row] for row in Pi_log],
  "finite_bias_relative_transform":[[[float(z.real),float(z.imag)] for z in row] for row in Pi_rel]
 },
 "dipole_vector_nm":{"%d%d"%(n+1,m+1):float(dipole[pair_index[(n,m)]]) for n,m in pairs},
 "rpa_real_axis_diagnostics":mode_results,
 "dipole_response":dipole_results,
 "pair_mean_drift_dipole_comparison":pairmean_dipole_results,
 "offdiagonal_polarization_effect":offdiag_effects,
 "scope":"Illustrative ballistic, zero-temperature, three-subband rectangular channel; no self-consistent Poisson solution; real-axis RPA diagnostics only."
}
(OUTDIR/"output.json").write_text(json.dumps(out,indent=2)+"\n")

# Native matrix output for subsequent plots/reanalysis.
np.savez_compressed(OUTDIR/"native_matrices.npz",Pi=Pi,Pi_equilibrium=Pi_eq,
                    Pi_adaptive=Pi_ad,Pi_analytic_log=Pi_log,Pi_relative_transform=Pi_rel,
                    V_A=Vs["A"],V_B=Vs["B"],energy_scan_eV=energies)

print(json.dumps({k:v for k,v in out.items() if k!="gate_interaction" or k!="matrices_eV_nm"},indent=2))
