<!-- SPDX-License-Identifier: CC0-1.0 -->
# History/4: payload identity and signature variants

Native contexts are `SITLA/root/4` and `SITLA/continuity/4`. Descriptors and DID derivation stay version 3. A record identity is SHA3-512 of canonical `{"domain":"sitla-history-record/4","payload":record.payload}`. No signature bytes are included. Verify every signature before comparing identities, retain the first accepted original, and keep conflicts between different payloads sticky.

`vectors.json` includes deterministic/hedged authorization retries, hedged dual-root transition retries, a subsequent transition referencing the same identity, rollback, terminal revocation and forks. `precommit-options.json` covers alternative commitments. The Node reference verifier, independent Python verifier and Worker tests consume these exact public records. No secret keys are published. The historical history/3 corpus and verifier remain unchanged and do not certify history/4 admission.

`size-measurements.json` is the inherited capacity benchmark of the same fixed-width ML-DSA envelopes; it is not a hardware integration or runtime benchmark for every HSM.
