<div align="center">

# QLO

### What a barren-plateau gradient really costs

**Same landscape. Same gradient. Change only how the fidelity is read out, and on the product benchmark the shot bill goes from 4ⁿ to 16ⁿ.**

**Satyabrat Sahu**<sup>1</sup> &nbsp;·&nbsp; **Dhruv Jain**<sup>2</sup> &nbsp;·&nbsp; **Shravan Kumar Sharma**<sup>3</sup>

<sub><sup>1</sup>GGSIPU, New Delhi &nbsp;·&nbsp; <sup>2</sup>Emerson High School, Frisco, TX &nbsp;·&nbsp; <sup>3</sup>University of Notre Dame</sub>

Mentor and research partner: **Shravan Kumar Sharma**, PhD candidate, University of Notre Dame<br/>
In collaboration with **[Postquant Labs](https://postquant.xyz)**

[![tests](https://github.com/Satyabrat2005/QLO---Quantum-Langevin-Optimisation/actions/workflows/tests.yml/badge.svg)](https://github.com/Satyabrat2005/QLO---Quantum-Langevin-Optimisation/actions/workflows/tests.yml)
![python](https://img.shields.io/badge/python-3.12%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![identity](https://img.shields.io/badge/exact_identity-checked_on_6.74M_%CE%B8-0b6b4f?style=flat-square)
![seeds](https://img.shields.io/badge/slopes-20_independent_seeds-1f5fa8?style=flat-square)
![paper](https://img.shields.io/badge/paper-pre--submission-c77700?style=flat-square)
![sim](https://img.shields.io/badge/scope-classical_simulation-5a6577?style=flat-square)
![license](https://img.shields.io/badge/license-MIT-blue?style=flat-square)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25547892.svg)](https://doi.org/10.5281/zenodo.25547892)

</div>

<p align="center">
  <img src="paper/figures/png/fig1_same_landscape.png" width="94%" alt="Left: median log10 of the shots needed for SNR at least 1 against qubit count n, for the Loschmidt echo (slope 0.606 decades per qubit) and the SWAP test (slope 1.203). Right: slope minus its reference value for four targets, with 95% intervals over 20 seeds."/>
</p>

<sub>**One landscape, two readouts** (RX-product benchmark, 100 000 θ per n, n = 2 to 20, the same θ for both readouts).
Left: median shots per shifted circuit for SNR ≥ 1. The Loschmidt echo grows at 0.606 decades per qubit (≈ 4ⁿ), the SWAP
test at 1.203 (≈ 16ⁿ). Right: each slope minus its reference (log₁₀ 4 or log₁₀ 16) for four targets, in 10⁻³ decades per
qubit. Thick bars are 95 % intervals over 20 independent seeds, thin bars a θ bootstrap. The bases 4ⁿ and 16ⁿ belong to
this benchmark; other circuits have other base rates (see B1 below).</sub>

---

## The question

Variational quantum algorithms estimate gradients from a finite number of measurement shots. On a barren plateau the true
gradient is exponentially small, so whether training is possible at all comes down to one number: **how many shots a
usable gradient costs, and how that cost depends on the way the fidelity is measured.**

The project began as *Quantum Langevin Optimisation*, which asked whether shot noise could act as useful Langevin-style
exploration on a barren plateau. Stage 4 falsified that hypothesis: shot noise gave no escape advantage over exact
gradient descent or matched Gaussian noise. The work then turned to the mechanism, finite-shot gradient resolvability.
On 16 October 2026 the project adopted the measurement framing for the paper
([`principal/QLO_Principal_Track.md`](principal/QLO_Principal_Track.md) §1). The Langevin apparatus moves to a separate
track. The repository name is unchanged.

## At a glance

| Number | What it means |
|:--|:--|
| **4ⁿ vs 16ⁿ** | Typical gradient shots on the RX-product benchmark with the Loschmidt echo and with the SWAP test. Same θ, same exact gradient, only the readout differs. |
| **(2 − Q) / (S − Q)** | The exact SWAP-to-Loschmidt shot ratio, valid for any circuit and any noise acting on the trial state. |
| **6.74 M** | Parameter points on two entangling ansätze where the identity was checked. It held on every one. |
| **20 seeds** | Independent seeds plus a θ bootstrap. The Stage 7 slopes survive (LE ≈ 0.605, SWAP ≈ 1.20 decades per qubit). |
| **4 / 3** | The exponent ratio under global depolarizing noise on the product benchmark, where doubling breaks. Local depolarizing keeps it. |

## The result in one line

Write F₊ and F₋ for the two parameter-shifted fidelities, S = F₊ + F₋ and Q = F₊² + F₋². The Loschmidt echo has per-shot
variance F(1 − F) and the SWAP test 1 − F², so for the same gradient g = (F₋ − F₊)/2 the shots the two readouts need
satisfy, exactly,

$$\frac{M_{\mathrm{SWAP}}}{M_{\mathrm{LE}}} \;=\; \frac{2 - Q}{S - Q}.$$

Taking logs gives the **slope rule** b<sub>SWAP</sub> = b<sub>LE</sub> + b<sub>S</sub>: the SWAP test's shot exponent
exceeds the Loschmidt echo's by the rate at which the shifted fidelities decay. When the relative gradient does not
concentrate (b<sub>r</sub> = 0), the exponent **doubles**. Proofs, with the hypotheses stated, are in
[`docs/theory/A2_PROPOSITIONS.md`](docs/theory/A2_PROPOSITIONS.md).

## How we got here

```mermaid
flowchart LR
  S4["Stage 4<br/>Langevin idea<br/>falsified"] --> S56["Stages 5-6<br/>two failure modes:<br/>zeros vs random signs"]
  S56 --> S7["Stage 7<br/>same gradient,<br/>4ⁿ vs 16ⁿ"]
  S7 --> A2["A2<br/>exact identity<br/>and slope rule"]
  A2 --> B["B1-B5<br/>entangling circuits, estimators,<br/>seeds, noise, prior work"]
  B --> P["Paper"]
```

## Main results

| | Result | Report |
|---|---|---|
| Stage 4 | Finite-shot SGD gives **no** barren-plateau escape advantage over exact GD or covariance-matched Gaussian noise (falsified hypothesis) | [STAGE4](docs/stages/STAGE4.md) |
| Stage 5 | The projector estimator fails by *count starvation*: both shifted counts are usually zero, ĝ ≡ 0, and a resolvable gradient needs ~4^(n−1) shots | [STAGE5](docs/stages/STAGE5.md) |
| Stage 6 | A global-parity cost fails differently, by *random signs* rather than exact zeros, at a similar shot exponent | [STAGE6](docs/stages/STAGE6.md) |
| Stage 7 | **Same landscape, same gradient, different readout:** typical gradient shots grow ~4ⁿ with the Loschmidt / projector readout and ~16ⁿ with the SWAP test | [STAGE7](docs/stages/STAGE7.md) |
| B3 | The Stage 7 slopes survive 20 independent seeds and a θ bootstrap (LE ≈ 0.605, SWAP ≈ 1.20 decades/qubit) | [B3](docs/b3/B3_STATISTICAL_HARDENING.md) |
| A2 (principal) | Exact identity M_SWAP/M_LE = (2−Q)/(S−Q) for any circuit, giving the slope rule b_SWAP = b_LE + b_S; the exponent doubles when the relative gradient does not concentrate | [principal §3](principal/QLO_Principal_Track.md) |
| B1 | Independent test of the A2 rule on two entangling ansätze, depths 2 / 4 / n, early / middle / late parameters. The identity holds on all 6.74 M θ; b_r ≈ 0 everywhere; the exponent ratio is 1.969–2.010 over the full fit range (1.977–2.019 for n ≥ 8); the gap rule holds to ~1% of b_S | [B1](docs/b1/B1_ENTANGLING_SWEEPS.md) |
| B2 | Destructive SWAP reproduces ancilla SWAP exactly. An unbiased Hadamard-test estimator scales like Loschmidt (~4ⁿ) at ~9.5× the executions and fails by random signs | [B2](docs/b2/B2_ADDITIONAL_ESTIMATORS.md) |
| B4 | Depolarizing noise: the exact identity and the general slope rule survive. Global depolarizing breaks exponent doubling: on the product benchmark Loschmidt rises from 4ⁿ to 8ⁿ, SWAP stays at 16ⁿ, and the ratio falls to 4/3. Local depolarizing preserves doubling | [B4](docs/b4/B4_NOISE_OVERLAY.md) |
| Theory | The A2 results as propositions with proofs (identity, slope rule under explicit hypotheses, doubling condition, sign law with O(MS) error), plus noise propositions written before B4 | [theory](docs/theory/A2_PROPOSITIONS.md) |
| B5 | Prior-work evidence audit: 8 papers line-checked, 154 ledger entries, 1,060-record targeted search. Evidence only; the novelty decisions are the principal track's (A1) | [B5](docs/b5/B5_CLOSURE_AUDIT.md) |

Every stage report separates what is established from what is not. Claims are scoped to the circuits and n ranges
actually tested.

## The rule on entangling circuits, and under noise

<p align="center">
  <img src="paper/figures/png/fig3_b1_scaling_rule.png" width="88%" alt="B1: measured exponent gap against b_S on ring and CZ-brickwork ansätze, gap error relative to b_S, b_r near zero, and observed against predicted exponent ratio."/>
</p>

<sub>**B1, entangling circuits.** Ring and CZ-brickwork ansätze at depths 2, 4 and n, early / middle / late parameters.
(a) The measured gap b<sub>SWAP</sub> − b<sub>LE</sub> sits on the slope-rule line. (b) The gap rule holds to
about 1 % of b<sub>S</sub>. (c) b<sub>r</sub> stays within 3 × 10⁻³ of zero. (d) The observed exponent ratio stays near 2.</sub>

<p align="center">
  <img src="paper/figures/png/fig5_noise.png" width="88%" alt="B4: local slopes under global depolarizing noise, exponent ratio against noise strength falling toward 4/3, local-noise b_S' against Proposition 6, and crossover qubit number."/>
</p>

<sub>**B4, depolarizing noise.** (a) Under global noise the Loschmidt slope climbs from log₁₀ 4 toward log₁₀ 8 while SWAP
stays at log₁₀ 16. (b) So the exponent ratio falls from 2 toward 4/3; under local noise it stays at 2. (c) Under local
noise the measured b<sub>S</sub>′ follows the closed form. (d) The crossover n*, where the noise floor equals the
noiseless signal scale.</sub>

All six paper figures (PDF and PNG), with a source list and a build manifest, are in [`paper/figures/`](paper/figures/). They are rebuilt from committed results by `python -m qlo.paper.figures`.

## Run it

Python ≥ 3.12.

```bash
python -m venv .venv
.venv/bin/pip install -e ".[dev]"
.venv/bin/python -m pytest -W error::DeprecationWarning
```

`research_sources/` (local copies of third-party papers used by the B5 source check) is git-ignored. Without it, one
B5 test is skipped.

### Reproducing results

Every driver writes to `results/<name>/`. The B1, B2 and B4 drivers refuse to run unless their configuration equals the
JSON frozen in `docs/b1/B1_CONFIG.md` / `docs/b2/B2_CONFIG.md` / `docs/b4/B4_CONFIG.md`.

Per-θ caches (B1, B3, and the B1 caches B4 reads) go to `--work-dir` / `--b1-work` if given, else
`$QLO_WORK_DIR/<experiment>/` if that variable is set, else `.qlo_cache/<experiment>/` in the repository (git-ignored).
No folder flag is needed on any OS. Each of `b1_entangling`, `b2_estimators`, `b3_hardening` and `b4_noise` has a
`--fast` smoke mode with a reduced, unfrozen configuration that writes only under `.qlo_cache/<experiment>_fast/`.

| Command | Output | Cost |
|---|---|---|
| `python -m qlo.experiments.stage4` … `stage7` | `results/stage4` … `stage7` | see each stage report |
| `python -m qlo.experiments.b3_hardening --workers 8` | `results/b3_hardening` | ~3 h |
| `python -m qlo.experiments.b1_entangling --workers 6` | `results/b1_entangling` | ~5 CPU-h; per-θ caches go to the work dir above |
| `python -m qlo.experiments.b2_estimators` | `results/b2_estimators` | ~10 min |
| `python -m qlo.experiments.b4_noise` | `results/b4_noise` | ~30 s (reads the B1 per-θ caches) |
| `python tools/b5_evidence.py --check` | verifies `results/b5_prior_work/evidence.csv` against the ledger | seconds |

<details>
<summary><b>Repository layout</b></summary>

```
principal/            principal track: framing decision, novelty audit (A1), generalisation (A2),
                      normalisation (A3), positioning (A4), standalone A2 numerics
docs/stages/          Stage 1-7 reports (STAGE1_STATUS.md ... STAGE7.md)
docs/b1 ... b5/       task reports and frozen design documents (B1_CONFIG.md, B2_CONFIG.md, B4_CONFIG.md)
docs/theory/          the A2 results as propositions with proofs
docs/phase8/          Phase 8 records: Stage 7 corrections (I1), reproduction status, venue tracker
paper/                manuscript drafts and the six paper figures (PDF + PNG, with a manifest)
src/qlo/
  circuits/ costs/ gradients/ analysis/ benchmarks/   Stage 1-3 foundation (ansatz, costs, verified gradients)
  stage4/ ... stage7/                                  per-stage estimators and analysis
  hardening/                                           B3 interval and seed-replicate utilities
  b1/                                                  B1 entangling-circuit simulator, audit, fits
  b2/                                                  B2 destructive SWAP and Hadamard-test estimators
  b4/                                                  B4 depolarizing-noise overlays and density-matrix checks
  paths.py                                             machine-neutral cache / smoke-output folders
  experiments/                                         one driver per stage / task (python -m qlo.experiments.<name>)
tools/                B5 evidence tooling and the reproducible literature search
tests/                pytest suite (all stages and tasks)
results/              committed summary tables and figures per stage / task (no raw arrays)
```

</details>

## Status

See [STATUS.md](STATUS.md) for what is complete and what is still open, and
[docs/phase8/REPRODUCTION_STATUS.md](docs/phase8/REPRODUCTION_STATUS.md) for what has and has not been reproduced. All
results are classical simulations; nothing has been run on quantum hardware.

## Team

| | Affiliation | Role |
|:--|:--|:--|
| **Satyabrat Sahu** | GGSIPU, New Delhi | Principal track: framing, novelty audit (A1), A2 generalisation, A3 normalisation, A4 positioning. Repository owner. |
| **Dhruv Jain** | Emerson High School, Frisco, TX | Stages 1–7 and the delegated track (B1 entangling sweeps, B2 additional estimators, B3 statistical hardening, B5 prior-work extraction), the B4 noise overlay, the propositions write-up, and the paper's results sections and figures. |
| **Shravan Kumar Sharma** | PhD candidate, Department of Chemistry and Biochemistry, University of Notre Dame | Mentor and research partner. Guided the paper phase and assembled the manuscript. Corresponding author. |

**Collaboration.** QLO research was carried out in collaboration with [Postquant Labs](https://postquant.xyz).

**AI use.** Parts of the code and reports were produced with an AI coding assistant (Claude). Every numerical claim is
backed by committed code, frozen configurations and tests.

## Cite

The code and results are archived on Zenodo as release v1.0.0: [doi.org/10.5281/zenodo.25547892](https://doi.org/10.5281/zenodo.25547892).
See [CITATION.cff](CITATION.cff), or use GitHub's "Cite this repository" button.

## License

MIT. See [LICENSE](LICENSE).
