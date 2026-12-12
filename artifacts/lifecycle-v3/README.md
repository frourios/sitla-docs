<!-- SPDX-License-Identifier: CC0-1.0 -->
# DID-only lifecycle/3

Current requests and receipts bind `subject_did`, operator origin and session/operation scopes, without an account URI. The profile is `sitla-identity-lifecycle/3` and receipt domain `SITLA/lifecycle-receipt/3`. `reference/lifecycle-did.ts` checks semantic bindings and native ML-DSA signatures. Worker integration tests verify real signed receipts and cross-target rejection. Older lifecycle/2 examples remain unchanged in their historical corpus; they do not certify /3.

`signed-receipts.json` contains four synthetic operator-signed receipts from the real MCP lifecycle tests. Node and independent Python check signatures, schema shapes, request hashes and exact DID bindings, including rejected aliases and tampering. Fixture keys are explicitly supplied verification inputs, not an independently trusted live service. These are not signed holder approvals or proof of actual physical erasure.
