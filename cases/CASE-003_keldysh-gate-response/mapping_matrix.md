# CASE-003 — Theory Mapping Matrix

## 1. Source and target theories

| Element | Source: non-equilibrium QFT | Target: semiconductor channel |
|---|---|---|
| State variables | Fermionic fields on a closed time contour | Confined electron subband fields |
| Dynamics | Contour-ordered action and Dyson equations | Ballistic channel Hamiltonian plus reservoir coupling |
| Statistical information | \(G^<\), \(G^>\), Keldysh component | Left/right reservoir occupations |
| Response | Retarded density polarization | Dynamic channel charge response |
| Interaction | Density-density interaction | Gate-screened Coulomb matrix \(V(q)\) |
| Approximation | RPA bubble resummation | Collective charge screening and poles |
| Boundary data | Boundary conditions in the field theory | Multilayer gate-stack DtN response |

## 2. Typed relation

The transfer has three components:

1. **Quantum-field representation:** the channel electrons are described by a fermionic Keldysh action. This retains quantum propagation and non-equilibrium occupation information.
2. **Mathematical-method transfer:** the electrostatic gate stack is represented by a DtN operator and a Robin Green function. This does not assign quantum dynamics to the dielectric stack.
3. **Controlled approximation:** the Coulomb response is treated at RPA level. The result is an approximation to the interacting electron response, not an exact identity of the interacting many-body theory.

## 3. Preserved structures

The intended construction preserves:

- retarded causality and analytic structure;
- the reservoir-resolved occupation encoded in \(G^<\);
- subband density-vertex structure;
- the electrostatic boundary condition encoded by \(Y(q)\);
- charge continuity when the approximation and vertices satisfy the corresponding Ward identity.

## 4. Structures requiring separate treatment

- Equilibrium fluctuation-dissipation relations do not apply unchanged at finite bias.
- A one-port grounded-gate DtN response is not the full two-port gate-to-channel voltage transfer matrix.
- The planar image Green function does not represent a finite-width GAA cross-section.
- RPA does not include vertex corrections or inelastic scattering.
- The ballistic pilot does not predict phonon- or defect-limited mobility.

## 5. Transfer statement

> We map the non-equilibrium Keldysh density-response formalism to a ballistic, subband-resolved semiconductor channel. The multilayer gate stack enters through a separately derived electrostatic Green kernel. Under the stated planar, ballistic, and RPA assumptions, the finite-bias Keldysh polarization determines the screened interaction and collective charge-mode condition. The transfer is validated by recovery of the equilibrium Lindhard response, the static compressibility limit, and charge-conservation checks.

## 6. Evidence status

| Claim | Status |
|---|---|
| Planar DtN-to-Robin Green-function mapping | Analytically derived and boundary checked |
| Gate-screened subband interaction matrix | Defined; numerical subband projection pending |
| Open-system Keldysh Green functions | Standard formalism; model implementation pending |
| Finite-bias polarization matrix | Derived as target expression; evaluation pending |
| Equilibrium Lindhard reduction | Required verification; not yet executed |
| RPA collective modes | Research target; not yet computed |
| Novelty of the combined finite-bias geometry-dependent result | Open pending full prior-art review |
