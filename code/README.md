# Code and computational validation

Store scripts, notebooks, environment lockfiles, and test fixtures used for reproducible comparisons or validation. For each computational result, record the source commit, input hashes, software versions, hardware, numerical parameters, native outputs, convergence/error analysis, and independent checks. Separate scientific source code from plotting/presentation code where appropriate.

## CASE-001

The symbolic Euler–Lagrange check is in case001/check_om_euler_lagrange.py. It requires Python 3.13-compatible SymPy 1.14.0 and can be run from the repository root with:

    python code/case001/check_om_euler_lagrange.py

The script uses exact symbolic algebra and assertions; it does not perform a stochastic simulation. Its native output is archived in data/CASE-001_symbolic_check_output.txt, and the environment/source hash are recorded in provenance/CASE-001_validation.md.
