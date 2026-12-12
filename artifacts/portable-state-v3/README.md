<!-- SPDX-License-Identifier: CC0-1.0 -->
# DID-only signed portable evidence

Synthetic originals exported by the operator's reference implementation after the public-account-identity cutover. All parties are DIDs. Work evidence includes adopted/reissued originals and signed schema wrappers; its lock/selection metadata is unsigned. Checkpoints are signed historical observations. Payment exports include operator-signed original records and signed integrity manifests; start-time party DIDs remain unchanged after local controller rotation/deletion.

Node and independent Python authenticate the supplied issuer histories, signatures, definition hashes and byte digests; Python also evaluates the bounded work/checkpoint schemas. Fixture keys are verification inputs, not live trust anchors. Provider execution, holder-approved lock selection and physical deletion are not independently proved. The earlier portable-state-v1/v2 signed originals remain unchanged historical corpora.

The generator is not public; verify these records with the Node and Python verifiers in this repository. Native DID lifecycle receipts have their own `artifacts/lifecycle-v3` corpus.

Current originals use online purpose `sitla-online-registration`; export manifests bind scalar `subjectDid`. These v0.25 draft originals were regenerated after the signed-name cutover, including signatures, schema references and integrity hashes. Older account-named fields are not admitted as equivalent current fields.
