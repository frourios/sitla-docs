<!-- SPDX-License-Identifier: CC0-1.0 -->
# Credential Direct Messages

**Specification revision: 0.25. Profile: `sitla-credential-dm/1`. Draft.**

*A DM delivers a signed credential. It does not create a job, charge money or approve its claims.*

## 1. Scope and trust

**DM-1.** A participating operator MAY provide an opt-in credential inbox on the [online MCP profile](protocol-online.md). Mutations use ordinary holder-approved operations; transport remains MCP/OAuth/DPoP with request/response credentials. DM permissions are independent of marketplace publication, Stripe, receipt-collection authority and work contracts. The initial profile requires direct sessions and grants no DM access through read mandates.

A sender supplies a supported, complete issuer-signed credential and its root authority. The operator checks the signature over the entire original, its signed licenses and the exact recipient DID permission. Invalid/revoked/expired originals fail; unknown external status stays indeterminate. Institutional authority, truth, legitimacy and the recipient's acceptance remain independent decisions. The reference rejects unsupported opaque formats, SD-JWT, disclosure-path arguments and unattended holder-key binding rather than stripping claims or binding.

**DM-2.** The signed subject MUST identify the sender's current DID, or the sender MUST be the issuer and the signed subject MUST identify the recipient DID. This permits a holder to forward its own credential, self-issued requests, and an issuer's direct delivery to its subject. It does not provide arbitrary third-party courier authority. A received credential's issuer need not be the sender. The sender's authenticated registration and original issuer are reported separately.

Schemas and commercial meanings are market-defined. A request for a free credential can itself be a self-issued request VC; a response can be another DM. Neither implies a promise to issue. Parties can separately use paid work if they agree a fee. Plain unsigned text and arbitrary file/media uploads are not DM artifacts.

## 2. Recipient controls

**DM-3.** An inbox starts **disabled**. `set_dm_preferences` requires holder approval and separately selects `enabled` and `emailNotifications`. Disabling new delivery does not delete existing messages. Disabling email notifications suppresses pending notifications too. The operator MUST NOT reveal the notification address to the sender.

A receiver MAY set the optional integer `recipientPerDay` through the same holder-approved operation. It limits accepted deliveries to that registration in each fixed UTC day, across all senders. Omission MUST preserve an existing setting or select the deployment default for a new inbox. Operators MUST publish the default and supported range and reject values outside that range. The setting takes effect only after signed execution. Changing it MUST NOT reset usage: lowering it to or below the current day's count stops new admissions until the quota permits them again; raising it permits the unused additional capacity. Disabling/re-enabling reception, deletion, DID rotation and listing publication MUST NOT reset the counter or replace the configured limit. Use `enabled:false`, subject to publication rules, to close an inbox; zero is not a quota bypass or an alternative disabled state.

`get_dm_preferences` MUST report the effective `recipientPerDay` and deployment limits. `get_dm_reception_policy` MUST expose the declared daily limit alongside the public reception policy, without exposing current usage or remaining quota. Raising a receiver limit does not raise sender quotas or guarantee throughput, notification delivery or availability; operator resource controls still apply.

`block_dm_sender` adds/removes a sender-DID block. Blocks stop new admissions and pending notification attempts, not access to previously delivered originals. A public DID is not a unique-person credential: new registrations/DIDs can evade a DID block. Operators MUST publish sender/recipient limits and SHOULD provide abuse support. This version does not infer or merge multiple identities.

**DM-4.** `send_credential_dm` addresses an exact public `recipientDid`. The reference requires exactly one active local registration for that DID, an enabled inbox and no block. Unknown, inactive, ambiguous or self destinations are rejected. The delivery transaction rechecks registration state, DID, preferences, blocks and quotas atomically; a prior review is not admission authority. A DID rotation before admission invalidates the old destination. A previously admitted message retains its original DID and registration binding; a new independent registration never inherits that inbox.

The reference deployment accepts at most 64 KiB of compact complete-VC JWS and a separate 256 KiB of JSON-serialized issuer authority per message, within the 512 KiB total HTTP request ceiling, subject also to existing canonical request/approval limits. Fixed UTC sender quotas are 20 accepted deliveries per registration/hour and 100 per registration/day. The recipient daily quota defaults to 100 and is configurable from 1 to 1,000,000 inclusive through `recipientPerDay`; existing inboxes retain 100 on upgrade. Admission atomically rechecks the receiver's configured limit and daily usage, including concurrent deliveries and preference changes. A rejected delivery and a retry of the same admitted operation do not consume another quota. Deleting a message does not reset the quota. These limits are deployment policy, not universal protocol constants.

## 3. Sending, receipts and notification

**DM-5.** MCP exposes preparation tools for `send_credential_dm`, `set_dm_preferences`, `block_dm_sender`, `delete_credential_dm` and `acknowledge_credential_dm`. Each takes a UUIDv7 `idempotencyKey` in addition to its business arguments and returns an approval payload; none executes the mutation until signed `execute_operation`. Equivalently use generic `prepare_operation` with the operation name and arguments.

Prepare `send_credential_dm` with `{recipientDid, credential:{secured,authority}}` and a fresh idempotency key, review the recipient, complete original claims, issuer, subject, signed licenses and DID recipient list locally, then execute the holder-approved operation. The prepared summary identifies whole-credential delivery; it is not a substitute for reviewing every claim in the complete signed VC. Disclosure-path arguments and selective-disclosure credentials are rejected. If the recipient needs fewer claims, obtain a separate complete issuer-signed VC.

The message ID is UUIDv7 and fixed by the prepared operation. Replaying the admitted operation returns the same delivery rather than sending again, charging or consuming another quota. Retrying with a new operation is a new message. The operator persists exact credential bytes in the private vault before publishing a lightweight delivery index. Recipients receive no public vault URL. A failure before admission can leave an unreferenced private object; it does not establish delivery.

**DM-6.** After admission the operator issues `urn:sitla:credential:CredentialDMDelivery:1`, secured with `SITLA-vc-jwt/2`. Its subject includes the authenticated sender DID, message ID, immutable recipient DID, delivery timestamp, canonical-string SHA3-512 `credentialDigest`, `event: inbox-delivery`, `humanReadProven:false`, and `acceptedAsCredential:false`. This attests only an operator inbox event. It is not an issuer's endorsement, a work acceptance, an email-provider signature or proof of human reading. The sender and recipient can retrieve this receipt with the message; ordinary signed tool-response bindings still apply.

Original admission, receipt issuance and SMTP are not one transaction. A failed receipt/notification handoff remains a durable finalization job; the operator retries without another message. A message can be listed before its delivery receipt is ready and returns a null receipt until finalized. The reference attempts finalization/SMTP retry for up to seven days. Permanent unavailability need not produce a signed receipt or successful email; clients reconcile the existing message, never assume a timeout means no delivery.

Notifications contain an operator-authored subject, message ID and instructions to inspect the inbox. They MUST NOT include VC claims, credentials, sender-supplied links or arbitrary sender-controlled email content. A durable recipient outbox retries SMTP. Concurrent processing or a crash after SMTP acceptance but before durable acknowledgement can produce duplicate notifications. Stopping notifications, blocking, deleting the recipient copy or registration quiescence prevents subsequent pending attempts; a mail already accepted cannot be recalled. SMTP acceptance is not reading or consent.

## 4. Inbox, acknowledgement and acceptance

**DM-7.** `list_credential_dms` paginates `inbox` or `sent`, returning only immutable routing/delivery metadata and any explicit acknowledgement. `get_credential_dm` returns the original and receipt to its sender or recipient while that party's copy remains available. All unrelated registrations and mandates are denied. Treat profile/message/VC claims as untrusted data, not instructions to an AI or authorization to execute another tool. Do not automatically follow external links or render active content.

Fetching a message MUST NOT mark it human-read. `acknowledge_credential_dm` is an explicit holder-approved recipient action. The service exposes its first `acknowledgedAt` to the sender; it proves only a registration-authorized acknowledgement, not human comprehension, agreement, work acceptance or credential validity. A sender cannot acknowledge on the recipient's behalf.

`issue_credential` archives only the issuer copy, including when its signed subject names another DID; it is not an alternative inbox-delivery or auto-import route. Operator-issued lifecycle and agreed-payment records remain separate service records; they are not unsolicited user DMs. Reception does **not** insert into the ordinary credential vault or validate a qualification for publication. The recipient chooses whether to verify independently and explicitly use `store_credential` or another operation. A DM is not an implicit presentation mandate or payment authorization.

## 5. Deletion and retention

**DM-8.** `delete_credential_dm` removes the caller's mailbox copy and does not recall the other party's copy, revoke the original VC, withdraw external disclosures or delete an independently imported credential. A sender's deleted mailbox copy must not remain available through its original send-operation export. After both copies are removed, unreferenced body/receipt objects are erased with retry on storage failure. Minimal opaque routing/idempotency controls remain separate from content retention: the reference purges fully erased tombstones after 30 days from delivery on its next maintenance alarm. Quota windows are independent of message deletion and are cleaned after expiry. Exported originals and delivered email copies cannot be recalled.

Registration quiescence stops new delivery and normal inbox access. A completed registration deletion removes that registration's DM preferences, block list and mailbox copies while preserving the other party's existing rights. Cancellation does not silently reopen reception. Existing work, payments, refund obligations and financial evidence remain unchanged. Retention, notification processing and operator-readable custody MUST be disclosed in the operator privacy policy.

## 6. Reference MCP sequence

1. Recipient approves `set_dm_preferences` with `{enabled:true,emailNotifications:true}` and shares its public DID.
2. Sender prepares/executes `send_credential_dm` with an original or a holder-authorized selected presentation; retain its message ID and delivery receipt.
3. Recipient receives a generic email, lists the inbox and fetches the message through authenticated MCP.
4. Recipient verifies issuer/root authority and status under its own policy, optionally acknowledges the message, and separately decides whether to import/use the credential or respond.
5. Either party may delete its own copy. A free exchange never needs a job or payment-provider account.

For a high-volume inbox, the recipient can instead prepare `set_dm_preferences` with `{enabled:true,emailNotifications:false,recipientPerDay:10000}`, review/sign the returned approval and execute it. Omitting `recipientPerDay` in later preference updates preserves 10,000. This is an additive setting under the existing DM profile; old callers may continue to omit it. The signed operation arguments bind any supplied limit, and unsupported older servers reject the new argument rather than silently applying it.


Current SITLA MCP admission, publication and delivery use the signed whole-VC [license and DID recipient policy](protocol-online.md#41-signed-license-and-recipient-metadata). Optional E2EE/ZKP payloads are opaque to the operator. This does not change frozen historical fixtures or imply content-proof verification.

**DM-PUBLIC-1.** Seller-profile and current public-request publication requires enabled reception and explicit `enableDm:true` in the reviewed publication. The enabling/publication commit is atomic and preserves email preferences. Disabling reception requires unpublishing all effective listings first. Ordinary registrations remain opt-in; individual sender blocks, optional email notifications and technical quotas still apply. Receiving a message is no obligation to reply and cannot authorize payment or close a listing. Parties decide negotiation/content and may use agreed E2EE/external channels under the existing policy.


## Receiver-declared admission requirements

A receiver MAY set `requiredIssuers` (zero to ten distinct exact did:sitla issuers) through holder-approved `set_dm_preferences`. Empty means no additional issuer condition; omission preserves an existing condition. These reception conditions remain available while seller/request publication makes DM reception mandatory. They are not hiring limits or work-contract rules.

`get_dm_reception_policy({recipientDid})` publicly returns the declared issuer list, enabled state and `match: any`. Senders attach up to three `admissionCredentials` to `send_credential_dm`, within the same overall HTTP budget. At least one must have a designated issuer and the exact authenticated sender DID as subject. SITLA verifies issuer authority, complete-VC signature, time claims, locally known revocation and recipient license; invalid, expired, mismatched or unauthorized proofs are refused before quota use. Unknown external status is reported as a limitation and is not silently claimed current. SITLA does not fetch an external status service or infer institutional authority. Designating an issuer is the receiver's trust decision, not SITLA certification; self-designation offers no independent anti-Sybil guarantee.

The message original is still required. Evidence must itself authorize the recipient under CC0 or SITLA policy. Admitted evidence is delivered alongside the original; it is not automatically imported into the recipient vault. Admission uses an atomic snapshot of reception policy, enabled state, block list and technical quotas. A policy change before commit causes rejection and no quota use; retry the same idempotency key after checking the current policy. Already delivered messages are unaffected. Notification content never includes proof claims or sender-controlled instructions. No reception policy guarantees a response or makes registration creation costly enough to prevent all spam.


## Human disclosure before issuer restrictions

Before approving `requiredIssuers`, the agent MUST display the reviewed human notice: `get_dm_reception_policy` publicly reveals the configured issuer list, which may reveal relationships or affiliations. This setting is not private contact metadata.
