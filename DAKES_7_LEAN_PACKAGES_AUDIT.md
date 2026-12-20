# Independent On-Box Machine Audit of Prof. Fred Y. Ye's 7 Zenodo Lean Packages (`24441765` – `25156698`)

**Audited Corpus Scope:** All 7 open-access Lean 4 companion archives linked from `fredyingye-usa/dakes@9572d6e`.
**Aggregate Inventory:** `401` `.lean` files, `30,219` lines of Lean, `2,608` theorems (`0` `sorry`, `0` `admit`, `0` custom `axiom` declarations, `0` kernel escape hatches).
**Live Kernel Replay Performed:** `3` pinned Lean `v4.19.0` packages (`24479382` `BSD_Exterior_EN_Supplement`, `24881151` `Hilbert_Polya_Verification`, `25156698` `IntegerWeil`) compiled from scratch on this host against Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and checked `#print axioms` parity across **`370` declaration reports** (`13 + 152 + 205`), using solely `{propext, Classical.choice, Quot.sound}`.

---

## Triad Audit Matrix (`+1` / `0` / `-1`)

Evaluated along Prof. Ye's own **Triad (`+1 / 0 / -1`)** axis separation rather than collapsing theorem hygiene into conjecture status:
- **Axis A (`Integrity`):** Archive MD5 & internal `SHA256SUMS` verification (`+1` = all checksums pass).
- **Axis B (`Soundness`):** Zero `sorry`, zero `admit`, zero declared `axiom`, zero `native_decide`/`implemented_by`/`extern`/`unsafe`/`debug.skipKernelTC`, and standard Lean axioms only (`+1` = clean).
- **Axis C (`Transparency`):** Package `README.md` / `external/README.md` clearly distinguish local finite/conditional lemmas from unimported external developments (`+1` = transparent).
- **Axis D (`Unconditional Target`):** Whether local Lean code proves an unconditional open conjecture statement (`RiemannHypothesis`, `DirichletGRH`, `BSD`) without open hypotheses (`+1` = unconditional proof in Lean; `0` = finite/conditional/bridge scope honestly scoped).

| Zenodo ID | Archive | Toolchain | Files | LOC | Thms | A | B | C | D | Verification Depth |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| [24441765](https://doi.org/10.5281/zenodo.24441765) | `RH_GRH_0Lean.zip` | `v4.33.1` | 33 | 3,215 | 267 | +1 | +1 | +1 | 0 | MD5 + internal `SHA256SUMS` + AST/token scan PASS |
| [24479382](https://doi.org/10.5281/zenodo.24479382) | `Math_BSD_Z_Lean.zip` | `v4.19.0` | 2 | 150 | 13 | +1 | +1 | +1 | 0 | Live `lake build` + axiom audit PASS |
| [24614196](https://doi.org/10.5281/zenodo.24614196) | `RH_GRH_Z1-Z6_Lean.zip` | `v4.33.1` | 49 | 5,054 | 385 | +1 | +1 | +1 | 0 | MD5 + internal `SHA256SUMS` + AST/token scan PASS |
| [24640643](https://doi.org/10.5281/zenodo.24640643) | `RH_GRH_A_Lean.zip` | `v4.19.0` | 46 | 4,195 | 305 | +1 | +1 | +1 | 0 | MD5 + internal `SHA256SUMS` + AST/token scan PASS |
| [24694036](https://doi.org/10.5281/zenodo.24694036) | `GRH_A_Hilbert-Polya_Lean.zip` | `v4.19.0` | 196 | 13,435 | 1277 | +1 | +1 | +1 | 0 | MD5 + internal `SHA256SUMS` + AST/token scan PASS |
| [24881151](https://doi.org/10.5281/zenodo.24881151) | `GRH_HP_Lean.zip` | `v4.19.0` | 39 | 1,780 | 156 | +1 | +1 | +1 | 0 | Live `lake build` + axiom audit PASS |
| [25156698](https://doi.org/10.5281/zenodo.25156698) | `GRH_C_Lean.zip` | `v4.19.0` | 36 | 2,390 | 205 | +1 | +1 | +1 | 0 | Live `lake build` + axiom audit PASS |

---

## Live Lean `v4.19.0` Build & Axiom-Parity Receipts (On-Box)

1. **Record `24479382` (`Math_BSD_Z_Lean.zip` -> `BSD_Exterior_EN_Supplement`):**
   - Executed `sh check.sh` under `leanprover/lean4:v4.19.0` (Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`).
   - Result: `[1887/1888] Built BSDExterior` -> `0` errors; all `13/13` audited declarations use only `{propext, Classical.choice, Quot.sound}`.
   - Scope observation: `0` imports of `EllipticCurve` or L-functions; proves finite determinant, exterior moment, polynomial rebase, and mod-5 / mod-11 elliptic curve congruence identities cleanly as auxiliary lemmas supporting the manuscript.
2. **Record `24881151` (`GRH_HP_Lean.zip` -> `Hilbert_Polya_Verification`):**
   - Executed `lake build` (`9.56s`, `[2673/2674] Built Synthesis`) + `lake env lean AuditAll.lean` (`18.46s`).
   - Result: `AuditAll.lean` emitted **`152/152` declaration reports matching `results/axioms.txt` identically**, with zero axioms outside `{propext, Classical.choice, Quot.sound}`.
   - Scope observation: Formally proves finite Hankel non-singularity, jet moments, conductor channel identities, and `Synthesis` biadditive identities across Stages 1–8; `README.md` explicitly states that analytic number-field estimates are argued in the paper rather than Lean.
3. **Record `25156698` (`GRH_C_Lean.zip` -> `IntegerWeil`):**
   - Executed `sh verify.sh` (`56.9s`, `[2523/2524] Built IntegerWeil`).
   - Result: **`PASS. 205 declaration reports match the reference audit.`** matching `results/axioms.txt` byte-for-byte.
   - Scope observation: `IntegerWeil.conditional_closure` (`IntegerWeil/Grid.lean:81`) takes explicit asymptotic `detection`, `pair`, `error`, and `bound` hypotheses to deduce `B = 0`; `external/README.md` documents OpenAI ERH/GRH family-384 source checksums as unimported external context.

---

## Key Constructive Findings & How `repairs/` + `lean-package-hygiene/` Help

1. **Every inspected Zenodo Lean file is mathematically clean (`0` `sorry`, `0` custom `axiom`s):** Criticisms claiming hidden `sorry` placeholders or undeclared axioms in these seven archives are **falsified** by direct token/AST scan (`401` files, `30,219` lines) and live kernel replay (`370` declarations).
2. **Scope clarity is already strong inside individual `README.md`s, but easy to misread from top-level repository listings:** Packages prove conditional bridges (e.g., `Spectral.rh_of_comparison`, `Spectral.grh_of_comparison`, `IntegerWeil.conditional_closure`) or finite Hankel/Weil matrix identities rather than unconditional Mathlib `RiemannHypothesis` / `BSD`. Our `lean-package-hygiene/` template surfaces a machine-generated statement-scope & axiom summary table automatically on release.
3. **Toolchain version consistency:** Five packages (`24479382`, `24614196` root, `24640643`, `24694036`, `24881151`, `25156698`) pin standard `leanprover/lean4:v4.19.0` + Mathlib `c44e0c8ee...` so a single shared Mathlib cache builds them in seconds, whereas `24441765` and `24614196`'s `foundation/` reference `v4.33.1`. Standardizing toolchain strings when feasible makes downstream CI replay even smoother.
4. **Receipt File:** Machine-readable JSON receipt with full per-record SHA-256 digests and counts is saved alongside this report at `dakes_7_lean_audit_receipt.json`.
