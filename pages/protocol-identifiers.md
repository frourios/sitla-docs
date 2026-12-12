<!-- SPDX-License-Identifier: CC0-1.0 -->
# DID Identity and Service Registration

**SITLA Protocol v0.24 — DID-only identity draft. License: CC0-1.0.**

## 1. External identity

**IDENTITY-1.** A holder-controlled DID identifies an external party, credential subject, presenter or recipient. Current native admission uses `did:sitla:v3` and [history/4](protocol-did-history.md). A service MUST NOT create an additional public account identity or require an operator account-binding VC. Internal database identifiers, storage layouts and routing records are implementation choices, not portable protocol identifiers.

A DID authenticates its described keys; it proves neither a unique person nor nationality, residency or legal identity. A person may use multiple independent DIDs. Matching email addresses, external social links, names, devices or payment-provider accounts do not establish cryptographic continuity or transfer authority.

## 2. Registration and login

**IDENTITY-2.** Registration verifies the deployment's contact/consent conditions, then verifies the supplied root descriptor, signed scoped key authorization and fresh operational-key possession. Email verification alone yields only a short-lived enrollment capability, not an identity or session. Native online authorizations bind `status_reference` to the service observation URL `/api/identity-status?did=<percent-encoded-root-DID>`, including after a root rotation. The response describes only this operator's local authority (`pending`, `active`, `deletion-pending`, `superseded`, `deleted` or `unknown`); it does not globally revoke or define the DID. Subsequent `request_login` and `verify_login` address the current exact `subjectDid`; sessions remain operator/resource scoped. Reusing a previously registered DID must not create a second independent controller association or revive a deleted registration.

The reference operator retains a private DID-to-registration routing map. Concurrent enrollment/rotation must not assign the same DID to different registrations. The map may remember superseded/deleted roots to prevent reassignment. It is not a public identity namespace or a statement that the operator owns the DID. Private IDs and binding/session counters grant no authority by themselves.

## 3. Sharing and discovery

**IDENTITY-3.** QR payloads and shared identity references contain the DID. A public profile or status endpoint is an optional operator resource locator, not an alternate identity or credential subject. Seller discovery returns the current DID and the holder's permitted public external links. A viewer independently checks the claims and issuer trust. Unknown or multiple active local matches are rejected; never route by name, email or a guessed historical relationship.

The reference profile locator is `/identity?did=<percent-encoded-DID>`. Its availability conveys no ownership of the subject and no automatic endorsement. The legacy `/accounts/...` identity routes and account-to-DID resolution tool are absent from current admission. Arbitrary task URLs, OAuth issuer origins, callbacks and processor IDs remain URLs/processor identifiers where those protocols require them.

## 4. Cryptographic continuity

**IDENTITY-4.** Operational-key replacement follows the same root's authenticated scoped authorization history. Changing a root produces a distinct DID and requires the valid dual-root transition, new-root control, existing service authority and consistent retained history/precommitment checks. Serialize the local registration change and session invalidation. An unknown base, fork, rollback or independently registered target DID cannot be accepted as an identity update.

A verified transition permits only the explicitly authorized local service update. It does not rewrite issued qualifications, confer another issuer's acceptance, or prove a single real-world person. Checkpoint VCs are observations, not recovery grants. External attestations, emails, provider rebinding or support requests cannot substitute for the required cryptographic authority.

## 5. Loss, damage and fresh starts

**IDENTITY-5.** SITLA offers no lost-key or device-failure identity recovery. Without the required cryptographic authority, create a new root and a fresh independent registration. No old settings, inbox, private credentials, sessions, mandates or funds become accessible merely because the same human, email or payment provider is involved. Existing debts, refunds, provider reconciliation and legally required records do not disappear; handle them through their applicable obligations without granting the new DID control of the old registration.

## 6. Contracts and historical evidence

**IDENTITY-6.** Work requests, approvals, results and financial records identify their actual parties by DID. Freeze the party DIDs and exact originals/hashes at the relevant agreement/payment start. Later rotation, registration deletion or a new registration must not change those historical identities or redirect a reserved payout destination. Financial continuation uses retained authorization and evidence, not discovery of the latest profile.

Future signed actions may use the newly authorized DID under the declared workflow. Verifiers evaluating old claims use their original subjects and cryptographic history under their own acceptance policy; there is no universal automatic inheritance. Export preserves original signatures and does not migrate local state, contracts, balances or issuer trust between operators.

## 7. Historical material and verification

The old `sitla-account/1`, `sitla-account-id/1`, `sitla-account-handle/1` and lifecycle/2 artifacts are frozen historical regression corpora. They are not current issuance, login, presentation or alias formats. Do not rewrite their signed bytes or admit them through a compatibility fallback. Current lifecycle receipts use `sitla-identity-lifecycle/3` with `subject_did`; implementation IDs stay outside that contract.

Worker tests cover DID-only enrollment/login and discovery, exact recipients, authorized root rotation, session invalidation, rejected old aliases and fresh starts without old authority. Public history/4 vectors independently cover the underlying chain signatures and conflicts; those checks alone do not certify the service's routing/database implementation.
