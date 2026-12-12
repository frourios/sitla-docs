<!-- SPDX-License-Identifier: CC0-1.0 -->
# Content-Addressed Credential Hosting

**Specification revision: 0.25. Draft.**

## 1. Originals and identities

A hosted original is the exact secured VC string, not its decoded payload or a replacement VC. Its identifier is SHA3-512 of its UTF-8 bytes, rendered as 128 lowercase hex characters. `/api/credentials/sha3-512/{hash}` returns that immutable original when disclosure and availability permit. Different signatures produce different originals and hashes. A hash proves byte identity; it does not establish issuer authority, status, truth or permission to use the claims.

User-supplied VC IDs are claims in the original, not mutable storage addresses. Uploading another original with the same issuer and VC ID does not overwrite an existing hash. A server may index these IDs, but must resolve ambiguity explicitly.

## 2. Independent pins

CC0 originals may have independent registration pins. Releasing one pin does not remove another registration's pin or a dependency/financial-retention pin. CC0 is not a promise of permanent hosting. The operator may stop provision under the removal procedure; a storage pin cannot override a legal order.

Internally disclosed originals require the signed disclosure policy to authorize the uploader's storage. Reading, pinning and removing a registration's own pin are separate decisions. The issuer, SITLA and explicitly authorized DIDs may perform only the operations the policy permits; possession of a hash grants none of them. Discoverable HTTP content is limited to currently available CC0 material; private originals use authenticated retrieval.

## 3. Schema dependencies

Uploading a VC validates its ordered schema references before acceptance. Each retained source pin also retains its selected schema wrapper through a dependency pin. Dependency pins recursively preserve the accepted dependencies and are released when their source no longer needs them. A schema issuer releasing an ordinary pin does not invalidate a dependent source. Permission to store an internal schema is checked before creating its dependency pin; schema readability alone is insufficient.

A dependency is retained by its secured-wrapper hash. Portable schema identity is a separate digest of its JSON definition, as described in [Schema validation](protocol-credential-schemas.md) and [bounded semantics](protocol-schema-semantics.md). Transaction pins additionally preserve the exact accepted wrapper and validation profile for started payments.

## 4. Removal and retained evidence

The service stops provision before physical deletion. Removal notices, authorization checks and HTTP/MCP errors follow the archive/removal rules. Legal removal may override ordinary, dependency and transaction retention. A missing original must never be silently substituted by a newly signed or semantically similar VC. Copies already legitimately held by another verifier are separate from this service's hosting decision.

Operator-generated system schemas cannot be unpinned or revoked through ordinary issuer/registration removal. Only the privileged `legal-order` procedure may suppress them. It blocks the portable definition hash as well as its known wrappers, prevents catalog regeneration, and invokes the frozen-payment recovery procedure. Ordinary catalog updates retain older schemas. This restriction does not immunize schemas from binding legal orders.

## 5. Portable definitions and locations

`urn:sitla:schema:sha3-512:{hash}` identifies canonical JSON definition bytes, independently of any server or signing key. `/api/schemas/sha3-512/{hash}` is an unsigned retrieval hint serving those bytes as `application/schema+json` when an available public wrapper exists. Clients verify the hash and SRI themselves. The wrapper authenticates publication and licensing; its secured-original hash is not the definition hash. Mirrors may publish equivalent definitions under the same URN. Remote URLs are not fetched blindly during admission.

## 6. Public discovery by schema hash

The public credential search accepts a schema hash and returns available CC0 source VCs indexed under that schema. The hash may identify an admitted schema wrapper or a portable definition. Equivalent wrappers therefore share a definition search key; raw-wrapper queries remain useful for exact provenance. Internal VCs and stopped content are not exposed. Pagination, ordering and limits are discovery controls, not proof that every issuer or every valid VC has reported.

An organizer may publish several schemas and use source VCs as milestone evidence. Search results do not themselves decide milestone completion: the verifier checks signatures, subjects, the intended schema order, status, timestamps and event policy. Search is not a notification guarantee or an automatic grant of rights.
