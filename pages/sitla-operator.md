# SITLA Operator Deployment

*Frourio-operated service configuration; informational, outside protocol conformance.*

**Date:** November 14, 2026. A published document does not assert that an unshipped build is deployed.

Current cryptographic admission is defined by [Post-Quantum Cryptographic Boundary](protocol-pqc.md): ML-DSA-65, SHA3-512, history/4, wire/2 and whole-VC/2. Historical artifacts retain their original profiles.

## Identity and endpoints

| Setting | SITLA value |
| --- | --- |
| Operator / origin | SITLA / Frourio, Inc. — `https://sitla.frourio.com` |
| MCP | `/mcp` |
| Discovery | `/api/protocol/operator`, `/api/protocol/policy`, `/.well-known/oauth-protected-resource`, `/.well-known/oauth-authorization-server` |
| Public signing keys | `/.well-known/jwks.json` |
| Stripe ownership authorization | Standard Connect OAuth; `/stripe/connect/oauth/callback` |
| Terms / privacy / commercial disclosure | `/terms`, `/privacy`, `/commercial` |
| External party identity | Holder-controlled DID; no public account address |
| Documentation | `https://github.com/frourios/sitla-docs` |
| Pinned raw documents | `https://raw.githubusercontent.com/frourios/sitla-docs/<commit>/pages/<file>.md` |

## Online capability target

The application implements the [Online MCP Adapter](protocol-online.md): email/consent enrollment followed by user-held root binding, DID challenges, WebAuthn, OAuth/DPoP, signed mutations, credential custody/export, read-only scoped mandates, lifecycle barriers, external-reference profiles, bilateral work terms, Stripe payments and portable payment observations. Runtime discovery is authoritative. Users retain all root/operational private keys.

**No lost-key account recovery is offered.** There is no recovery reviewer registry, operator recovery approval, waiting/restriction workflow, recovery transparency endpoint or operator-issued identity-continuity VC. The same verified notification email can create independent accounts; it does not authorize access to an earlier account. Old custody, sessions, mandates and reputation are not transferred. Back up keys and exported originals independently. Arbitrary issuers may attest DID continuity; external verifiers decide whether to accept it for their own purposes.

| Parameter | Value |
| --- | --- |
| Normal session lifetime | 3,600 seconds |
| Login/approval challenge lifetime | 300 seconds |
| Email enrollment/notification OTP | 600 seconds; five failed attempts |
| Read-only mandate maximum lifetime | Seven days; no subdelegation or payment mandates |
| Deletion cancellation grace | 86,400 seconds |
| Independent notification-route replacement delay | 86,400 seconds |
| Stripe OAuth intent / verified proof | Up to 600 seconds / up to 300 seconds within the original intent |
| Stripe securing | Provider code exchange plus state/browser binding and a fresh new-account signed completion |
| Media | External HTTPS references only; no hosting, fetch, proxy or automatic embed |
| Payments | Stripe, JPY; provider-limited card authorization is not legal escrow |
| Commercial fee | See [Commercial Model](business-model.md); not a protocol constant |

The operator has its own public ML-DSA-65-root DID with a root-authorized ML-DSA-65 issuance key and dual-root rotation evidence. Its ML-DSA-65 root and issuance secrets live in protected Durable Object storage, without an HSM or a whole-service PQC claim. Current native credentials/evidence use SHA3-512 as specified in [the cryptographic boundary](protocol-pqc.md). Peer E2EE, ZKP and DIDComm are selected by the parties and are not selected or verified by the operator; inter-operator migration remains unsupported.

## Stripe configuration and rebinding

Use a Standard account owned and authorized through Stripe OAuth. Enable Connect OAuth in the Stripe Dashboard; configure the public test/live client IDs and exact callback addresses for the relevant environment. The test client ID does not configure production. Production uses the HTTPS callback shown above; local Sandbox testing uses the separately registered `http://localhost:5173/stripe/connect/oauth/callback`. Secret API/webhook keys remain operator secrets.

The holder approves starting authorization, confirms the target SITLA account in the browser, logs in/consents at Stripe and then approves completing the exact provider/current-binding pair in MCP. Merely entering an account ID, seeing a return page or receiving a platform-generated onboarding link is not ownership verification. The current service does not offer Express-account login-link shortcuts.

One active association is enforced per provider/mode and per SITLA account/mode. Rebinding deactivates the old association, retains its historical row and records a provider-only binding credential. Existing transaction parties, approvals, terms and destinations remain unchanged. Old SITLA access and credential acceptance are not restored. Stripe deauthorization disables subsequent association/use and invalidates outstanding proof epochs.

## Closure, retention and release checks

Deletion immediately stops normal use. A private sender-bound case capability supports status and retained payment-record export for 30 days. Cancellation during the declared grace requires the enrolled notification route and fresh holder authorization; it restores neither sessions nor mandates nor publication. Financial/work evidence, status and binding history remain subject to existing obligations, disputes and applicable retention rules. Statutory privacy requests use the published contact route and do not restore login authority. Counterparty/external-issuer/media-host copies remain outside the deleting account's erasure scope.

Before enabling capabilities, run Worker/SMTP tests, actual Sandbox Standard OAuth code exchange, card authorization/capture/refund and bilateral evidence export, then publish matching metadata. Production reset/deployment remain separate operator actions. Other operators choose their own origin, infrastructure, provider, securing profiles, policies, timings and branding; these deployment values and commercial fees do not constrain Core conformance.

## Conditional payments

The optional `sitla-conditional-payment/3` adapter collects a JPY card charge on the Japanese platform and defers its seller transfer. Enable it only with manual platform payouts and sufficient refund liquidity; never pay out or spend outstanding held balances. No global Stripe setting is changed by MCP. Holding duration is explicitly selected at payment setup, from 1 hour through 30 days, without a default. Seller collection approval binds that duration. Confirmed automatic capture starts the period; delayed observation never resets it. The deadline refunds the full gross amount unless a prior decision or provider block applies. There is no 24-hour seller-acceptance restriction. Stripe Checkout has a separate 24-hour payment-page validity from page creation; draft negotiation has no such deadline. On buyer-authorized settlement, the current commercial split is 20% operator / 80% seller. This is not legal escrow, segregated custody or work-quality certification. See [the profile](protocol-conditional-payments.md).

The conditional-payment adapter uses transaction-specific seller agency (`sitla-collection-agency/1`), not a blanket delegation inferred from connecting Stripe. No Checkout session exists until the seller's signed collection authorization. Under the operator's collection agreement, valid Stripe capture discharges the identified buyer price debt; buyer notification, seller acceptance and actual net remittance are separate stages. The operator retains its seller remittance obligation and does not re-charge the buyer because of remittance failure or insolvency. Settlement additionally requires a buyer-signed inspection confirmation and accepted-performance digest. Full agency and original approval evidence is retained for both parties, including permitted post-closure export. Financial-law classification and production provider contracts require independent assessment; this document does not assert a registration exemption.

## Work payment collection

The [Collection Agency](protocol-collection-agency.md) profile covers direct/card-authorization work and conditional work. Seller work acceptance includes explicit collection consent for that buyer, budget and funding mode. New payment requests acknowledge capture-time discharge. Withdrawal blocks new reservations; already reserved transactions keep their original authority, conditions and destination. Valid capture settles the buyer price debt independently of seller remittance; retries never create a second buyer charge. Direct receipts are financial facts, not inspection or quality certification. Public seller profiles consist solely of self-issued external trust references and are free; requests for additional information or credentials are ordinary work.

## Connected seller payments

All new payment paths require seller Stripe connection before collection. Discovery, negotiations and work acceptance remain available before connection. [Stripe Japan](protocol-stripe-jp.md) is the canonical source for payment entry. No special pre-connection-collection legal approval gate remains. Historical collected obligations and payment records remain serviceable. See [Verification Status and Scope](protocol-verification.md) for the application, public-vector and model checks.

The Core REC-6 summary is implemented by authenticated `get_counterparty_payment_history` for accepted work and seller-authorized purchases. It returns signed flags and aggregate recipient-provider dispute statuses with partial/unknown coverage; old identities, Stripe IDs, amounts and case files are excluded. Current work bindings and frozen purchase destinations have distinct scopes. No public reputation registry, historical backfill or read-mandate access is offered. See [the request, access rules and response meanings](protocol-payments.md).

Before starting conditional work, show [the key-loss table](protocol-conditional-payments.md), including the risk that buyer key loss prevents release even after delivery. Users must back up/export independently. Neither operator support nor a new Stripe association overrides the old party's missing approval. Public payment artifacts test synthetic bytes; private Worker/Stripe tests are not publicly reproduced by them.

For production webhook configuration, subscribe the platform endpoint to `charge.dispute.created`, `charge.dispute.updated`, `charge.dispute.closed`, `charge.dispute.funds_withdrawn` and `charge.dispute.funds_reinstated`, alongside the existing payment/refund events. The local/GHA Stripe CLI listener subscribes to these too. Connected-account dispute notifications are outside this platform-charge adapter and are ignored. Latest platform dispute/payment/captured-charge API observations, not the event's embedded status, feed retained aggregates. Delivery/API failures remain retryable. No read-time backfill or complete prior history is claimed.

## Credential vault and online transport

The current [online profile](protocol-online.md) uses MCP/OAuth/DPoP with signed tool request/response credentials and `SITLA-vc-jwt/2` complete-VC circulation. OAuth issuer and callback/resource URLs remain HTTPS. Discover the operator DID through `get_operator_identity`, then pin or independently accept its root; discovery alone is not trust.

Exact signed originals, approvals and paid snapshots use the private `VC_VAULT` R2 bucket. D1 retains indexes, public projections and transaction controls; Durable Objects retain sessions, replay and issuance authority. This R2 vault is not media hosting and exposes no public bucket URL. Operator-side custody is readable to the service, not end-to-end encryption from the operator.


## Payment entry

The provider adapter defines connection eligibility and the next steps before payment. See [Stripe Japan payment entry](protocol-stripe-jp.md) for the current deployment's exact workflow, amounts and fees.


## Public request specification status

The v0.24 [public job-request requirements](protocol-marketplace.md) specify publication, summary-only search, R2 original retrieval and ordinary DM contact. They also require explicit JPY/0 units in all newly supported money-bearing work VCs, with future currency support declared separately. The reference operator implements publication/retrieval and DM operations and explicit units for the supported money-bearing issuance paths. Implementation and local verification do not claim deployment. Detailed request text, eligibility and arbitrary extensions belong in R2 originals, never the D1 search projection. Participants independently verify full originals and choose trust; cached discovery and advertised terms are not current availability, a contract or a payment instruction.


## Cloudflare storage mapping for public requests

The provider-neutral private original vault in JOB-3 maps to a **private Cloudflare R2 bucket** in this deployment. Exact signed request/application VCs, issuer authority and detailed bodies stay there. The lightweight index/control store maps to **Cloudflare D1**: immutable original references/digests, public summary, money/expiry metadata, publication state and minimal application-routing/idempotency records. Do not copy request `details`, `eligibility` or `extensions` into D1 or its search indexes. Retrieve a published CC0 original through the authenticated/admitted operator endpoint backed by R2; do not expose the bucket or unrelated private credentials. R2/D1 are deployment choices, not protocol requirements. Worker integration tests cover original retrieval, omission of detailed fields from discovery, multiple submissions and authoritative admission checks.

No application, hiring or delivery event automatically unpublishes a request. Multiple people and repeated intentional submissions from one person are supported by the specified workflow; a still-valid application VC may be reused under a new submission key. Only the same-key transport retry is coalesced. Publication ends on the requester's explicit unpublish, expiry/revocation or separately authorized safety/account policy, not an application-count threshold. Each resulting work agreement remains independent.

## DID History Adoption

The implemented public DID-document contract is [sitla-did-history/4](protocol-did-history.md), including the required CC0 metadata, embedded complete scoped key histories and dual-root transition evidence. The Worker publishes the history container, validates native ML-DSA chains and dual-root transitions, and retains authenticated heads and sticky conflicts in the serialized account Durable Object. `verify_did_document` reports verification and acceptance separately; `update_did_history` requires holder approval and preserves the current account grant. Holder `rotate_identity` requires the full dual-signed transition path and the new account authorization. Operator rotation automatically extends its public document. Root-only legacy documents are refused. The existing HTTP request ceiling is 512 KiB; larger presentations fail explicitly rather than being truncated. Implementation does not imply production deployment. Existing operator-specific continuity records remain separately verified evidence and cannot be relabeled as general DID-root transitions. Neither ordinary key rotation nor third-party continuity VCs restore lost user accounts.


## Public Request Operations

The reference operator uses private R2 originals and a D1 `job_requests` projection table. Dedicated application APIs and the `job_applications` table are removed. Publish/stop use holder-reviewed mutations. Publication explicitly enables DM reception atomically, preserving email preferences. D1 guards reject disabling/deleting reception preferences while an effective seller profile or current request remains published; public queries also require enabled reception. Unpublish first. Expired/revoked/stale-DID publications and account closure cease to qualify. Ordinary DM quotas and sender blocks apply; no automatic reply is promised. Search matches summary only. Parties negotiate through DM or external channels and choose payment separately. The operator stores only opaque agreement digests in new work-payment contexts, not work-term bodies. DM, negotiation, hiring and delivery never close a listing or release funds. Existing vault/DM retention and deletion rules apply; this introduces no application retention. Migration unpublishes old opt-out listings instead of enabling reception without approval.

Current money-bearing conditional instructions and collection-authority VCs explicitly contain `currency: JPY` and `currencyExponent: 0`. Their updated public subject schemas are in `artifacts/circulation-v3/schemas/`; frozen older schemas/fixtures remain component history, not current issuance contracts. Work and conditional-payment entry arguments also require the explicit exponent.

This empty-service cutover uses a new operator signing-object namespace (`operator-signing-history-v2`), so the operator bootstraps a new root rather than advertising old document snapshots as the new format. Consumers must independently pin the new operator DID. No production state is changed by editing or testing this repository. Account DID changes use a durable intent resumed before account access; conditional D1 updates advance binding/session epochs once and recover the matching DO identity and private registration state after an interruption. Final account deletion removes the new request/application index rows under the existing deletion transaction; it introduces no extra retention period.

## Reviewed history and admission profiles

The active identity/history cutover uses descriptor version 3 (`did:sitla:v3`), `sitla-key-history/4` and `sitla-did-history/4`, with Pure ML-DSA native contexts (deterministic or hedged signing) `SITLA/root/4` and `SITLA/continuity/4`. The public DID endpoint emits only operator-facing series plus transition proof dependencies. Other series stay in the holder's private presentation. The canonical document budget is 192 KiB within the 512 KiB HTTP ceiling; oversized histories fail explicitly. `scripts/wallet.ts init <private-file> [next-descriptor.json]` accepts an optional complete public successor descriptor commitment; no future private key is uploaded. Existing roots from earlier profiles are not silently migrated.

Application admission uses rolling-hour technical limits of 20 committed submissions per applicant account and 100 across each requester's inbox, checked in the same D1 insert as expiry/state/ownership. Time-window indexes support those queries. Existing submission retries use their old operation identity without another quota debit. There is no lifetime applicant/request business cap, and no email-identity deduplication or Sybil-resistance claim. These limits are published in capability metadata and configured in `config/jobs.ts`. New-account flooding can evade sender limits but still shares the target inbox limit. Deleting or closing a listing does not reset application history; ordinary account deletion retains its existing semantics.

## Result and public-original retention

The reference operator keeps `published_job_originals` outside account/listing deletion. Private R2 original pointers are independently retained; the public ID endpoint serves only previously published CC0 originals, including after unlisting/expiry/revocation/closure. D1 `payment_results` pins one issuer original per payment context/role and stores recipient copies atomically. Both issuer policies and exact `jobRequestIds` are validated before financial completion. Conditional transfer, direct automatic-capture Checkout and explicit card capture enforce the result-pair gate. Recovery preserves original evidence and stable provider keys, never asks for post-payment issuance, and exports retained result attachments even after closure. The supplied ID may be the signed VC ID or its publication UUID. Source IDs are unique in the public archive. Maximum references: 20; signed result JWS: 64 KiB; JSON-serialized authority: 256 KiB, independently bounded; standard HTTP/canonical budgets also apply.


### Administrative archive removal and DM admission

The operator-only maintenance command is `vpx scripts/remove-job-original.ts --remote <publication-uuid> <reason>` (prints a plan). Add `--apply` only for an authorized production action. CF CLI does not provide a local equivalent for its D1 query endpoint; local tests invoke the shared maintenance function against isolated SQLite/R2 fixtures. No MCP/user operation grants this administrative capability. `removePublishedJob` and the CLI share the atomic D1 tombstone/unlisting plan. R2 deletion follows; interrupted deletion remains blocked and the same command resumes it. Run migrations before use. Reasons are fixed enums; case narratives stay outside public records. The command deletes the archive body, not every separately retained evidence copy or backup. All ordinary hosted retrieval/storage refuses the removed issuer/id, so private pointers and generic uploads cannot bypass public removal. Deployed application changes do not by themselves execute any removal.

HTTP returns 410/451 plus an ML-DSA-65 `signRecord` service notice and public operator grant/history. MCP propagates the same notice through its structured error across Durable Object RPC; it is not issued as an original VC. The canonical digest is `digest(original.secured)`, SHA3-512 over the canonical JSON string, matching the published archive digest. No user-controlled allegation is placed in a header or signed notice.

Receivers configure `requiredIssuers` and senders discover it via `get_dm_reception_policy`; admission proof signature/subject/license checks precede storage and quota charging. D1 atomically compares the snapshotted policy together with enabled/block/quota guards at delivery, rejecting a changed policy. Defaults preserve the previous open-inbox behavior; existing published profiles stay reachable under the declared admission conditions.
