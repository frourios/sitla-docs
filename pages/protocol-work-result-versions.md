<!-- SPDX-License-Identifier: CC0-1.0 -->
# Versioned Work Results and Purchase Evidence

**Specification revision: 0.25. Reference application behavior. Draft.**

## 1. Separate work versions from purchase decisions

Delivery/acceptance originals remain `urn:sitla:credential:WorkResult:2`. This profile does not rewrite signed originals or change the WorkResult subject wire format. A work original still identifies `paymentContext: {kind: work, id: workId}` and its original parties, role, amount, currency, job IDs, terms/performance digest and agreed licensing.

For work agreements, `add_work_record` with `phase: result` and no `purchaseId` admits a newly author-signed VC under the current WorkResult schema. Each role has its own append-only `work_result_versions` history and `work_result_heads` selection. A new original advances that role's work head; old originals, authority evidence and recipient copies remain. Replaying an already-known original does not roll a head backwards. A change by one party does not overwrite the other's declaration or imply agreement with it.

Current work admission never infers a retained schema from the most recently created payment. `get_work` uses current request/response schemas and exposes a bounded recent `resultVersions` metadata window plus its existing paginated work-record history. Old originals remain readable under their original access/retention rules; a historical signature does not grant new-payment eligibility.

## 2. New direct work payments

`create_work_payment` requires the current payment schema snapshot at execution, even for an old agreement. Select both current work heads and require their exact WorkResult references to match that snapshot. Both declarations must refer to the same performance digest; changing only one declaration or leaving the other on an old schema cannot authorize a new payment.

Preparation exposes `workEvidence` (roles, VC IDs, original hashes and secured-record digests) and `workEvidenceDigest` in the holder-reviewed context. Approval covers that selection. A head change before execution fails with `work_evidence_reapproval_required`; use a fresh preparation/idempotency key and approve again. Schema changes independently fail with `payment_schema_reapproval_required`. Previously prepared direct payments without the new evidence selection require fresh approval.

Before opening Checkout, commit `workResultSelection` into the purchase original and materialize immutable `purchase_work_results` bindings. Each binding retains:

- The exact secured VC original and its issuer authority via its independently retained vault document.
- `contentHash`: SHA3-512 of the UTF-8 compact JWS bytes, compatible with hosted-original hashing. This is separate from `securedDigest`, the existing canonical secured-string digest.
- The original schema reference (including its SRI pin), validation profile and the purchase's immutable schema-lock digest. Engine/state profiles and actual schema originals remain in that fixed schema contract.
- Role, work/purchase identifiers, admission operation and evidence origin.

Retries and financial reconciliation use these purchase bindings, never mutable work heads. If interruption occurs between reservation and materialization, recover only the purchase's committed `workResultSelection`. A missing selection is not reconstructed from today's work heads. Updating a work VC, closing a registration or removing an ordinary custody copy does not change adopted purchase evidence. Vault collection treats version history and purchase bindings as independent retention roots.

## 3. Authorization-first purchases

A `card-authorization` purchase fixes its schema contract at creation but may initially have no delivery/acceptance evidence. No capture or transfer may proceed without a complete compatible bilateral pair.

To submit evidence specifically for that already-started purchase, prepare and approve:

```json
{
  "operation": "add_work_record",
  "arguments": {
    "workId": "019b0000-0000-7000-8000-000000000001",
    "purchaseId": "019b0000-0000-7000-8000-000000000002",
    "phase": "result",
    "record": { "secured": "<author-signed compact VC JWT>", "authority": {} }
  }
}
```

The authority placeholder above must contain the normal authenticated issuer authority. Fetch the exact WorkResult and request/response references from `get_payment_schema_contract` for that **purchase**. The VC's subject still binds the work; the signed MCP arguments and holder approval additionally bind the purchase selection. Both IDs must match the archived transaction, and only its recorded work parties may submit their own role. No implicit “latest purchase for this work” routing exists.

The purchase coordinator serializes admission with capture/reconciliation. It verifies the author, subject, role, work terms, amount, policy, performance and the purchase's frozen schema/validator. It may accept that retained version after the default catalog advances. A mismatched peer performance digest or replacement of an already-fixed role is rejected. Accepted purchase-scoped versions enter work history but do not advance the current work head. The caller may separately submit an eligible current-schema original as a normal work-head update.

Once a role's evidence is adopted, it is immutable. Subsequent capture and settlement use exactly those originals. For compatibility, capture/reconciliation may finalize a still-missing pair from current work heads **only when** both match the purchase's original frozen schema and any already-fixed role. It never substitutes newer-schema evidence for an old purchase. Explicit purchase-scoped submission is required when current work heads have advanced incompatibly. Normal work-head updates alone do not automatically capture money.

## 4. Discovery, migration and stopping

Participant-only `get_payment_schema_contract {context:{kind:purchase,id}}` returns `workEvidence` with adopted originals, original hashes, schema references, validation profiles, lock digest and origin. Work-context discovery reports no payment lock; use an explicit purchase ID. Neither discovery nor `get_work` captures funds.

Deploy `0021_work_result_versions.sql` with the Worker/client changes. It seeds initial work history/heads from existing immutable work results and preserves those exact shared originals for already-started work purchases that have a schema lock. Migrated evidence is marked `migration-shared-original` and `historical-admission-unrecorded`; unknown historical validation metadata/raw hashes are not invented. Its original bytes and secured digest remain unchanged, and its actual original hash is derivable on retrieval. Ordinary processing still validates compatibility with the known frozen contract. Missing locks, incompatible evidence or unknown profiles pause processing for explicit reconciliation; migration does not retroactively declare admission success, replace evidence or charge/refund anything.

Evidence retention follows existing financial/privacy requirements and does not override legal suppression. Fixed schema unavailability/unsupported validation blocks admission and ordinary money effects under the [stop/refund and reconciliation rules](protocol-payment-schema-locks.md). Work reissuance is not a bypass for a stopped schema in an existing purchase. Generic custody/upload of an old work VC is not the purchase-scoped admission operation; retained copies remain historical evidence.

## 5. Revocation and ordinary deletion after adoption

Adoption records a financial decision made with a specific original. For an already-adopted role, later work-head replacement, issuer revocation of that WorkResult, custody-copy deletion, CC0 pin release or authorized internal-hosting withdrawal MUST NOT change the purchase binding or block ordinary completion merely because of that action. Financial processing loads the independently retained original, checks its recorded hash and fixed schema/validation contract, and uses the adopted bilateral pair. It does not require the original to remain hosted or currently unrevoked in the mutable custody/hosting indexes, and does not read the latest work heads to replace an adopted role.

This treatment preserves historical evidence; it MUST NOT present a revoked VC as a currently valid qualification or admit it to a new payment automatically. WorkResult revocation itself does not invoke cancellation/refund or withdraw separate collection authority. The existing financial authorization, dispute, cancellation and refund procedures remain applicable.

| Action after reissuance | Already-adopted purchase evidence | Effect on ordinary completion |
| --- | --- | --- |
| Replace a work head with a latest-schema VC | Original, authority, original hash, schema reference and validation profile stay fixed | Continues using the adopted pair |
| Revoke the old WorkResult in custody/hosting indexes | Historical original and binding remain; current status is separate from the adoption decision | Revocation alone does not block capture or remittance |
| Remove an ordinary custody copy or release a CC0 pin | Independent version/purchase retention prevents ordinary vault collection of financial originals | Hosting/custody availability is not a completion condition |
| Stop internal shared hosting with authorized deletion | Public/shared retrieval may stop; retained financial copies are not recalled | Continues using independent purchase evidence |

CC0 pin release removes only the caller's pin; other pins can keep the shared original available. It is not a right to delete every CC0 copy. Internal hosting withdrawal likewise does not erase independently retained financial records.

For authorization-first purchases with a missing role, there is no adopted declaration for that role yet. Reissuance does not satisfy it with a newer schema and does not erase any already-adopted peer. Submit the missing author-signed original with explicit `purchaseId` under the start-time frozen schema. Until both compatible roles are fixed, capture/remittance remain blocked. Once fixed, the same revocation/ordinary-deletion rules above apply.

Legal suppression that actually makes a retained financial original unavailable, original corruption/storage failure, and permanent suppression of a required schema are separate conditions. Never silently replace the evidence or validation version. Unavailable original evidence pauses processing for reconciliation; it does not by itself prove a permanent schema stop or authorize automatic refund. Permanent schema suppression follows the documented schema-stop recovery policy. Ordinary work updates/revocation/pin operations cannot be used to trigger that recovery path or bypass a legal stop.


## Revocation is not a payment instruction

Agents MUST show the reviewed notice before revocation: revoking or deleting an adopted WorkResult does not stop payment or cause a refund. Use cancellation, dispute or refund workflows. The purchase retains its original adopted evidence independently of later work-head updates.
