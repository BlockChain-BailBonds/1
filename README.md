# QSRE / TRBS

**Qubit Spacetime Reverse Engineering (QSRE)** + **Temporal Reverse Broadcast System (TRBS)** is a simulator-first research framework for representing a qubit or correlated quantum system as a time-indexed causal graph, traversing that graph backward, expanding across entanglement/correlation edges, tracking entropy and recoverable information, and running controlled tests for anomalous temporal correlations.

> Status: research simulator. The repository does **not** claim that controllable physical signalling into the past has been demonstrated. Backward physical communication is represented as an experimental hypothesis; the default model obeys ordinary no-backwards-signalling behavior.

## Core ideas

- **Event worldline:** each quantum/system event is a node with time, system IDs, operation, entropy, and state digest.
- **Reverse traversal:** an agent can walk `BACK, BACK, BACK...` through causal parents.
- **Entanglement horizon expansion:** encountering a correlation/entanglement edge expands the reconstruction domain instead of treating one qubit as isolated.
- **Counterfactual temporal injection:** edit a reconstructed event and automatically mark/recompute all causally dependent descendants in a new branch.
- **Entropy/data-decay ledger:** distinguish information still in the protected subsystem from information exported into ancillas/environment.
- **TRBS channels:** separate `DATA`, `CONTROL`, and randomized `SHAM` streams.
- **Sealed-past protocol:** past observations are hashed/committed before a future challenge is generated.
- **Null-hypothesis first:** tests compare a candidate temporal dependency against independent controls rather than assuming retrocausality.

## Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
```

## Run

```bash
qsre demo
qsre trial --mode null --trials 20000 --seed 918
qsre trial --mode synthetic-positive --trials 20000 --seed 918
pytest
```

The `synthetic-positive` mode is only a detector sanity check: it intentionally generates correlated data so the statistics pipeline can prove it detects a known positive. It is **not** a simulation of demonstrated retrocausal physics.

## Temporal addressing

```text
qsre://Q17/main/t=42
```

```text
BACK Q17 10
TRACE Q17@42
INJECT Q17@42 payload=101101
EXPAND_ENTANGLEMENT Q17@42
PROPAGATE branch=counterfactual-...
VERIFY sealed_past future_challenge sham
```

## Repository map

```text
src/qsre/
  model.py        temporal event graph + traversal + counterfactual branching
  quantum.py      small density-matrix/Kraus-channel toolkit
  recovery.py     unitary reversal + Petz recovery map
  entropy.py      von Neumann entropy + entropy ledger
  trbs.py         temporal packets, control beacons, sealed records
  experiment.py   no-backwards-signalling null/positive-control harness
  cli.py          runnable demos

docs/
  ARCHITECTURE.md
  EXPERIMENT_PROTOCOL.md
  ROADMAP.md
AGENTS.md          Codex/agent engineering contract
```

## Scientific contract

A valid physical claim must preserve this ordering:

```text
past measurement -> immutable commit -> future random challenge -> candidate operation -> analysis
```

The code must never rewrite the sealed past record after the future challenge exists. Any apparent signal must outperform the independent sham/control streams and survive leakage, tamper, multiple-comparison, drift, and reproducibility checks.
