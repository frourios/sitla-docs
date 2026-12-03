# Post-Quantum Cryptographic Boundary

**SITLA Protocol v0.20 — current breaking draft profile `SITLA-pqc/1`**\
**License:** [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/)

This profile replaces the current native identity, evidence and whole-VC cryptographic contract. It does not change old signed bytes or claim that the network, payment provider, browser or device is entirely post-quantum secure. Existing `wire-v1`, history-v2 and Ed25519 VC fixtures are frozen historical verification material, not admission formats for new online records. No deployed-user migration or legacy fallback is provided for this empty-user cutover.

## 1. Algorithms and exact encodings

**PQC-1.** Native root descriptors have `version: 3`, `identitySuite: ML-DSA-65`, a canonical unpadded base64url 1,952-byte public key, and optional `nextRootCommitment`. Derive `did:sitla:v3:` plus unpadded base64url SHA3-512 of canonical descriptor bytes. The DID is 99 ASCII characters. Public keys are not embedded directly in the DID. The optional commitment is SHA3-512 of the complete canonical successor descriptor, encoded as exactly 128 lowercase hexadecimal characters.

**PQC-2.** Current root key-history authorizations use `sitla-key-history/3`, deterministic pure ML-DSA-65, context `SITLA/root/3`, 3,309-byte signatures and 128-hex predecessor/head digests. Root transitions use `sitla-did-history/3` and both roots sign the canonical payload with context `SITLA/continuity/3`. Retain exact signed records, enforce complete series, sticky genuine conflicts, rollback protection and atomic retained-state updates. Deterministic retries do not create a second history record. Fixed-size and canonical base64url checks are mandatory.

**PQC-3.** Account authentication and assertion keys use ML-DSA-65. An explicitly enrolled WebAuthn P-256 authentication/assertion method is a separate classical exception, not an ML-DSA key or proof. Require a root-authorized ML-DSA assertion key for newly admitted VCs. Native operational proofs sign canonical payload bytes using pure ML-DSA-65 with an empty context; approved payloads carry the domain `SITLA/approval/2` and protocol `sitla-wire/2`. Operator service and lifecycle records use their declared version-2 domains. Do not relabel these as frozen wire/1 records.

**PQC-4.** `SITLA-vc-jwt/2` uses complete `application/vc+jwt` compact JWS, `typ: vc+jwt`, `alg: ML-DSA-65`, root-authorized `kid`, and RFC 9964 AKP JWKs (`kty`, `alg`, `pub`; private `priv` is the 32-byte seed and MUST NOT be disclosed). JWS signs its ASCII protected-header/payload input using the RFC's empty ML-DSA context. This differs from native nonempty root/history contexts. Credential policy, all claims, licenses, recipient lists and JWT aliases remain signed and indivisible. Reject EdDSA, ML-DSA-44, SD-JWT and selective-disclosure admission; no algorithm negotiation can silently downgrade this profile. Operator credential issuance, tool responses, manifests and signed records use ML-DSA-65 as well.

**PQC-5.** Authenticated tool-request VCs are signed by the account's current root-authorized ML-DSA-65 assertion key. Bind tool, arguments, audience, current DID, expiry, replay ID and the separately authenticated DPoP sender thumbprint. A valid sender-key request alone cannot replace the ML-DSA assertion. A delegated reader uses a mandate-authorized ML-DSA-65 request key instead: `create_mandate` may include a public AKP `requestSigningKey`, bound by the holder-reviewed approval to the separate DPoP sender, audience, permitted reads, credential IDs and expiry. The receipt returns its exact `requestKeyId`. Verify a delegated request with that stored key only under the exact active mandate, never as a general issuer assertion. If omitted, the current holder assertion key is fixed as the request key; autonomous agents supply their own public key. Delegates need no holder root/assertion secret, and no mandate key can sign financial approvals or issue general VCs. These signatures prove control of the admitted keys, not fresh human consent or intent.

## 2. Hashes

**PQC-HASH-1.** Every SITLA-controlled cryptographic digest used by the new profile is SHA3-512: history links and heads, successor commitments, canonical requests/arguments/terms/performance/policy/evidence, whole-VC digests, signed manifest entries, result context and record identifiers derived from contents. Digest fields contain exactly 128 lowercase hexadecimal characters unless the profile explicitly uses the DID's base64url encoding. A named opaque business digest must bind SHA3-512 bytes before submission; a label or length alone does not prove that its producer hashed the intended agreement.

Hash exact resource/original bytes when the field names bytes; hash canonical JSON only where the field names canonical data. Vault addresses use SHA3-512 of the unchanged serialized original package. Do not truncate outputs or confuse bytes, strings, canonical objects and decoded payloads. Opaque authentication-token/code storage digests also use SHA3-512; a Cloudflare object locator remains provider-defined 64-hex routing data and is not a protocol evidence digest.

SHA3-512 provides substantial margin against generic quantum attacks; this is a cryptographic assumption, not a claim of immunity to future analysis. Increasing a signature parameter does not compensate for a weak required evidence hash. Preserve algorithm/profile identity and reject old 64-hex evidence digests for new operations.

## 3. Explicit residual boundaries

The optional [upload schema profile](protocol-credential-schemas.md) uses the W3C `digestSRI` SHA-384 resource pin for exact signed schema originals and the pinned W3C bootstrap. This is an explicit external-standard integrity exception, not a native SHA3-512 evidence field or a replacement for ML-DSA issuer signatures. It does not add a whole-service PQC guarantee.

| Layer | Current protection | What is not claimed |
| --- | --- | --- |
| DID derivation, roots, history and precommitment | SHA3-512 and ML-DSA-65 | Global latest-state knowledge or a trusted timestamp |
| Native ML-DSA login and signed operation approval | ML-DSA-65 and SHA3-512 bindings | A trusted display, human intent or protection after wallet compromise |
| VCs, request/response VCs, export manifests, operator records | ML-DSA-65; SHA3-512 evidence | Truth of claims, honest server custody or universal third-party acceptance |
| Browser passkeys | Enrolled WebAuthn ES256/P-256; standard WebAuthn SHA-256 operations | PQC authenticator signing or quantum-resistant browser enrollment |
| OAuth and HTTP sender constraint | Existing Ed25519 DPoP, RFC thumbprints/token hashes and PKCE S256 | End-to-end PQC login/session transport; PQC signatures do not replace session authorization |
| HTTPS, provider webhooks, Stripe and CF infrastructure | Their actual negotiated/provider protections | PQC TLS negotiation, PQC certificates, processor signatures or PQC hardware storage |
| Holder/operator key custody | Holder wallet or operator DO storage, as declared | Certified HSM protection, side-channel resistance or automatic safe backup |
| E2EE, ZKP, DIDComm and other peer transport | Arbitrary mutually agreed external methods or opaque allowed VC claims | SITLA selection, implementation, decryption, proof verification or endorsement |

External standard hashes remain unchanged: OAuth PKCE S256, RFC 7638 JWK thumbprints, RFC 9449 DPoP `ath`, WebAuthn RP/client-data/COSE signature hashes and provider webhook authentication. A WebAuthn approval still binds the current canonical SHA3-512 payload digest as its opaque challenge while the authenticator executes standard WebAuthn cryptography. Unsupported PQC browser/DPoP/provider routes are future, separately identified profiles; never advertise them as implemented.

Parties may choose E2EE, ZKP, DIDComm or any other communication mechanism without SITLA deciding the suite. SITLA validates only required readable outer claims, licenses, authorization and routing for admitted VCs. It does not inspect or validate opaque ciphertext/proofs or promise metadata privacy. This profile defines no mandatory peer DID method, encryption key, KEM, circuit or ratchet. Use an external channel if even routing/contact must remain hidden from SITLA.

## 4. Limits and conformance

Apply separate admission budgets: 64 KiB for each complete compact VC, 256 KiB for each JSON-serialized issuer authority, and 512 KiB for the entire HTTP request. The authority budget includes descriptors, grants and supplied history. The history document itself remains limited to 192 KiB; depth, record-count and signature-work bounds remain in force. Media stays external: signed credentials bind external URLs and content digests; content availability is not guaranteed. A larger PQC key/history can exceed a bound; supply only the needed valid authority evidence or split independent credentials, never omit required proofs, weaken a signature or raise limits implicitly. Runtime discovery MUST expose the current suite, evidence hash, profile versions and the above classical/externally controlled exceptions. Software signing performance and native API availability vary; no mobile-device benchmark or browser-wide hardware support is claimed by this repository.

New public history-v3 fixtures are checked by standalone Node and independent Python implementations and the Worker; the complete-VC PQC corpus is generated with Node's native ML-DSA backend and independently verified by Python and the Worker library. The historical formal state models retain their abstract cryptographic assumptions: their checks do not prove parameter strength, implementation constant-time behavior or platform PQC conformance.

## 5. Reference operator backend

The reference Worker explicitly enables `webcrypto_modern_algorithms`. Operational/issuer key generation, ordinary ML-DSA-65 signatures and all ML-DSA verification (including nonempty root/history contexts) use native `crypto.subtle`. Native JWK import validates public/private consistency. An unsupported runtime fails explicitly; there is no hidden JS backend fallback. The generated/retained AKP seed/public-key format and RFC 9964 JWS bytes are unchanged.

Noble remains for deterministic pure root/history signature generation and the expanded root keys it requires: Web Crypto does not expose the required deterministic signing mode. Synchronous SHA3-512 operations (DID derivation, small canonical digests, hash-bound authorization/state keys) retain noble because Web Crypto digest is asynchronous. Original-vault integrity hashes and large export/response content digests use native asynchronous SHA3-512, with exactly the same bytes, encoding and limits. Native/JS backend selection is not an algorithm/profile change and does not add PQC to the external classical exceptions above.


## Primary-source and implementation checks

[RFC 9964 §3](https://www.rfc-editor.org/rfc/rfc9964.html#section-3) defines `kty: AKP`, mandatory `alg` and `pub`, with base64url encoding and no `priv` in public keys; §4 defines the private seed representation. This is the current JWK format, not an EC/OKP fallback. The [Cloudflare Web Crypto algorithm table](https://developers.cloudflare.com/workers/runtime-apis/web-crypto/#supported-algorithms) lists ML-DSA-44/65/87 and AKP import/export. Its [compatibility flag documentation](https://developers.cloudflare.com/workers/configuration/compatibility-flags/#web-crypto-modern-algorithms) requires `webcrypto_modern_algorithms`; this is distinct from Node's `node:crypto` support. The reference operator tests native key generation/import, signing/verification, context binding and SHA3-512 in its local Worker runtime. That test is not proof of a particular deployed Worker revision or universal browser support.

Deterministic root/history signing is a deliberate profile requirement for byte-identical retries. [FIPS 204 §§3.4 and 3.6.3](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf) warns that removing signing randomness makes side-channel, particularly fault-attack, mitigation harder. Do not use this signing profile on a platform where those attacks are a concern and cannot be mitigated. The JavaScript noble backend is not claimed constant-time, fault-hardened or HSM-protected. Ordinary native VC signing remains hedged; verifying a deterministic signature does not prove the signing device resisted leakage or faults.
