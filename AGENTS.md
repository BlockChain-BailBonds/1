# AGENTS.md - QSRE/TRBS Engineering Contract

This repository is a simulator-first quantum information research project. Agents may extend models, tests, visualization, hardware adapters, and statistical analysis, but must preserve the scientific invariants below.

## Non-negotiable invariants

1. **Default physics is the null model.** Do not silently implement backward-in-time signalling as if established physics.
2. **Never mutate sealed past data.** Once `SealedRecord.seal()` is called, future payloads/challenges may not alter its bytes or digest.
3. **Separate channels.** `DATA`, `CONTROL`, and `SHAM` packets must remain independently identifiable and statistically analyzable.
4. **Counterfactual != physical rewrite.** An edit to an earlier graph node creates a new branch and marks descendants for recomputation; it does not alter immutable observed history.
5. **Entanglement expansion.** Reverse traversal that crosses an entanglement/correlation edge must include the correlated systems in the reconstruction domain.
6. **Entropy accounting is global.** A decrease in protected-subsystem entropy must record entropy/information transfer to environment, ancilla, controller, or sink.
7. **Evidence before claims.** Any proposed anomalous temporal channel must be tested against null and sham controls with preregistered analysis.
8. **Reproducibility.** Every simulation path accepts a deterministic seed. Tests must not depend on lucky random outcomes.

## Preferred development order

- Keep the pure Python simulator working first.
- Add quantum SDK adapters behind optional extras; do not make a cloud service mandatory.
- Add hardware backends as adapters that produce append-only observations.
- Keep cryptographic commitments simple and auditable.
- Add process-tensor/tomography support as a separate module rather than overloading the event graph.

## Definition of done for a new feature

- Unit tests cover success and invariant failures.
- README/docs explain whether the feature is physical, simulated, counterfactual, or hypothetical.
- No sealed-record mutation path is introduced.
- Counterfactual changes propagate to all causal descendants.
- Any correlation test reports control/sham baselines.
