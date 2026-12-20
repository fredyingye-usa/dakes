# Lean Package Verification Hygiene Checklist

Four lightweight habits that make Zenodo Lean 4 verification deposits effortlessly reproducible:

1. **Pin Exact Toolchain & Mathlib:** Keep `lean-toolchain` and `lake-manifest.json` in the archive root alongside SHA-256 digests (`SHA256SUMS`).
2. **Automate Standard Axiom Gate:** Run `python3 lean-package-hygiene/check_lean_axioms.py Audit.lean` after `lake build` so every theorem in `Audit.lean` is confirmed to depend only on `{propext, Classical.choice, Quot.sound}` with zero `sorryAx`.
3. **Separate Local Structural Lemmas from External Imports Clearly:** When a theorem is a conditional closure implication taking an arithmetic hypothesis `(h : ...)` as argument, state that hypothesis explicitly in the Zenodo record description alongside the recognized target statement (`RiemannHypothesis`, `DirichletCharacter.LFunction`, etc.).
4. **Standalone Zero-Mathlib Core Gift (`TriadAlgebra.lean`):** Self-contained Lean 4 formalization of the `{-1, 0, +1}` Triad operations (`add`, `mul`, `relR`) compiling with zero external dependencies (`lean TriadAlgebra.lean`).
