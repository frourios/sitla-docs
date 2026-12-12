<!-- SPDX-License-Identifier: CC0-1.0 -->
# Frozen Payment Schema Contracts

**Specification revision: 0.25. Profiles: `sitla-payment-schema-lock/2`, `sitla-payment-validation/2`, `sitla-payment-schema-recovery/1`. Draft.**

## 1. Freeze before accepting the procedure

A started work payment or conditional payment fixes the exact schema originals and validation profiles needed to complete its workflow. A newer system catalog applies to new contracts; it MUST NOT replace references or reinterpret an existing contract. The snapshot is included in the reviewed context covered by the holder's approval digest. The seller's acceptance/collection authorization also reviews the fixed contract.

New `create_work_payment` and `create_escrow` operations MUST use the current system catalog. Preparation exposes a candidate snapshot covered by holder approval; it does not start a payment or reserve the old version. Execution compares the approved snapshot with the current catalog before creating a purchase or opening Checkout. Any change fails with `payment_schema_reapproval_required`: prepare with a fresh idempotency key, review and approve again. The execution ToolRequest itself uses the current procedure schema. A pre-update preparation or approval is not grandfathered in.

A work agreement's historical schema metadata MUST NOT select schemas for a new payment. Every new purchase takes its own current snapshot, even for an old work agreement or a second purchase for the same work. Already-started purchase retries keep their original snapshot and cannot create another charge. Initial work creation also requires reapproval if its prepared catalog snapshot changes.

Only subsequent processing of an already-created purchase may use retained versions. Work requests and ordinary work-head updates use current admission. A work original may be reissued under the latest schema and selected for a new purchase without rewriting old evidence. Every purchase adopts its own immutable delivery/acceptance originals and hashes; no purchase follows later work-head changes. Authorization-first evidence submission requires an explicit matching `purchaseId` and that purchase's retained schema. See [Versioned work results and purchase evidence](protocol-work-result-versions.md). Standing seller collection authority remains independently checked; historic approval is not permission to choose old schemas for a new payment.

`payment_schema_locks` contains an immutable `(context_kind, context_id)` snapshot and its SHA3-512 canonical digest. `context_kind` is `work` or `purchase`; a WorkResult's existing `paymentContext.kind: escrow` maps to the purchase context. Attempts to overwrite the snapshot fail. Purchase/work originals retain a copy of the same metadata; the immutable registry is authoritative for subsequent verification. There is no automatic upgrade to the latest schema, including on idempotent retries.

The snapshot records:

- Exact schema VC type/procedure, secured-wrapper SHA3-512 content hash, portable definition URN and SHA-384 SRI reference. Retrieval URLs are unsigned hints and are excluded from the frozen binding. It does not embed copies of schema definitions.
- `validationProfile: sitla-payment-validation/2`, `schemaValidationProfile: sitla-upload-schema/2`, `systemSchemaProfile: sitla-system-credential-schemas/2` and `semanticsProfile: sitla-json-schema/2`.
- `resultProfile: sitla-work-result/2` and the applicable state profile: `sitla-conditional-payment/3` or `sitla-work-payment/1`.
- The agreed `sitla-payment-schema-recovery/1` terms: expire unpaid Checkout, cancel uncaptured authorization, refund the full original-method gross amount when captured but unremitted, and require manual reconciliation for remitted or uncertain transfers. No second collection from the buyer is authorized by recovery.

Money, parties, result licensing, result/performance digests, hold deadlines and collection permissions keep their existing independent bindings. The schema contract is additional signed review evidence; it does not change the signed subject format of historical public financial VCs or replace their existing approval attachments.

## 2. Retain the actual validators and schema originals

Dedicated transaction pins retain every referenced schema independently of ordinary user/dependency pins and current operator catalog entries. The operator or a participant closing a registration does not release these pins. They remain associated with the financial evidence retention lifecycle, including completed contracts; this is not a deletion of legitimately held evidence or a promise that legal removal cannot apply.

The reference Worker retains the bounded Draft 2020-12 validator in `schema-definition-v2.ts`, separately from the current-admission facade, with 16 KiB definitions, depth 16, 128 schema nodes and a 1,000,000-access work budget. The [bounded semantics](protocol-schema-semantics.md) is normative; no JavaScript package version is contractual. WorkResult/2 structural rules are retained separately in `work-result-v2.ts`, including the v1 JPY floor and bindings. New incompatible validators/state rules require new profiles and retained dispatch handlers, not changes to the interpretation of these identifiers. An unavailable/unsupported profile pauses execution; it is never treated as the newest supported profile.

Referenced originals are loaded by their fixed hashes, checked against the persisted operator registry, authenticated with their retained issuer authority and checked against the exact SRI pin and fixed bootstrap. The latest schema generator is not used as a substitute. A newer operator root can issue later service records against an older retained schema when its unchanged structural contract permits it; this does not automatically establish institutional trust in the new root.

## 3. Requests, responses and results

The snapshot includes WorkResult, collection authorization, conditional instructions, payment event records, and procedure-specific ToolRequest/ToolResponse schemas for the applicable payment operations and reads. Generic preparation/execution retain their exact `prepare_operation/<operation>` and `execute_operation/<operation>` purposes. The server resolves the participant's work/purchase from the original arguments or its own saved prepared operation. It never accepts a caller's arbitrary hash as the transaction's required schema.

For an already-started purchase, subsequent preparation and execution use the fixed request schema and the retained validator. Initial payment execution requires current request schemas and a still-current approved snapshot. Responses and follow-up operator-issued financial VCs use the corresponding fixed schema. Delivery/acceptance VCs must use the fixed WorkResult schema; a newer catalog reference for that same transaction is rejected. Explicit purchase-bound work-result submission uses the archived parties and fixed schema. Generic new work/custody admission does not infer an old schema from the last purchase; historical originals remain readable. Actual result admission still checks role, counterparties, amount, currency, performance digest, contract context, original policy and bilateral completion.

Historical retrieval, signature checking and export do not rewrite originals. A valid old signature alone still does not establish current status or authorize a payment. Clients should use the stable generic prepare/execute workflow for retained procedures and obtain the transaction's required references rather than blindly fetching the latest catalog entry.

## 4. Participant discovery and emergency status

Authenticated, direct-session MCP:

```json
{
  "tool": "get_payment_schema_contract",
  "arguments": {
    "context": { "kind": "purchase", "id": "019b0000-0000-7000-8000-000000000001" }
  }
}
```

This read returns `lock`, `lockDigest`, `profileStatus`, `unavailableHashes`, permanently `stoppedHashes`, and the latest native `recovery` record. A work lookup reports no payment schema lock; query an explicit purchase ID for its fixed contract and adopted `workEvidence`. Only the recorded buyer/seller can obtain the contract; a claimed DID or unrelated purchase ID does not authorize disclosure. Discovery does not mutate money or automatically select another version. This emergency read uses current independent request/response schemas, so the stopped payment-specific schema need not be available to inspect recovery status.

Preparation's reviewed context and conditional-payment terms also expose the snapshot. Work purchase summaries link to the participant-only contract tool. To create a result/request VC, select the matching type and procedure from the returned fixed `schemas` and copy its exact `credentialSchema` before signing. Generic `get_system_credential_schemas` continues to describe defaults for new contracts.

## 5. Stop and refund without a replacement schema

Legal/infrastructure suppression overrides transaction pins. The schema's canonical body is redacted behind its terminal tombstone; pins cannot restore it or reupload its bytes. Before withdrawing pins, the host queues affected actual purchases for serialized reconciliation. Existing funded-purchase alarms and provider webhooks also reconcile them. A stopped schema or explicit revocation blocks ordinary completion; the server does not fabricate an original, reuse a hidden definition copy, or issue a normal completion VC under a newer schema.

Temporary vault/provider failures, missing metadata and unsupported validators pause and retry where possible. They are not by themselves evidence of legal suppression and do not trigger an automatic refund. Recovery requires a known permanent stop and the known recovery/state profile. If those recovery rules themselves are unknown, retain the money state for operator reconciliation instead of applying new rules.

| Independently observed provider state | Recovery action |
| --- | --- |
| No Checkout/payment yet | Stop the reservation; do not create a new Checkout |
| Unpaid open Checkout | Expire Checkout; no capture or refund |
| Uncaptured card authorization | Cancel the existing intent with a stable idempotency key; confirm cancellation |
| Captured gross charge, no remittance and no uncertain transfer intent, no dispute/partial external refund | Return the full gross amount to the original payment method with a stable idempotency key |
| Refund pending | Keep `refund-pending`, retry/reconcile the same refund; do not report completed until confirmed |
| Transfer observed or an earlier transfer request has an uncertain outcome | `manual-review`; no new transfer or automatic refund that could credit both parties |
| Dispute, partial external refund, failed refund or mismatched provider facts | `manual-review`; reconcile the existing provider records and contractual obligations |

A transfer intent is durably recorded behind an atomic active-schema fence before the external transfer call. Stopping a schema prevents a new permit, including when retrying an existing intent. An already committed provider call can race a later legal stop; the coordinator reconciles its actual result and treats an uncertain outcome conservatively. It does not assert that a schema stop can roll back a provider action atomically. Operator reconciliation uses the recorded provider/idempotency references to establish outcomes, arrange any required reversals/refunds through the provider, and preserve supporting evidence; the generic schema-read tool grants no override or money-moving authority.

The buyer's already confirmed captured-price discharge is not silently changed to unpaid, and recovery never authorizes a second collection. A pending/failed refund is not represented as a completed refund. Ordinary completion and seller debt obligations remain distinct from the buyer's refund and from any statutory rights.

## 6. Native recovery evidence and migration

Recovery must remain possible when a required VC schema has been legally removed. The operator therefore signs a **non-VC** `PaymentSchemaRecoveryRecord` under `sitla-payment-schema-recovery/1`, containing the fixed-contract digest, stopped hashes, actual action/state, provider references, capture confirmation, time and predecessor digest. It is not a substitute WorkResult, payment-completion VC, provider signature or schema-validation success. `payment_schema_recoveries` retains the latest record; `payment_schema_recovery_events` retains the signed transition history. Repeated identical reconciliation does not create duplicate money effects. Both parties receive the existing primary/independent-route state notices where available, with retries; SMTP acceptance does not prove reading.

If an operation has already produced a result but its frozen response schema is unavailable, the service does not silently issue a latest-schema ToolResponse. It explicitly returns `responseCredentialUnavailable` with a native `PaymentSchemaResponseUnavailable` receipt binding the original result digest and outcome. This transport receipt is not a normal completion VC and does not justify retrying a money effect with a fresh operation ID.

Apply `0019_payment_schema_locks.sql` and `0020_payment_schema_recovery_audit.sql` with the Worker/client changes. Migration does not invent historical start-time snapshots. A pre-feature funded payment without a lock is `legacy-unversioned`; ordinary work/conditional monetary processing fails closed with `payment_schema_lock_required` and requires explicit financial/operator reconciliation. This does not automatically refund or relabel such payments, nor modify their existing evidence or provider obligations. Participant discovery remains available for identifying that condition. Old archived originals remain readable under their original policy.


## 7. Revocation of adopted work evidence

Reissuing a work declaration, revoking an already-adopted WorkResult or deleting its ordinary custody/shared-hosting copy does not change purchase evidence or stop completion by itself. The purchase retains its original/hash/validation contract and does not reselect work heads or demand a current-unrevoked hosting row. This preserves the adoption decision without asserting present-day validity. For authorization-first purchases with missing evidence, explicit purchase-scoped submission must still use the start-time schema before capture. Legal loss of an actual retained original and required-schema suppression remain stop/reconciliation conditions. See [the evidence lifecycle and exceptions](protocol-work-result-versions.md#5-revocation-and-ordinary-deletion-after-adoption).


## System-schema suppression boundary

Only privileged legal-order suppression can stop operator-generated system schemas. Ordinary issuer-request, registration revocation and catalog updates cannot trigger this recovery path. The portable definition tombstone prevents another wrapper or a regenerated catalog entry from bypassing the stop. This zero-user `/2` cutover does not reinterpret persisted `/1` snapshots; unsupported snapshots pause pending explicit offline reconciliation.
