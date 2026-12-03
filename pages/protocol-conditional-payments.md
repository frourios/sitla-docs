<!-- SPDX-License-Identifier: CC0-1.0 -->
# Required System Credential Schemas

**Specification revision: 0.20. Application profile: `sitla-system-credential-schemas/1`. Draft.**

## 1. Purpose and boundary

Every currently supported SITLA setting, work/payment submission and service-issued VC uses an operator-issued schema VC. The schema identifies the procedure or record family and describes its structural contract. A verifier can obtain the schema original independently and understand the intended procedure without treating an arbitrary matching object as authorization. This profile is an online-admission requirement; it does not change native signature domains, DID derivation or the complete-JWS securing format.

The schema original is a CC0 `JsonSchemaCredential` carrying its definition in `credentialSubject.jsonSchema`, using the [pinned W3C bootstrap](protocol-credential-schemas.md). Its reference is a canonical SHA3-512 original URL, `type: JsonSchemaCredential` and an exact SHA-384 `digestSRI` pin. A schema cannot embed its own signed-original hash as a self-constraint; the receiving procedure separately checks the exact expected reference from the operator registry before evaluating its definition.

## 2. Discovery before signing

Anonymous MCP `get_system_credential_schemas {credentialType?, procedure?}` returns the application profile and `schemas`. Each entry contains `credentialType`, nullable `procedure`, `contentHash`, `contentUrl`, the complete `credentialSchema` reference object, title and description. Fetch the unchanged signed schema VC at `contentUrl`, or through `get_uploaded_credential {id: contentHash}`. Public HTTP retrieval needs no account. The endpoint is a bootstrap capability: no request VC is needed for an anonymous invocation. Authenticated invocations follow ordinary signed-request requirements.

With no type filter, the tool generates/returns all fixed record-family schemas listed below. With a procedure as well, it additionally returns the request and response schemas for that procedure. With a type filter, it returns one schema; `ToolRequest:1` and `ToolResponse:1` require an exact supported procedure. The result also lists the finite supported tool and operation names; arbitrary procedure names cannot create permanent operator schema objects. Copy the returned reference into the original VC's signed `credentialSchema` before signing; do not copy only the hash, use the embedded JSON Schema `$id` as the locator, or replace the reference with a caller-defined schema. Operator discovery still requires independently established first-use operator trust.

For example, discover `credentialType: urn:sitla:credential:ToolRequest:1` and `procedure: prepare_operation/set_profile` before preparing a profile change. The request VC has `tool: prepare_operation`, `procedure: prepare_operation/set_profile`, its ordinary argument digest and the returned schema reference. After reviewing the prepared approval, discover `procedure: execute_operation/set_profile` before signing the execution request. The execution body contains the operation ID and normal holder approval; the server derives the expected operation name from its own stored preparation, not a caller-supplied name.

## 3. Covered families

| VC type suffix under `urn:sitla:credential:` | Purpose |
| --- | --- |
| `ToolRequest:1` | Authenticated MCP request, separately identified by exact procedure |
| `ToolResponse:1` | Service receipt, separately identified by exact procedure |
| `OperatorAccountCredential:1` | Operator account/controller binding |
| `ProviderAccountBinding:1` | Stripe provider-account authorization and binding |
| `CollectionAuthorization:3` | Seller-authorized collection for accepted work/profile terms |
| `ConditionalPaymentInstruction:3` | Conditional payment authorization, delivery, settlement/refund instructions |
| `OperatorPaymentEventCredential:2` | Operator observation of payment/provider events |
| `WorkResult:2` | Seller delivery and buyer acceptance declarations |
| `CredentialDMDelivery:1` | Inbox delivery receipt, explicitly not proof of reading/claim acceptance |
| `OperatorContinuity:1` | Operator root continuity, without transferring original issuers' authority |
| `TrustReferences:1` | Published account trust-reference links |
| `JobRequest:1` | Published work-request terms |

All authenticated MCP calls, including settings, consent-bound notification/DM settings, account lifecycle, delegation, provider connection and payment preparation/execution, use the required request schema. They do not require inventing separate VC types for settings that are already expressed by a signed `ToolRequest`. For ordinary tools, procedure equals the exact tool name. The generic `prepare_operation` and `execute_operation` use `tool/operationName` and a signed `procedure` field. Execution checks the stored operation; a schema for another operation cannot authorize it. Responses include the same procedure in their subject and use its response schema. The request schema binds top-level tool/procedure and digest fields; exact argument contracts remain available through `get_operation_contracts`, and the existing argument-digest/freshness/authority checks remain mandatory.

Non-VC bootstrap inputs (email proof, enrollment/root authorization, OAuth/DPoP, WebAuthn, Stripe callbacks) and native holder-approved wire records are not relabeled as VCs by this profile. Their existing securing formats and consent rules remain. Arbitrary third-party claims in a nonreserved namespace remain generic VCs, with the optional custom-schema upload profile. Unsupported types or multiple record types in the reserved `urn:sitla:credential:` namespace fail new admission instead of falling back to generic processing.

## 4. Mandatory admission and generation

Each new reserved VC contains exactly one required system-schema reference: the current default, or the exact [frozen payment contract](protocol-payment-schema-locks.md) reference for a transaction-bound procedure, as an object or a one-element array. Missing, changed, foreign or wrong-procedure references reject with `system_schema_reference_required`; a structural mismatch rejects with `system_schema_validation_failed`. Schema matching cannot override original issuer/recipient policy, role, amount, currency, account/transaction bindings, timestamps, status, replay prevention, consent or holder approval. The published definitions describe structural requirements using the bounded 2020-12 subset; business checks remain additional requirements, not guarantees inferred from JSON Schema annotations.

The Worker enforces this on authenticated request verification and new reserved-VC custody, issuance/import, upload, DM admission, profile/job publication and work-result/payment admission. The server attaches and validates the required reference before signing its own reserved VC outputs. The JSON Schema supplied by the server is the one actually evaluated; a signed reference to an unrelated permissive schema cannot replace it. A `JsonSchemaCredential` itself uses the fixed W3C bootstrap rather than recursively requiring another generated system schema.

Reading or independently checking a historical original is distinct from admitting a new procedure. `get_credential`, hosted retrieval, exports and generic signature/status verification preserve original bytes and historical schema references; they do not silently rewrite or certify old records under this profile. A generic signature verification result is not new-procedure eligibility. Existing public/schema indexes and prior admission observations remain historical. Existing archived results and fixed financial terms are not rewritten, nor does deployment itself charge, refund or settle anything. New submissions must satisfy their applicable current or frozen-payment admission. Escrow-bound results and explicit purchase-scoped work-result submissions use their fixed schema and archived parties. Ordinary work-head updates use the current schema; generic admission does not infer a retained work schema from another purchase. See [Versioned work results](protocol-work-result-versions.md).

## 5. Operator retention, versions and removal

The signing authority generates each schema on first discovery or issuance, signs it once and stores its original plus authority in the canonical vault. A persistent registry binds the operator root, exact definition and profile to its hash; concurrent initialization is coalesced. Repeated discovery, process restart and same-root operational-key rotation reuse the original bytes/hash. Definition changes or operator-root replacement create distinct registry entries and originals. The operator continuity VC includes the successor descriptor/authorization and a digest/locator for its DID history instead of copying the potentially growing history into the bounded VC. The independent root-transition proofs remain signed and unchanged. Old originals remain retained for historical verification; new nontransaction admission requires the current operator/definition reference. Existing versioned payments keep the exact references and retained validators agreed at their start. Clients must rediscover when the expected operator or definition changes rather than editing an old signed VC.

Dedicated operator pins retain these CC0 originals without a user account or uploader pin. An ordinary user's unpin, deletion, last source-dependency removal or garbage collection cannot remove an operator pin. No user can globally delete a CC0 schema through MCP. Users' ordinary schema dependency pins and search indexes continue to work, but are not the basis of system-schema availability.

Infrastructure/legal suppression overrides operator pins, removes dependency pins, redacts the canonical original behind the normal terminal tombstone and stops its hash lookup. Registry discovery then fails with `system_schema_unavailable`; it must not regenerate different bytes to evade removal. New procedures needing that schema fail closed. Already distributed copies and CC0 rights are not recalled; verifiers without a permitted retained copy report unavailable/indeterminate. The legal archive-removal procedure also covers matching canonical originals. Operator-key changes do not erase earlier evidence or establish legal continuity by themselves.

Deploy migration `0018_system_credential_schemas.sql` with the Worker and coordinate client adoption. There is no automatic insertion into an already signed user VC and no transitional bypass for new admissions. The reference wallet requires the reviewed payload to supply `credentialSchema`; for generic execution it also requires the reviewed `execute_operation/<operationName>` procedure. Frozen historical interoperability vectors remain unchanged and prove their original formats only, not this new admission profile.

## 6. Reuse outside SITLA

Other MCP services can publish their own operator-signed schema VCs for their procedures, retain originals, expose hashes without authentication, and require the selected reference in signed requests and receipts. Shared VC/reference formats do not imply shared operator keys, URLs, admission authority or hashes. Schema titles, descriptions and constrained procedure fields communicate intent; a schema, hash or public catalog alone does not prove institutional trust or user authorization.

[Payment schema contracts](protocol-payment-schema-locks.md) add independent transaction pins, bind the contract snapshot into reviewed approvals, and distinguish legal stop/refund evidence from normal VC completion.

[Fixed payment contracts](protocol-payment-schema-locks.md) additionally retain schema originals with transaction pins, independently of operator/user pins. Legal/global suppression overrides these pins and queues the affected purchases for independent stop/refund reconciliation. Contract metadata retains hashes/profile identifiers, not hidden schema definition copies.

Existing versioned payments use [their frozen schema contract](protocol-payment-schema-locks.md) for downstream requests, responses and results. Direct-session participants discover exact references with `get_payment_schema_contract`. A missing fixed validator never selects the latest one. Known permanent schema removal stops normal completion and follows the agreed independent cancel/refund/reconciliation policy; native recovery receipts are not replacement completion VCs.

### Frozen schema validation

The reference adapter fixes [required schema originals and validation profiles](protocol-payment-schema-locks.md) in the reviewed creation context and retains them through completion. Updated system catalog defaults do not change an existing payment. Schema removal can stop the workflow; uncaptured authorizations are cancelled and captured/unremitted funds follow the fixed recovery/refund policy. Remitted/uncertain outcomes require provider reconciliation, with no fabricated completion VC or second collection.


## Current schemas for new payment admission

New work payments and conditional payments require the current system catalog at execution, regardless of work-agreement age. A changed preparation snapshot requires fresh preparation and holder approval (`payment_schema_reapproval_required`); initial execution requests also require the current procedure schema. Only already-started purchase follow-ups may use a retained version. See [Payment schema contracts](protocol-payment-schema-locks.md).
