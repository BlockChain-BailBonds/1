# Temporal Channel Discovery Protocol v0.1

## Required order

1. Prepare target system and any partners/ancillas.
2. Record the predetermined past measurement window.
3. Seal the raw bytes and publish/store the digest.
4. Only after sealing, generate the future random challenge.
5. Apply the candidate operation/control protocol.
6. Read ordinary forward-time outcomes.
7. Analyze the sealed past record against DATA, CONTROL, and SHAM streams using a preregistered statistic.

## Hard controls

- Future random source cannot be accessible before sealing.
- Sealed bytes are immutable.
- Device clocks/metadata cannot encode the future challenge.
- Sham generation matches DATA in length/distribution.
- Blind analysts until preprocessing is frozen.
- Correct for multiple comparisons.
- Positive controls validate sensitivity but never count as evidence for anomalous physics.

A candidate anomaly is interesting only when DATA exceeds a preregistered threshold, SHAM remains null, the seal verifies, no leakage/tamper path is found, and independent replication succeeds.
