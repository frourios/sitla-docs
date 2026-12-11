# Current profiles (documentation v0.23)

This is the entry point for new implementations. Directory version numbers are local to each artifact family, not the documentation release number.

| Area | Active profile | Public artifacts / verification scope |
| --- | --- | --- |
| Cryptography | `SITLA-pqc/1`: ML-DSA-65, SHA3-512 | [PQC boundaries](pages/protocol-pqc.md) |
| Root and scoped key history | `did:sitla:v3`, `sitla-did-history/4`, `sitla-key-history/4` | `artifacts/did-history-v4`: signed Node/Python/Worker vectors |
| Holder approvals and service assertions | `sitla-wire/2` | `artifacts/wire-v2`: current schemas |
| Account lifecycle | lifecycle version 2 domains | `artifacts/lifecycle-v2`: current schemas |
| Complete VC | `SITLA-vc-jwt/2`, `application/vc+jwt` | `artifacts/circulation-pqc-v1`: signed Node/Python vectors |
| Payment subjects | current SHA3-512 schemas | `artifacts/payments-pqc-v1`: schemas; [signed operator payment/export integrity vectors](artifacts/portable-state-v2/README.md), not provider finality |
| Money and collection semantics | explicit currency and exponent | `artifacts/circulation-v3`, `circulation-v4`, `work-results-v1`: unsigned semantic vectors |
| Public requests | `JobRequest:1` | `artifacts/job-requests-v1`: unsigned semantic/projection vectors |
| Credential hosting | `sitla-credential-storage/1`, SHA3-512 original URLs | [Independent pins, schema dependencies, public schema-hash discovery and permissions](pages/protocol-credential-hosting.md) |
| Work result versioning | WorkResult:2, append-only versions and purchase evidence bindings | [Work-head replacement, approval selection, authorization-first evidence](pages/protocol-work-result-versions.md) |
| Frozen payment validation | `sitla-payment-schema-lock/2`, `sitla-payment-validation/2`, `sitla-payment-schema-recovery/1` | [Retained schemas/validators, transaction-bound requests/responses, stop/refund recovery](pages/protocol-payment-schema-locks.md) |
| Required system VC admission | `sitla-system-credential-schemas/2` | [Operator-retained schema VCs and procedure-specific required references](pages/protocol-system-credential-schemas.md); frozen historical vectors do not certify this new requirement |
| Optional upload schema admission | `sitla-upload-schema/2` | [W3C schema-VC reference format and bounded 2020-12 admission](pages/protocol-credential-schemas.md); Worker tests, not independent public signed vectors or unrestricted W3C conformance |
| Archive removal | `sitla-archive-removal/1` | Operator-signed service record, never a replacement VC; [archive policy](pages/protocol-marketplace.md) |

The following are historical regression corpora, **not new-admission formats**: `wire-v1`, `lifecycle-v1`, `circulation-v1/v2`, `payments-v1/v2`, `artifacts/did-history-v3`, and `artifacts/historical/did-history-v2`. Their signatures are preserved unchanged and historical verifiers remain in CI. SD-JWT and EdDSA whole-VC signatures are not admitted by the current online adapter. `reference/did-history.ts` verifies historical history/2; `reference/did-history-v3.ts` verifies frozen history/3; `reference/did-history-v4.ts` verifies current history/4.

Legacy WebAuthn payment-export fixtures prove their original formats only. Current payment-export signing interoperability is not certified merely by passing them. The reference operator has separate Worker integration tests.

Receiver budgets: each encoded VC 64 KiB; each JSON-serialized issuer authority 256 KiB; whole HTTP request 512 KiB; each DID history document 192 KiB. Byte, depth, count and signature-work bounds all apply. Unrecognized suites remain rejected even if their descriptor digest was precommitted. See [PQC](pages/protocol-pqc.md) and [history](pages/protocol-did-history.md).

The optional [DID PageRank reference calculation](pages/protocol-did-pagerank.md) is an experimental specification for verifier-selected proposition scores. Its baseline and separately named capped candidate identifiers are not active online admission profiles, deployed MCP tools or signed-vector interoperability claims. [Python exact arithmetic and unsigned graphs](artifacts/did-pagerank-v1/README.md) exercise the arithmetic only; [input and contest governance](pages/protocol-did-pagerank-events.md) remain verifier-selected. It does not change any current cryptographic or wire profile above.

[Current public signed portable evidence](artifacts/portable-state-v2/README.md) covers schema wrappers, old/new WorkResult originals, a self-issued checkpoint and operator-signed payment/export integrity with independent Node/Python signature checks; Python also evaluates their bounded schema semantics. Its lock/adoption fixture metadata is unsigned. Signed holder-approved stale-selection and suppression/recovery exports and full provider settlement remain outside this corpus; Worker state-machine tests do not substitute for those public vectors. Ranking arithmetic tests do not certify VC/financial admission, complete event collection, incentive compatibility or a generally fair social result.

The `/2` schema/contract profiles are a zero-user breaking transition. New portable references identify definition bytes independently of wrappers and origins; validation binds `sitla-json-schema/2`, not a library engine. [DID deltas and self-issued checkpoints](pages/protocol-did-checkpoints.md) are optional retained-state adapters and do not change genesis trust or grant account recovery. Public unsigned schema vectors and independent Python verify bounded semantics; complete provider settlement and the new checkpoint wire are not thereby independently certified.

Current checkpoint/delta profiles are `sitla-did-checkpoint/2`, `sitla-did-checkpoint-presentation/2` and `sitla-did-history-delta/2`. Checkpoints record historical observations without intrinsic expiry; relying verifiers separately choose observation/status freshness. Account deletion publishes a minimal signed unavailable/revoked status and erases the associated original and account binding.
