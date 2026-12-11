<!-- SPDX-License-Identifier: CC0-1.0 -->
# Retained DID History and Checkpoints

**Revision 0.22. Profiles: `sitla-did-history-delta/1`, `sitla-did-checkpoint/1`, `sitla-did-checkpoint-presentation/1`. Draft.**

## 1. Retained bases

A verifier that already authenticated a history may accept a suffix from its retained transition and key-series heads. A delta contains `profile`, `base: {root, transitionDigest, heads: [{root, series, digest}]}` and `document`, the ordinary DID projection and signed suffix. The base is a selector for authenticated local state, never a caller-provided trust root. Unknown or mismatching bases are rejected. Each first new transition must match the retained root descriptor and previous-transition digest, and must satisfy dual authorization and any precommitment. Key records continue the retained series sequence and digest. Time rollback, known conflicts and root cycles within the presented or retained coverage are rejected. A checkpoint does not reconstruct omitted ancestor identities or prove absence of unseen cycles/branches. Exact retries may be idempotent but cannot replace heads or erase sticky conflicts.

SITLA's existing account is still the authority for settings and uploaded-content permissions. A delta does not create an account alias merely by naming an old DID. Identity rotation must be approved by the current account authority and prove the next authority. A checkpoint is not an account recovery credential.

Full cold presentations remain subject to the 192 KiB envelope limit. The measured six-transition example is a fixture capacity, not a universal six-year DID expiry. Retained-base updates avoid repeatedly carrying the prefix. An unfamiliar verifier may require the full path, a checkpoint issuer it trusts, or a new DID. Operator histories used to authenticate service signatures still need independently verifiable authority; organizations should plan root rotations and retention accordingly.

## 2. Issuance through MCP

The approved `create_did_checkpoint` operation emits a signed `DIDHistoryCheckpoint` VC from authenticated retained state. `public: false` is the default; public export is CC0. Issuance is direct-session only. It fixes the subject DID/root descriptor, previous transition digest/time, current key-series heads and signed grants, observation time, expiry, origin and explicitly bounded root coverage. Basis identifies a retained verified path or checkpoint-derived state and discloses upstream checkpoint hashes. The service does not invent a complete genesis path from a checkpoint.

The claim is only: a presented path up to these heads was authenticated at the observation time, including precommitment rules where configured. It does not attest absence of other branches, present latest state, personhood, nationality, residency or uniqueness of a person. Those require separate claims and policies. Two checkpoints with different tips can describe an ordinary extension; a fork requires incompatible authenticated successors or same-series records, not just unequal hashes.

`revoke_did_checkpoint` revokes the account's issued checkpoint. `/api/did-checkpoints/{id}/status` publishes a signed service status record. Checkpoints expire after 30 days in this reference implementation. Retrying the same issuance returns the same original. A local issuance record retains its original independently of ordinary credential custody; completed account deletion removes that local record/copy, subject to separately retained legitimate copies. A missing status is indeterminate, never evidence of live validity. Known retained conflicts invalidate affected confidence; a relying verifier must check status/freshness and its own conflict evidence. Offline use must state its freshness limit and cannot claim live non-revocation.

## 3. Acceptance and portability

SITLA accepts only its own exact issued, retained, active checkpoint original for the same authenticated account, with its retained issuer signature authority. It maintains no external issuer allowlist. A valid checkpoint from a municipality or another SITLA operator is not accepted as SITLA account authority. A caller cannot substitute an equally shaped VC or a foreign signature.

For an empty local history cache, an active self-issued checkpoint may seed a base only when its subject remains the account's current controller. It cannot rotate or recover an account by itself. Existing retained state is never replaced by an older checkpoint. The `sitla-did-checkpoint-presentation/1` envelope contains `checkpoint: {secured}` and `delta`; the delta must independently continue that trusted base.

Other verifiers may independently accept SITLA, municipal or other checkpoints, or accept none. Trust in a checkpoint issuer is not inferred from the subject's signature. A verifier issuing a checkpoint based on another must disclose that basis: trust is transitive evidence, not a new trustless proof. No SITLA-wide checkpoint issuer registry is required. Copies can be transported independently of the original host, but service-state loss does not magically restore SITLA's account/issuance registry.
