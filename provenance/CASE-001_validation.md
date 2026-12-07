# CASE-001 Symbolic Validation Record

- Date: 2026-12-07
- Purpose: verify the Euler–Lagrange equations for the residual-square and Onsager–Machlup functionals.
- Source: code/case001/check_om_euler_lagrange.py
- Input data: none; this is a symbolic derivation.
- Command: python code/case001/check_om_euler_lagrange.py

## Environment

- OS/kernel: Linux 6.18.64, x86_64
- CPU: AMD EPYC 9V74 80-Core Processor
- Reported memory: 6,090,644 kB total; 4,921,964 kB available at inspection
- Python: 3.13.5
- SymPy: 1.14.0
- GPU: not used
- Arithmetic: exact symbolic algebra; no floating-point numerical integration.

## Source provenance

SHA-256 of the script executed in the ChatGPT Linux container:

3a27a633e9491583a11e3497686b2f86ca0292307ba0cd0c2386be146dfe24c5

- Native-output SHA-256: 77c3e94518b864cfb2a433763635dc94f13af03a793af9813b8d0461f604b10d

## Native output

    PASS: general Euler-Lagrange identities verified
    PASS: b(x)=-x^3 gives distinct energy and OM equations
    Energy EL:  -3*x(t)**5 + Derivative(x(t), (t, 2))
    OM EL:      3*sigma**2*x(t) - 3*x(t)**5 + Derivative(x(t), (t, 2))
    PASS: affine drift adds only a path-independent constant on fixed [0,T]
    OM correction for b(x)=a*x+c:  T*a/2

## Validation scope

The script verifies:
1. the general Euler–Lagrange identity for the residual-square functional;
2. the additional divergence contribution in the Onsager–Machlup functional;
3. the distinct equations for the nonlinear drift b(x) = -x^3;
4. the path-independent correction for affine drift on a fixed interval.

This is symbolic verification of the displayed variational equations. It is not a stochastic simulation, a numerical convergence study, or an empirical validation of a path posterior.
