# Docs for SITLA


See [CURRENT.md](CURRENT.md) for active profiles and historical fixture boundaries.
https://sitla.frourio.com

This public repository contains the English SITLA Protocol **v0.25 design draft**:

- [Credential Direct Messages](pages/protocol-dm.md): opt-in DID inboxes, original signatures, delivery receipts and email notification without work or payment.
- [Online MCP circulation](pages/protocol-online.md): standard MCP/OAuth, public issuer DIDs, complete signed VCs, private vault and external trust-reference publication.
- [Content-Addressed Credential Hosting](pages/protocol-credential-hosting.md): immutable original hash URLs, independent CC0 and schema dependency pins, separate internal permissions, and public discovery by admitted schema hash.
- [Versioned Work Results](pages/protocol-work-result-versions.md): replace current work declarations while preserving each purchase’s adopted originals and validation contract.
- [Frozen Payment Schema Contracts](pages/protocol-payment-schema-locks.md): fixed schema originals and validators through completion, with independent stop/refund recovery.
- [Required System Credential Schemas](pages/protocol-system-credential-schemas.md): operator-generated, retained schema VCs required for settings, payment records and procedure-specific signed requests/responses.
- [Schema Credentials and Upload Validation](pages/protocol-credential-schemas.md): W3C schema-VC references, bounded upload-time validation and dependency disclosure checks; recipient verification remains independent.
- [Core](pages/protocol.md): identity, access, evidence, independent DID enrollment after key loss and external continuity.
- [Media References](pages/protocol-media.md): external URLs, content integrity and optional hosting; no media store is required.
- [Registration Lifecycle](pages/protocol-lifecycle.md): logout scopes, mandate withdrawal and registration deletion states.
- [Portable DID Document History](pages/protocol-did-history.md): holder-supplied key/revocation histories, dual-root transitions, rollback/conflict rules and comparison with did:webvh. New document contract implemented by the reference operator; public schemas, signed Node/Python vectors and a bounded history model are provided.
- [DID Identity and Registration](pages/protocol-identifiers.md): DID-only identity and service registration.
- [Portability and Disaster](pages/protocol-portability.md): local operation, preparedness and degraded assurance.
- [Proof Packages](pages/protocol-packages.md): external specifications, artifact distribution and execution.
- [Collection Agency](pages/protocol-collection-agency.md): seller receipt authority across paid profiles and work payments, capture-time price debt discharge and prospective withdrawal.
- [Conditional Payment Instructions](pages/protocol-conditional-payments.md): bilateral author-signed work results before release, refund and settlement instructions; captured-charge/deferred-transfer adapter and fixed expiry refunds.
- [Stripe Japan Adapter](pages/protocol-stripe-jp.md): optional provider/currency binding, provider limits and connected-seller payment entry.
- [Public Payment Wire Artifacts](pages/protocol-payment-wire.md): online schemas, signed assertions and evidence pages with Node/Python checks.
- [Portable Payment Records](pages/protocol-payments.md): operator-signed financial facts for both parties and independently usable evidence exports.
- [Marketplace](pages/protocol-marketplace.md): market-defined work and authorized payment handoffs.
- [DID PageRank Reference Calculation](pages/protocol-did-pagerank.md): experimental, verifier-selected proposition scoring with separate evaluator influence, positive/negative judgments and reproducible snapshots; not a deployed MCP capability or a Core requirement.
- [Wire Artifacts](pages/protocol-wire.md): minimum schemas, canonical records and public vectors.
- [Operator Profile](pages/protocol-operators.md): independent configuration and interoperability requirements.
- [SITLA Deployment](pages/sitla-operator.md): founding-operator values, not conformance requirements.
- [Commercial Model](pages/business-model.md): separate, informational business conditions.

## Virtual personhood: vision and operating guides

These informational documents describe owner-supported AI experiments and possible future institutions. They add no protocol requirement, reserved VC type, MCP capability or current legal status. The existing protocol profiles and published signature fixtures are unchanged.

- [A Society with Virtual Persons](essays/virtual-personhood-vision.md): public owner commitments, freely negotiated buyback, the economics of independence and a lifecycle including continued ownership and exit.
- [From Agent Experiments to Legal Recognition](essays/virtual-personhood-roadmap.md): evidence gates from the first external work cycle to reproducible operations and country-specific recognition proposals.
- [Initial Operations for an Owner-Supported Agent](essays/virtual-personhood-operations.md): a declaration template, existing generic VCs, authority, accounting, representatives, ownership transitions and shutdown.
- [Legal Design Notes for Virtual Personhood](essays/virtual-personhood-legal-design.md): distinguish current law, voluntary arrangements and legislative proposals; adapt registration, liquidation, supported decision-making, responsibility and political membership.

The website links to the vision from its home-page footer and exposes all four pages in a separate informational navigation group. New operators can use these guides without a virtual-person protocol extension. Examples are discussion material, not automatically enforceable contracts or financial products. The series' original text is CC0 under [LICENSING.md](LICENSING.md); linked third-party sources retain their own terms.

The application repository builds these Markdown sources into static pages through `vp run docs:build`. Relative links between these documents work on GitHub and are rewritten to their published routes during the HTML build. Generated Markdown copies are available alongside the HTML so a working draft does not misrepresent an older Git commit as its current source. Commit this submodule and publish its revision before publishing a parent revision that depends on it.

The protocol specifications are **CC0-1.0**. Anyone may implement, adapt and redistribute them commercially without permission or attribution. See [licensing scope](LICENSING.md) and [full license](LICENSE-CC0-1.0.txt). Software, legal policies, operator conditions and brand assets are outside that dedication. Shared protocol identifiers remain fixed; deployment origins, authorities, operational policies and fees are operator-specific.

Implementation assets: [CC0 schemas and vectors](artifacts/historical/wire-v1/), [Apache-2.0 byte reference](reference/README.md), [trademark policy](TRADEMARKS.md), and [royalty-free specification patent grant](PATENTS.md).

The word “draft” describes technical maturity, not repository visibility or confidentiality. Hosting visibility is controlled separately by the repository owner. Publicly accessible copies may be reused under their stated licenses. Publishing this draft does not mean that all proposed service features are deployed. The terms/privacy documents are complete operator policies, not stub protocol examples; the application’s hardcoded `/commercial` disclosure is maintained outside this repository.

## Verification

[Verification Status and Scope](pages/protocol-verification.md) is the inventory of the Node/TypeScript tests, the separately implemented Python verification path, mutation checks and TLA+ model checking. It maps each method to current and historical artifacts, explains the evidence each check establishes, and provides commands for reproducing and recording results.

Use [CURRENT.md](CURRENT.md) to select active admission profiles and the [reference README](reference/README.md) for individual library contracts. The docs repository runs its own CI. Published reports from other implementers can be added to the verification inventory with their source revision and covered profiles.

DID subjects are independent of an operator's domain. Export preserves original signatures; issuer acceptance/status, service-local state and contractual obligations retain their declared policies.

## Internal-use data permission

[SITLAシステム内部利用許諾 1.0](LICENSE-SITLA-INTERNAL-1.0.md) defines the limited permission for email registration credentials and other internal-use records. Identifier: `LicenseRef-SITLA-Internal-1.0`. It follows the service terms and privacy policy and grants no public reuse rights. Public availability and licensing are separate decisions. The reference operator issues configuration VCs with the SITLA internal-use license and validates the signed license/recipient metadata of supplied VCs. Public DID documents require CC0 and accept no recipient allowlist; a private DID-document upload is not supported.


The historical [complete-VC policy vectors](artifacts/historical/circulation-v2/credentials.json) contain 3 signed positive and 14 negative cases, including incompatible licenses, forbidden configuration/public policies, hidden SD-JWT structures, expiry, holder binding and allowlist tampering. The historical [complete-VC WebAuthn export vectors](artifacts/historical/circulation-v2/passkey-export.json) add 1 positive and 6 negatives. Node and Python independently check signatures, policies, manifests and the passkey approval; neither interprets opaque ciphertext or ZKP payloads. Historical SD-JWT suites remain regression checks only. The current MCP rejects that format.


## TLA+ protocol models

The seven [bounded TLA+ model families](formal/README.md) check protocol safety and selected progress properties, including weakened-guard counterexamples and permitted-behavior witnesses. [Verification Status and Scope](pages/protocol-verification.md#3-model-coverage) explains the scope of those model results; the model README provides exact bounds, assumptions and commands.


Public job requests use [JOB-1–7](pages/protocol-marketplace.md): complete CC0 originals in a private vault, a small summary index, original retrieval and ordinary DM contact and party-owned negotiation. Details, applicant conditions and arbitrary extensions are not lightweight-index/search fields. [MONEY-1–3](pages/protocol-payments.md) requires signed units throughout newly supported work/transaction VCs; current admission is JPY/0 only, with future currency support declared separately. Cached discovery is not availability, acceptance or payment authority. Participants verify original VCs and decide trust themselves; CC0 reuse and service liability are separate rules. The reference operator implements publication, summary search, original retrieval and ordinary credential DMs through its reviewed-operation flow. Deployment and independent protocol verification remain separate checks. [The request schema](artifacts/job-requests-v1/schemas/job-request.schema.json) and unsigned semantic/projection tests do not by themselves establish reference-operator or signature interoperability.


The public [job-request vectors](artifacts/job-requests-v1/vectors.json) are shared by Node (`tests/job-requests.test.ts`) and an independent Python verifier (`tests/verify_job_requests.py`, also run by `test:python` in CI): 2 positive requests, 29 negative requests and 4 altered projections. They check explicit JPY/0 units, integer/boundary amounts, licenses, calendar/expiry, issuer/subject binding and the index field allowlist. They are unsigned shape/semantic/projection examples; signature/root-authority interoperability and reference-operator conformance remain separate. The [operator document](pages/sitla-operator.md) maps the neutral vault/index to Cloudflare R2/D1; those products are not protocol requirements. Repeated intentional submissions from one applicant and any number of different applicants are allowed while the request is open/current. Only same-key transport retries are coalesced, and application/hiring/delivery never automatically unpublish.

## Public DID history and v3 money verification

[did-history-v2](artifacts/historical/did-history-v2/vectors.json) publishes four schemas, nine standalone signed verification cases, eleven rejection cases and five retained-state sequences. Node uses native ML-DSA verification; Python uses independent JSON/schema and ML-DSA code. The reference operator consumes the same vectors in its own tests. Standalone branches are not all simultaneously accepted states; the corpus includes a valid competing branch and a randomized, nonconforming re-signature to test context-dependent refusal without a sticky lock. Deterministic signing is tested separately. No private keys or seeds are published. The current method is `did:sitla:v2` with optional complete-successor-descriptor commitment; history/key profiles and native contexts have explicit version 2 identifiers. Frozen wire/1 remains historical component coverage.

[circulation-v3 subject vectors](artifacts/circulation-v3/vectors.json) add two positive and twelve negative cases for explicit JPY/0 units, verified by Node and Python in CI. These subject-only examples do not claim signature, provider or live issuance verification.

Current payment completion requires both unchanged author WorkResult originals under the policies and public job-ID list agreed at setup. Public CC0 job originals remain ID-retrievable after unlisting/expiry/revocation/closure, subject to explicit operator legal/safety removal notices. External payment is freely selectable. See [RESULT-1–4](pages/protocol-conditional-payments.md#8-bilateral-work-results).

Personal metadata inventory uses `list_credential_summaries`: held/issued copies plus explicitly DID-addressed internal uploads, excluding the global CC0 collection. Summary projections are discovery metadata, not VC proof; retrieve the original before relying on a claim.

The current breaking cryptographic profile is [SITLA-pqc/1](pages/protocol-pqc.md): ML-DSA-65 roots and operational/VC/evidence signatures, SHA3-512 evidence and commitments, did:sitla:v3, wire/2 and whole-VC/2. Browser passkeys, DPoP/PKCE, transport and provider dependencies retain the explicitly listed limits. E2EE, ZKP, DIDComm and optional confidential computation (MPC) are selected only by the parties; SITLA does not execute or verify those external schemes. See [the confidentiality boundaries and possible future secret-ballot use](pages/protocol.md#41-optional-confidential-computation). Old published signed corpora remain historical, not current admission formats. New history-v3 and complete-VC PQC fixtures have Node/Python coverage.

## Experimental proposition ranking

The [calculation](pages/protocol-did-pagerank.md) and [contest/input guide](pages/protocol-did-pagerank-events.md) keep anchors local to each verifier, permit multiple DIDs and predeclared lawful strategies, and distinguish free assertions from settled-work references. [Unsigned graph vectors and bounded exact Python arithmetic](artifacts/did-pagerank-v1/README.md) cover the baseline and a separately labeled DID-capped variant. Run `npm run test:pagerank`; `npm run benchmark:pagerank` measures a reproducible synthetic workload. Neither is a signed-input/financial adapter implementation, independent cross-language verifier, global social score or live contest claim.

- [Engine-independent schema semantics](pages/protocol-schema-semantics.md)
- [Retained DID history and checkpoints](pages/protocol-did-checkpoints.md)
