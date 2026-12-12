<!-- SPDX-License-Identifier: CC0-1.0 -->
# Verification Status and Scope

**Documentation v0.24 — informational verification inventory. This page adds no protocol conformance requirements.**

SITLA publishes executable verification alongside its specifications: Node/TypeScript references and tests, a Python implementation that reads the same public artifacts, Worker application tests, and bounded TLA+ models. This page maps those checks to their inputs and conclusions. [CURRENT.md](../CURRENT.md) selects the active profiles; artifact directory versions are local to each family.

## 1. Verification methods

| Method | What it checks | Evidence and execution |
| --- | --- | --- |
| Node/TypeScript references | Schema shapes, canonical encodings, actual signature verification, exact bindings and expected rejection of public test vectors | [Reference code](../reference/README.md), `tests/*.test.ts`; standalone docs CI runs `npm test` |
| Python implementation | Reproduction of public fixture results using Python JSON/schema, cryptographic and arithmetic code, without importing the TypeScript references or Worker application | `tests/verify_vectors.py` and its verifier modules; `npm run test:python` |
| Worker unit and integration tests | Executable service behavior: authenticated MCP, D1/R2 custody, permissions, DID routing, approval barriers, schema contracts and payment/recovery workflows | [Application tests](https://github.com/frourios/sitla/tree/main/tests), run with `vp test` in that repository; source revision and enabled test flags identify each run |
| Targeted mutation tests | Whether selected guard removals are detected by the fixed vectors; syntax/import errors do not count as detection | `tests/mutations.ts`; `npm run test:mutation` |
| TLA+ / TLC | Safety and selected progress properties over explicitly bounded state machines, named counterexamples for weakened guards, and permitted-behavior witnesses | [Model bounds and assumptions](https://github.com/frourios/sitla-docs/blob/main/formal/README.md), [pinned TLC tool](https://github.com/frourios/sitla-docs/blob/main/formal/tools.lock.json); `npm run test:formal` |

The Node/TypeScript and Python implementations are maintained within this project. Here, “independent implementation” describes separately implemented verification paths, not separate organizational authorship. Test vectors include positive and negative cases; their counts and selected profiles are reported by each run.

## 2. Public artifact coverage

| Area | Public material | Verified scope |
| --- | --- | --- |
| Current DID roots and history/4 | [Signed history vectors](../artifacts/did-history-v4/README.md), `reference/did-history-v4.ts`, `tests/verify_did_history_v4.py` | Root derivation, scoped authorizations, dual-root transitions, alternative precommitments, deterministic/hedged signature variants, payload identity, retained-state rollback and conflict handling; Worker tests consume the same vectors |
| Current complete VC securing | `artifacts/circulation-pqc-v1`, `reference/credential-jwt-pqc.ts`, `tests/verify_complete_vc_pqc.py` | ML-DSA complete-VC signatures, securing/claim bindings, whole-object permission policy and rejection cases |
| DID lifecycle/3 | [Signed lifecycle receipts](../artifacts/lifecycle-v3/README.md), `reference/lifecycle-did.ts`, `tests/verify_did_lifecycle.py` | Four operator-signed MCP lifecycle receipts: schemas, request digests, exact DID bindings, signature verification, retired-alias rejection and tampering checks |
| Portable schemas and transaction evidence | [DID-only signed portable evidence](../artifacts/portable-state-v3/README.md), `tests/portable-evidence-v3.test.ts`, `tests/verify_portable_evidence_v3.py` | Signed schema wrappers, adopted/reissued WorkResult originals, checkpoint observations, operator payment observations and export-manifest integrity; Python also evaluates the bounded work/checkpoint schema definitions |
| Bounded schema semantics | [Schema vectors](../artifacts/schema-semantics-v2/README.md), Worker `src/server/protocol/schema-definition-v2.ts`, `reference/schema_semantics.py` | Supported keywords, budgets, definition identity and acceptance/rejection semantics; Worker tests additionally cover upload admission, dependencies, permissions and legal suppression |
| Money, work and public requests | `artifacts/circulation-v3`, `circulation-v4`, `work-results-v1`, `job-requests-v1` | Unsigned schema/semantic vectors for amounts and currency units, role/context bindings, deadlines, result policies and public projections |
| Proposition ranking | [Graph vectors and Python reference](../artifacts/did-pagerank-v1/README.md) | Exact rational arithmetic and declared graph-policy invariants, with unsigned input graphs; this evaluates the calculation rather than credential collection or participant incentives |
| Historical profiles | Frozen wire/1, earlier history/lifecycle/account/payment and circulation corpora listed in [CURRENT.md](../CURRENT.md) | Verification under each corpus's original format and assumptions; CI retains these as regression checks while current admission uses its declared profiles |

The portable-evidence corpus contains unsigned lock/adoption metadata alongside its signed originals. Original signatures and digests authenticate the signed objects; the unsigned selection metadata is not a signed holder approval. Operator payment observations and manifests attest the operator's statements and export integrity, rather than a Stripe public-key signature or bank settlement. Current holder-approved stale-selection and schema-suppression/refund/reconciliation paths are exercised by Worker tests; those paths are distinct from the public signed-original corpus.

## 3. Worker and model coverage

Worker tests exercise actual local service code for enrollment/login and DID rotation; sender-bound sessions and approvals; lifecycle and deletion barriers; private/public credential custody and schema dependency pins; DM reception and publication conditions; work evidence versioning; and frozen payment contracts with provider failures, retries and reconciliation. Runtime tests also check emitted artifacts against the supported schemas.

The default application suite includes unit tests and MCP integration with local D1/R2 and Inbucket. Stripe-facing state tests use controlled provider doubles. Separately enabled live tests (`SITLA_STRIPE_LIVE_TEST` and `SITLA_STRIPE_OAUTH_LIVE_TEST`) exercise actual Stripe test-mode services when their environment is configured. A default-suite result is not a record of those optional live runs; identify them explicitly in a published run report.

The seven TLA+ model families cover conditional payments, provider recovery, collection authority, approval execution, public job requests, marketplace DM and DID history. TLC explores the configured finite states and checks the selected safety/progress properties. Guard-removal checks require the named invariant violation; separate witnesses demonstrate permitted behavior such as stale caches and repeat contact. The [formal README](https://github.com/frourios/sitla-docs/blob/main/formal/README.md) records the bounds, environment/fairness assumptions, runner and report format.

Models abstract cryptography and provider/storage behavior. Model results apply to those abstractions and assumptions; Worker tests evaluate the executable code. Neither is a refinement proof connecting every Worker execution to a TLA+ model. Signature verification, issuer trust, claim truth and live status remain separate decisions under the protocol.

## 4. Reproducing and recording results

In a standalone `sitla-docs` checkout, use Node.js 26 and the locked dependencies:

```sh
npm ci --ignore-scripts
npm test
npm run test:mutation
python3 -m pip install --require-hashes --only-binary=:all: -r tests/requirements.lock
npm run test:python
npm run test:schema-semantics
npm run test:portable-evidence
npm run test:pagerank
npm run test:formal
```

The formal command also requires Java 21. The runner downloads TLC when necessary, verifies the locked digest, and writes model results/source hashes to `formal/.cache/reports/`. [Standalone CI](https://github.com/frourios/sitla-docs/blob/main/.github/workflows/ci.yml) runs the document/reference checks; the Worker repository's [CI](https://github.com/frourios/sitla/blob/main/.github/workflows/deploy.yml) separately runs its application checks.

In the Worker repository, the normal verification commands are:

```sh
vp install
vp check
vp run typecheck
vp test --maxWorkers=2
vp run build
```

Use that repository's local test setup for Inbucket and runtime bindings. Record the application commit, docs submodule commit and working-tree changes, toolchain/dependency versions, selected profile/artifact digests, commands/test flags and observed positive/negative results. A result identifies that source/configuration snapshot, not every future build. Current counts come from the run outputs; adding tests does not by itself expand a profile's verified scope.

## 5. External implementation reports

Published interoperability reports from external implementers can be listed here with their publisher, source revision, toolchain, selected profiles, fixture digests, results and any discrepancies. Reports can use any suitable language; a particular language is not an acceptance requirement. Distinguish reproduction of public vectors, exchanges between separate implementations, deployment observations and security audits when describing a report.

External reports complement the executable materials above. Each conformance statement names the profile and behavior actually checked, and each relying verifier selects its own trust and status policy.
