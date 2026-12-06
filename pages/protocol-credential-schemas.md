<!-- SPDX-License-Identifier: CC0-1.0 -->
# Schema Credentials and Upload Validation

**Specification revision: 0.21. Application profile: `sitla-upload-schema/2`. Draft.**

*Authors publish signed schema credentials. SITLA checks them when admitting an explicit upload; recipients remain responsible for validation and acceptance when using a credential.*

## Portable definition references (v2)

The preferred reference is `{id: "urn:sitla:schema:sha3-512:<hex>", type: "JsonSchema", digestSRI: "sha384-<base64>"}`. It identifies canonical JSON definition bytes, not the signed wrapper. Authors still publish a signed JsonSchemaCredential. The local resolver selects an available, authenticated wrapper with the same definition hash/SRI and checks read/storage permissions before retaining it as a dependency. `/api/schemas/sha3-512/<hex>` is an unsigned retrieval hint. No origin or operator root is signed into this reference. [System VCs](protocol-system-credential-schemas.md) require this form.

The older author-specific `JsonSchemaCredential` URL form below remains an optional local wrapper-resolution form for generic VCs, not a required system reference. Its SRI covers the raw signed wrapper. These two integrity domains must never be confused. The [v2 semantics](protocol-schema-semantics.md) supersedes any conflicting older interpreter description below.

## 1. W3C formats and the SITLA admission boundary

This optional profile uses `credentialSchema`, `JsonSchemaCredential` and `JsonSchema` as defined by [VC Data Model 2.0](https://www.w3.org/TR/vc-data-model-2.0/#data-schemas) and the [VC JSON Schema Candidate Recommendation Draft of February 4, 2025](https://www.w3.org/TR/2025/CRD-vc-json-schema-20250204/). The latter remains a draft; implementations MUST identify the version and supported capabilities. SITLA does not introduce a competing `validators` property.

The W3C reference and schema-credential structures are preserved. SITLA adds upload-admission, integrity, resolution, licensing and resource restrictions. The current Worker accepts a bounded, explicitly enumerated subset of JSON Schema Draft 2020-12. It does not claim unrestricted Draft 2020-12 implementation conformance, support for arbitrary validator programs, or certification by W3C. Unsupported features fail closed rather than being silently interpreted as satisfied.

**SCHEMA-1.** Generic, nonreserved VCs can omit `credentialSchema` when they have no custom schema. Reserved system VCs instead require the exact [operator-issued system schema](protocol-system-credential-schemas.md), including settings and payment submissions. If present, the reference deployment accepts one reference object or a nonempty array of at most eight distinct references to distinct signed schema originals. Different URL aliases of the same signed schema cannot appear together. An empty array is invalid: the W3C property, when present, specifies one or more schemas. References use the portable `JsonSchema` form above or the optional author-specific `JsonSchemaCredential` local wrapper URL form below, with their respective digestSRI byte domains. No arbitrary JavaScript, WASM or executable expression is accepted.

The reference objects apply to the same complete materialized VC, excluding JWT transport aliases such as `iss`, `sub`, `jti`, `vct`, `iat`, `exp` and `nbf`. Claims are not coerced, stripped or filled with defaults. Every referenced schema MUST succeed. The Worker evaluates a JSON array in its signed original order and stops on failure, but validity is conjunctive and does not depend on that order. No data transformation or cross-validator state is permitted. JSON-LD processors need not preserve ordinary array order; this profile assigns no order-dependent meaning to the validation result.

## 2. Publish a schema credential first

**SCHEMA-2.** A schema author signs a complete `SITLA-vc-jwt/2` original whose materialized VC has exactly `type: ["VerifiableCredential", "JsonSchemaCredential"]`. It follows all existing issuer-authority and signed-license rules. Its `credentialSubject` contains an absolute identifier `id`, `type: JsonSchema` and an object-valued `jsonSchema`. The subject id may equal the root absolute `$id` or the portable definition URN; root `$id` is optional. The root `$schema` is `https://json-schema.org/draft/2020-12/schema`.

The schema credential's own `credentialSchema` MUST be this object, as specified by the pinned W3C draft:

```json
{
  "id": "https://www.w3.org/ns/credentials/json-schema/v2.json",
  "type": "JsonSchema",
  "digestSRI": "sha384-S57yQDg1MTzF56Oi9DbSQ14u7jBy0RDdx0YbeV7shwhCS88G8SCXeFq82PafhCrW"
}
```

This exact bootstrap is recognized locally. SITLA enforces the normative prose structure in section 2.2 of the pinned draft and its additional schema restrictions without fetching the W3C URL on each upload. A different bootstrap reference or an additional custom schema on the schema credential is not admitted. This avoids recursive schema-VC dependency resolution; it does not replace the schema author's signature or establish institutional trust.

**Upstream artifact compatibility note (checked December 2, 2026).** The live W3C URL's bytes do not match the digest printed in that draft. The printed digest does match the unchanged 1,609-byte [official historical resource at commit `07b4ae339cd91163b09744685b743cd58a212b01`](https://raw.githubusercontent.com/w3c/vc-json-schema/07b4ae339cd91163b09744685b743cd58a212b01/schema/json-schema-credential-schema.json). That historical resource additionally constrains the schema credential's own reference URL to the older `https://www.w3.org/2022/credentials/v2/json-schema-credential-schema.json`, whereas the draft prose mandates the `/ns/credentials/json-schema/v2.json` URL above. A generic engine applying that historical resource unchanged would therefore reject the prose-prescribed self-reference. This profile explicitly follows the draft's normative prose for the bootstrap object and validates the supported embedded schema itself; it does not claim that it fetched/hash-verified the live resource or executed that inconsistent historical meta-schema unchanged. Independent implementations must select and disclose the same bootstrap policy to reproduce these admission decisions. Other verifiers must report integrity/compatibility mismatches rather than silently ignore them. Neither an upstream hash update nor a URL substitution is silently adopted by SITLA.

An example embedded definition, with a symbolic schema URL chosen by its author, is:

```json
{
  "$id": "https://schemas.example/recognition/v1",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Recognition credential",
  "type": "object",
  "properties": {
    "credentialSubject": {
      "type": "object",
      "properties": {
        "claims": {
          "type": "object",
          "properties": { "reason": { "type": "string", "minLength": 1, "maxLength": 1000 } },
          "required": ["reason"]
        }
      },
      "required": ["claims"]
    }
  },
  "required": ["credentialSubject"]
}
```

The author explicitly uploads the signed schema VC with `upload_credential`. Private `store_credential` custody alone does not create a schema-resolution endpoint. The returned upload URL identifies the hosted original; the VC's original identifier and the embedded schema's `$id` remain unchanged. A signature proves authorship of the definition, not truth of credentials matching it.

## 3. Pin and resolve the original

**SCHEMA-3.** A target VC's signed `credentialSchema` reference contains:

```json
{
  "id": "https://operator.example/api/credentials/sha3-512/00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
  "type": "JsonSchemaCredential",
  "digestSRI": "sha384-<base64 SHA-384 of the exact compact signed schema VC>"
}
```

The example uses a symbolic deployment origin and digest placeholder; it is not a valid upload fixture. The deployment requires its own configured origin, an exact `/api/credentials/sha3-512/{128-lowercase-hex}` path (or a compatible legacy `/api/uploads/{UUIDv7}` path), and no query, fragment or URL credentials. External origins, alternate paths and unpinned references are unsupported. The digest is canonical standard base64 of 48 SHA-384 bytes, prefixed `sha384-`. Hash the exact UTF-8 compact JWS string, not its decoded payload, JSON response wrapper or a reserialization. This is a classical W3C integrity pin, not a replacement for SITLA's native SHA3-512 evidence digests or a whole-service PQC claim.

The Worker resolves the local uploaded original directly from storage, authenticates its issuer signature and authority, verifies the pin, checks its schema definition and disclosure policy, and evaluates the target. The referenced original MUST have at least one active-account explicit or dependency pin (or an active historical UUID uploader), remain explicitly hosted, have active local status and not be expired, future-dated or known revoked. Unknown external status remains indeterminate and is not automatically fetched or promoted to valid. Generic historical target uploads remain permitted under the existing upload policy, but cannot depend on an unavailable or currently invalid schema original.

For public CC0 originals, `GET /api/credentials/sha3-512/{hash}` with `Accept: application/vc+jwt` returns the unchanged compact JWS with that media type; the default JSON response continues to include the original and separate observations. Internal originals are not exposed by the anonymous HTTP route. Authorized clients resolve those local locators through authenticated `get_uploaded_credential` or `get_credential`, extracting the unchanged original from the response. This is the declared SITLA authenticated-resolution adapter, not a new public download permission or a general remote resolver. An anonymous request asserting a DID cannot obtain an internal schema.

## 4. Disclosure must cover the dependency

**SCHEMA-4.** A target's authorized disclosure audience MUST be contained in every referenced schema's permitted audience. The uploading account MUST also be able to obtain and pin each schema. Internal pin permission requires the issuer or its signed `storagePolicy.pinAllowList`; retrieval authorization alone is insufficient. A permitted audience alone is insufficient: the dependency must actually be explicitly hosted at admission. Check the original signed policies, not URL knowledge, index hints, unsigned arguments or caller-supplied DID claims.

The current deployment uses these conservative, mechanical comparisons:

| Schema policy | Admitted target policy |
| --- | --- |
| CC0 alone, no recipient restriction | Any otherwise admitted target policy |
| SITLA internal-use policy | SITLA branch only; exactly the same set of license identifiers, and the target issuer and every target `didAllowList` entry are included in the schema issuer plus its signed read list |

For an internal canonical schema, the target uploader must be the schema issuer or have its exact authenticated `did:sitla` in the schema's signed read list. Pin/delete lists grant no schema retrieval permission. Historical UUID originals retain their uploader exception. Empty lists grant no third-party access. Unknown additional license identifiers and external DIDs keep their existing meanings: equal license sets are required in the internal branch because SITLA does not infer the legal ordering of arbitrary licenses; external DIDs confer no recognized SITLA retrieval right. No string comparison certifies copyright ownership or the legal validity of a license.

A CC0 target cannot depend on an internal-only schema. An internal target can depend on a CC0 schema. Equal disclosure ranges are allowed; strict narrowing is not required. Multiple dependencies must all satisfy the checks. The checks describe service permissions at admission, not an assurance that every possible future holder, rotated DID or external platform can obtain the schema forever.

## 5. Admission observations and verifier responsibility

**SCHEMA-5.** Both upload preparation and signed execution run these checks. The admission insert atomically rechecks that each dependency is still explicitly uploaded with the same stored document, active status and at least one active explicit or dependency pin (or active historical UUID uploader). A dependency change between validation and admission rejects the target. The operation stores unchanged signed target bytes and a separate `schemaValidation` observation containing the profile, check time, successful reference URLs/SRI pins/issuers/canonical content hashes and whether the upload is a schema definition. Successful admission atomically establishes dependency pins linked to the uploader's source pin. No accepted target embeds a hidden copy of an internal schema or changes its policy. See [dependency retention](protocol-credential-hosting.md#5-schema-dependency-pins) for lifecycle and UUID compatibility.

Absent references produce `result: not-requested`; successful schema-definition or referenced-schema checks produce `result: success`. This observation is service metadata returned inside the existing signed tool-response mechanism. It is not part of the issuer-signed target, an institutional endorsement, or an independent securing format. Existing uploads without the observation return null. Admission errors do not create a target upload; a failure after writing its private vault object can leave an unreferenced object under the existing storage behavior.

**SCHEMA-6.** Schema validation is an explicit-upload admission check. `store_credential`, DM delivery, generic `verify_credential`, issuance, work-result handling and payment acceptance retain their existing checks; they MUST NOT be described as performing this extra validation merely because they accept a VC containing `credentialSchema`. Recipient-side verifiers must retrieve the pinned schema originals, verify authority/integrity and evaluate them under their own acceptance policy. Referencing a permissive schema selected by an issuer cannot force a verifier to accept that issuer or schema. Schema success establishes structural conformance only, not claim truth, citizenship, subjective merit or permission to perform an account/payment action.

## 6. Limits and unsupported features

**SCHEMA-7.** Existing 64 KiB compact VC, 256 KiB issuer-authority and 512 KiB request limits still apply separately. Additionally, the Worker admits at most eight schema references per target, 16 KiB of JSON-serialized embedded schema per definition, 128 schema locations including boolean subschemas, and schema depth 16 with the root at zero. A shared per-validation work budget of 1,000,000 evaluation/equality steps bounds interpreter work across the referenced schemas. Exceeding it is not success. The validator uses no runtime code generation and evaluates private copies without modifying the originals.

Supported definition keywords are:

- Core/local reuse: `$id` and `$schema` at the root, `$ref` to an existing in-document JSON Pointer, `$defs`, `$comment`.
- Annotations: `title`, `description`, `lang`, `dir`, `default`, `examples`, `deprecated`, `readOnly`, `writeOnly`, `format`.
- Types and values: `type`, `const`, `enum`.
- Objects: `required`, `properties`, `dependentRequired`, `dependentSchemas`, `additionalProperties`, `propertyNames`, `minProperties`, `maxProperties`.
- Arrays: `items`, `prefixItems`, `contains`, `minContains`, `maxContains`, `minItems`, `maxItems`, `uniqueItems`.
- Numbers and strings: `minimum`, `maximum`, `exclusiveMinimum`, `exclusiveMaximum`, `multipleOf`, `minLength`, `maxLength`.
- Composition: `allOf`, `anyOf`, `oneOf`, `not`, `if`, `then`, `else`; boolean subschemas are allowed.

`format` is an annotation, not an assertion under the selected 2020-12 dialect. `default` never fills missing data. `pattern`, `patternProperties`, dynamic/recursive references, anchors, nested `$id`/`$schema`, external references, custom vocabularies/keywords and all unlisted keywords are rejected. All local schema/reference cycles, including unused definitions, are rejected. These are deployment admission restrictions, not claims that the rejected schemas violate JSON Schema. Do not silently fall back to another dialect or skip an unsupported schema.

Relevant errors include `credential_schema_reference_invalid`, `credential_schema_location_unsupported`, `credential_schema_unavailable`, `credential_schema_integrity_invalid`, `credential_schema_disclosure_mismatch`, `credential_schema_pin_forbidden`, `credential_schema_definition_invalid`, `credential_schema_feature_unsupported`, `credential_schema_cycle`, `credential_schema_resource_limit` and `credential_schema_validation_failed`. A missing/inaccessible schema is not a successful no-op. Public capability discovery declares the profile, dialect, restrictions and budgets.

## 7. Deletion, retention and compatibility

**SCHEMA-8.** Upload acceptance records a check at a point in time. Explicit source pins retain their schemas through dependency pins even after the schema issuer unpins or closes an account. Removing all supporting explicit and dependency pins ends availability; originals may also be removed under applicable legal or service procedures. SITLA does not promise perpetual schema resolution, and ordinary target retrieval does not re-run or silently refresh its admission observation. A later dependency removal does not erase the target or make its original signature false. Without a retained, permitted copy of the pinned schema, a verifier reports schema validation as unavailable/indeterminate, not automatically passed or cryptographically invalid.

Recipients should retain the permitted schema originals, authority and verification evidence needed for their intended use. Retained originals may permit later structural verification even if hosting ends; current validity and acceptance are separate decisions. Do not relabel a later schema revision as the original or substitute a different validator after deletion. Later status changes do not rewrite an earlier check time. Applicable deletion obligations, [operator retention policy](privacy.md) and [service responsibility terms](terms.md) continue to apply; this profile does not create a blanket exemption from liability.

This profile is additive for uploads without `credentialSchema`. Declared references now carry an upload-time requirement, including when an older client submits them as otherwise generic claims. Existing stored originals are not retroactively certified or rewritten. The format does not change native signature domains, permit SD-JWT, alter frozen fixtures or add account/profile/payment privileges.

Worker integration and adversarial tests cover local schema resolution, unchanged originals, conjunctive validation, permission containment, malformed/unpinned/unsupported inputs, work limits and dependency changes. These are application tests, separate from the public protocol's independent Node/Python fixture scope and from unrestricted W3C JSON Schema implementation conformance.

New schema locators follow [content-addressed hosting](protocol-credential-hosting.md). The schema VC is the signed carrier of the embedded JSON Schema, so changing either its definition or signed storage policy produces a different hash URL. Historical observations are not retroactively refreshed.

Dependencies do not override authorized global hosting removal, legal deletion, expiry, revocation or verifier acceptance policy. Schema removal makes future validation unavailable; it does not silently revalidate, delete or rewrite the target. Existing admission observations remain historical.

## Public discovery

[Public schema-hash search](protocol-credential-hosting.md#6-public-discovery-by-schema-hash) discovers currently hosted CC0 sources with admitted references through anonymous MCP `search_public_credentials` and HTTP `/api/credentials?schemaHash=...`. It uses the signed schema VC's native SHA3-512 hash. Internal/private originals are excluded. Results are service index observations; schema removal, expiry or revocation still requires verifier handling. Sequential event milestones require separate claims and verifier-checked event/previous-step bindings, not search-result order or JSON Schema conformance alone.

The system-schema profile extends mandatory admission beyond generic uploads for reserved VC families. Its own CC0 schema originals have operator pins independent of user accounts. Generic custom-schema references retain the rules in this document; generic signature verification and historical retrieval do not claim current system admission.
