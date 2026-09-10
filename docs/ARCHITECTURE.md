# Architecture

QSRE represents experimentally accessible history as a directed temporal graph. Causal/environment edges define dependency; entanglement/correlation edges expand the reconstruction domain. Reverse traversal recursively visits causal parents and computes the correlation closure. Counterfactual temporal injection creates a new branch and marks all causal descendants dirty while preserving observed history.

The recovery layer includes exact inversion of known unitary dynamics, Kraus-channel representation for noisy open systems, and Petz recovery. Local entropy reduction is accounted as transfer to environment, ancilla, controller, or sink.

TRBS packets use three independent kinds: `DATA`, `CONTROL`, and `SHAM`. Past-directed packets are counterfactual simulator operations in v0.1. Future-directed packets represent ordinary scheduling/propagation semantics.

The experimental null hypothesis is `I(past_record ; future_choice) = 0`. A physical claim requires rejection of that null after leakage, tamper, drift, multiple-testing controls, and independent replication.
