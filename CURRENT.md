# Current profiles (documentation v0.25)

This is the entry point for new implementations. Directory version numbers are local to each artifact family, not the documentation release number. [Verification Status and Scope](pages/protocol-verification.md) maps the Node, Python and TLA+ checks to these profiles and their public artifacts.

| Area | Active profile | Public artifacts / verification scope |
| --- | --- | --- |
| Cryptography | `SITLA-pqc/1`: ML-DSA-65, SHA3-512 | [PQC boundaries](pages/protocol-pqc.md) |
| Root and scoped key history | `did:sitla:v3`, `sitla-did-history/4`, `sitla-key-history/4` | `artifacts/did-history-v4`: signed Node/Python vectors |
| Holder approvals and service assertions | `sitla-wire/2` | `artifacts/wire-v2`: current schemas |
| Identity/session lifecycle | `sitla-identity-lifecycle/3`, DID subjects | `artifacts/lifecycle-v3`: current schemas; [DID-only identity](pages/protocol-identifiers.md) |
| Complete VC | `SITLA-vc-jwt/2`, `application/vc+jwt` | `artifacts/circulation-pqc-v1`: signed Node/Python vectors |
| Payment subjects | current SHA3-512 schemas | `artifacts/payments-pqc-v2`: schemas; [signed operator payment/export integrity vectors](artifacts/portable-state-v3/README.md), not provider finality |
| Money and collection semantics | explicit currency and exponent | `artifacts/circulation-v3`, `circulation-v4`, `work-results-v1`: unsigned semantic vectors |
| Public requests | `JobRequest:1` | `artifacts/job-requests-v1`: unsigned semantic/projection vectors |
| Credential hosting | `sitla-credential-storage/1`, SHA3-512 original URLs | [Independent pins, schema dependencies, public schema-hash discovery and permissions](pages/protocol-credential-hosting.md) |
| Work result versioning | WorkResult:2, append-only versions and purchase evidence bindings | [Work-head replacement, approval selection, authorization-first evidence](pages/protocol-work-result-versions.md) |
| Frozen payment validation | `sitla-payment-schema-lock/2`, `sitla-payment-validation/2`, `sitla-payment-schema-recovery/1` | [Retained schemas/validators, transaction-bound requests/responses, stop/refund recovery](pages/protocol-payment-schema-locks.md) |
| Required system VC admission | `sitla-system-credential-schemas/2` | [Operator-retained schema VCs and procedure-specific required references](pages/protocol-system-credential-schemas.md) |
| Optional upload schema admission | `sitla-upload-schema/2` | [W3C schema-VC reference format and bounded 2020-12 admission](pages/protocol-credential-schemas.md) |
| Archive removal | `sitla-archive-removal/1` | Operator-signed service record, never a replacement VC; [archive policy](pages/protocol-marketplace.md) |

Every directory under `artifacts/historical/` is a historical regression corpus, **not a new-admission format**: `wire-v1`, `lifecycle-v1/v2`, `account-v1`, `account-id-v1`, `account-handle-v1`, `payments-pqc-v1`, `portable-state-v1/v2`, `circulation-v1/v2`, `payments-v1/v2`, `did-history-v2/v3`, `v0.1` and `v0.2`. Only the directories directly under `artifacts/` are current. Their signatures are preserved unchanged and historical verifiers remain in CI. SD-JWT and EdDSA whole-VC signatures are not admitted by the current online adapter. `reference/did-history.ts` verifies historical history/2; `reference/did-history-v3.ts` verifies frozen history/3; `reference/did-history-v4.ts` verifies current history/4.

Historical fixture results apply to their named formats. Use the verification inventory to distinguish public-vector reproduction and model results.

Receiver budgets: each encoded VC 64 KiB; each JSON-serialized issuer authority 256 KiB; whole HTTP request 512 KiB; each DID history document 192 KiB. Byte, depth, count and signature-work bounds all apply. Unrecognized suites remain rejected even if their descriptor digest was precommitted. See [PQC](pages/protocol-pqc.md) and [history](pages/protocol-did-history.md).

The optional [DID PageRank reference calculation](pages/protocol-did-pagerank.md) is an experimental specification for verifier-selected proposition scores. Its baseline and separately named capped candidate identifiers are not active online admission profiles, deployed MCP tools or signed-vector interoperability claims. [Python exact arithmetic and unsigned graphs](artifacts/did-pagerank-v1/README.md) exercise the arithmetic only; [input and contest governance](pages/protocol-did-pagerank-events.md) remain verifier-selected. It does not change any current cryptographic or wire profile above.

[Current public signed portable evidence](artifacts/portable-state-v3/README.md) covers signed schema wrappers, adopted/reissued WorkResults, checkpoints and operator payment/export integrity. The [coverage inventory](pages/protocol-verification.md#2-public-artifact-coverage) distinguishes those originals from unsigned lock/adoption metadata and financial workflows that have no public executable verification.

The `/2` schema/contract profiles are a zero-user breaking transition. New portable references identify definition bytes independently of wrappers and origins; validation binds `sitla-json-schema/2`, not a library engine. [DID deltas and self-issued checkpoints](pages/protocol-did-checkpoints.md) are optional retained-state adapters and do not change genesis trust or grant DID recovery. Node/Python schema vectors exercise the bounded definition semantics; signed portable fixtures cover their respective signed originals.

Current checkpoint/delta profiles are `sitla-did-checkpoint/2`, `sitla-did-checkpoint-presentation/2` and `sitla-did-history-delta/2`. Checkpoints record historical observations without intrinsic expiry; relying verifiers separately choose observation/status freshness. Registration deletion publishes a minimal signed unavailable/revoked status and erases the associated original and private registration binding.

This zero-user DID-only cutover removes public account identities and binding VCs. Historical account-subject fixtures do not certify current admission. Current signatures/claims use DIDs; independent fresh roots inherit no service authority through contact details or provider reuse.

The v0.25 zero-user draft cutover also replaces account-named fields in current signed contracts: `registration_state`, `registration-lifecycle`, `delete-registration`, `sitla-online-registration`, `assertingDid`, `subjectDid` and `hasOtherRegistrationBindings`. Current runtime-generated vectors are regenerated with their signatures and hashes; former spellings have no current-admission aliases. Provider-defined Stripe Account terminology and private implementation identifiers are outside this rename.
