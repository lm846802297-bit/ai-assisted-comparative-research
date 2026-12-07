# CASE-003 — Prior-Art Review and Novelty Boundary

**Review date:** 2026-12-08  
**Status:** Focused scoping review. Not a systematic review and not a novelty certification.

## 1. Closest direct overlap: structure-aware GAA Coulomb screening

**Ghosh, K. & Obradovic, B. (2026).** “Large-Scale Acceleration of Structure-Aware Coulomb Kernels and Lindhard Screening for Gate-All-Around Transistors.” arXiv:2612.02726, submitted 1 December 2026, revised 3 December 2026.  
https://arxiv.org/abs/2612.02726

The paper develops:
- a geometry- and dielectric-aware Coulomb kernel for GAA nanowires;
- subband-pair density projections;
- equilibrium Lindhard polarization and RPA screening;
- a generalized electrostatic eigenbasis and low-rank Woodbury solve;
- an interface-impurity-scattering application.

The paper states that its modal projectors and bare Coulomb kernel are frequency independent and that dynamic screening enters through \(\chi^0(q,\omega)\). Its demonstrated transport application uses static perturbations.

The paper's main-text Lindhard expression already contains finite frequency \(\omega\), and Appendix A develops a \(k\)-resolved transition basis for \(k\)-dependent transverse states. Both constructions use equilibrium Fermi occupations \(f(E)\). Thus a frequency-dependent equilibrium Lindhard calculation, or merely retaining \(k\)-resolved transition densities, is also outside the novelty claim.


**Consequence:** this project will not claim novelty for a structure-aware Coulomb kernel, subband-pair RPA, equilibrium Lindhard screening, or a straightforward frequency-dependent equilibrium Lindhard extension.

## 2. Established Keldysh/NEGF transport in GAA devices

**Quantum Transport in a Silicon Nanowire FET Transistor: Hot Electrons and Local Power Dissipation** (2020), *Materials* 13, 3326.  
https://doi.org/10.3390/ma13153326

This work uses Keldysh/NEGF for GAA silicon nanowire transport and couples the electron calculation to electrostatics and thermal modelling. It includes phonon self-energies and electrothermal effects.

**Consequence:** Keldysh/NEGF application to GAA transport is established. The present pilot is not a claim to introduce NEGF into GAA devices.

**Quantum transport through a constriction in nanosheet gate-all-around transistors** (2025), *Communications Engineering*.  
https://www.nature.com/articles/s44172-025-00435-0

This work uses NEGF and mode-space methods for nanosheet GAA transport, including phonon-scattering self-energies.

**Consequence:** subband/mode-space NEGF transport and phonon self-energies in nanosheet GAA systems are established.

## 3. High-frequency and capacitance-related GAA work

**Shen, Q. et al. (2026).** “Parasitics-Aware Quantum Transport Simulation of Stacked Si Nanosheet LGAA-nFETs for Sub-2 nm Node RF Applications.” *Micromachines* 17(2), 240.  
https://doi.org/10.3390/mi17020240

This work combines NEGF quantum transport with parasitic resistance/capacitance modelling and RF figures of merit for stacked nanosheet LGAA devices.

**Consequence:** a generic claim to calculate high-frequency GAA response or combine NEGF with parasitic capacitance is not novel.

**Donetti, L. et al. (2025).** “On the Capacitance of Nanosheet Transistors.” *IEEE Transactions on Electron Devices* 72(6), 2827–2834.  
https://doi.org/10.1109/TED.2025.3559482

This work shows that planar EOT/capacitance formulas require geometric correction for nonplanar nanosheet devices.

**Consequence:** the finite-cross-section electrostatics and limitations of planar EOT are established research topics.

## 4. Established non-equilibrium Keldysh field theory

**Nonequilibrium functional bosonization of quantum wire networks** (2012), *Annals of Physics* 327, 2794–2852.  
https://doi.org/10.1016/j.aop.2012.06.004

This work develops a Keldysh-action framework for non-equilibrium quantum-wire networks.

**Nonequilibrium diagram technique and its application to study quantum electron transport in nanoelectronic devices** (2022), *Micro and Nanostructures* 168, 207284.  
https://doi.org/10.1016/j.micrna.2022.207284

This review discusses Keldysh-space polarization operators, RPA, Hedin equations, and NEGF transport.

**Consequence:** the Keldysh polarization bubble and non-equilibrium RPA are established methods.

## 5. Provisional candidate gap

The candidate question is narrower than any of the generic methods above:

**For a ballistic multi-subband semiconductor channel at finite source-drain bias, how does the reservoir-resolved non-equilibrium \(G^<\) modify the retarded density-polarization matrix when the subband interaction matrix is generated from a specified multilayer-gate DtN boundary kernel?**

The intended outputs are:
1. a finite-bias, mode-resolved \(\Pi^R_{pp'}(q,\omega;V_b)\);
2. the resulting non-equilibrium RPA screened interaction;
3. the bias-dependent collective charge-mode poles;
4. a controlled comparison between equal-EOT stacks with identical \(q=0\) response but different finite-\(q\) boundary kernels.

This combination is a candidate research direction. Its novelty remains open until the review is expanded to include full-text work on non-equilibrium polarization, finite-bias plasmons in gated quantum wires, dynamic quantum capacitance, and mode-resolved Keldysh-RPA calculations in semiconductor nanostructures.

## 6. Claims excluded from the project

- “First Keldysh/NEGF treatment of GAA transistors.”
- “First structure-aware Coulomb kernel for GAA devices.”
- “First equilibrium dynamic Lindhard screening calculation.”
- “First RPA treatment of quantum capacitance.”
- “First high-frequency quantum transport model for nanosheet transistors.”

Any eventual novelty statement must be limited to the specific finite-bias response result that is derived and independently verified.
