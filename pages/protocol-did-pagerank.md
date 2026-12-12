<!-- SPDX-License-Identifier: CC0-1.0 -->
# DID PageRank Reference Calculation

**Documentation revision: 0.25. Candidate calculation profile: `sitla-did-pagerank-reference/1`. Experimental reference specification, December 2, 2026.**

*A verifier computes a score for a particular proposition under an explicit policy. SITLA does not assign a universal score to a person or DID.*

## 1. Purpose and status

This reference describes a PageRank-derived calculation for propositions evaluated through other parties' signed judgments: appreciation of a culture, contribution to a community, or another purpose-defined quality. An identity or qualification credential may be relevant evidence under a verifier's policy, but is not necessarily a measurement of the proposition itself. A contest can let participants choose their own reasons for recognition without giving nationality, identity documents, follower counts or operator endorsement an automatic score.

The calculation separates nonnegative **evaluator influence** from a signed **proposition score**. A DID with no accepted evaluations starts at score zero. Negative evaluations and separately authorized penalties can make its score negative. A score is an aggregate of selected assertions, not a probability that the proposition is true, proof of citizenship, or a measurement of objective human worth.

This is an optional, off-server reference calculation. It adds no Core conformance requirement, mandatory operator service, MCP tool, globally authoritative ranking, new securing format or automatic payment instruction. Existing signed originals keep their original meaning. The candidate identifier names this document's calculation rules, not a deployed capability or a standardized DID method. A bounded Python `Fraction` calculator and unsigned normalized-graph vectors are published in [the arithmetic package](../artifacts/did-pagerank-v1/README.md). They verify arithmetic only, not VC admission, payment/provider truth, timestamp completeness, signed interoperability or successful live contests. The separately named experimental capped variant is defined in section 13; it MUST NOT be labeled as the baseline `/1` calculation.

The requirements below apply only to a calculator claiming this candidate profile. A verifier may choose another algorithm or extend this one, but MUST identify the changed rules and MUST NOT label incompatible results as this unchanged calculation. Existing [online admission](protocol-online.md), [signed license policy](protocol-online.md#41-signed-license-and-recipient-metadata), [DID history](protocol-did-history.md) and issuer-acceptance boundaries still apply.

## 2. A calculation has a proposition, policy and snapshot

**RANK-1.** A calculation MUST bind the following inputs before deriving edges or scores:

| Input | Required meaning |
| --- | --- |
| Proposition | An absolute URI, revision or content digest, and a human-readable statement of the evaluated quality and scope |
| Verifier | Calculator DID and the authority/policy under which it publishes results |
| Policy | Accepted assertion types and issuers; versioned input adapters; verifier-local influence-source allocation and governance; all parameters; conflict/status/time/penalty rules; explicit time-decay choice including none |
| Snapshot | Exact input manifest, raw-original digests, authority/status evidence and evaluation cutoff |
| Numerics | Iteration count, output quantum, rounding and tie rules |

Two calculations are directly reproducible only when these inputs match. Different verifiers can publish different results for the same DID and proposition. Different propositions MUST NOT silently share negative evaluations, influence or penalties. Cross-proposition use requires a declared adapter and a separately identified policy.

The anchor vector is a calculator/event input, not a Core DID/VC class or SITLA-wide privileged identity. Core has no global anchor registry or operator-issued social authority. Multiple DIDs per person are legitimate for resilience and selective disclosure of whole credentials; graph structure, registrations and payment relationships cannot identify or forbid common control in this reference.

The policy MUST distinguish evaluator-reference assertions from proposition evaluations. "I regard this person as a useful judge of this proposition" and "I regard this person as satisfying this proposition" are different statements. A contest MAY explicitly map positive recognition to both roles. Such a mapping is a disclosed assumption, not an implication of a generic endorsement VC. Negative evaluations never become evaluator-reference edges in this candidate profile.

## 3. Admit complete originals before projecting the graph

**RANK-2.** Each adopted assertion MUST be bound to its complete issuer-signed original, issuer authority, proposition and target DID. Validate the supported securing format and issuer/key authorization before accepting an edge. Signature validity alone does not establish issuer expertise, honest judgment, independent personhood or current status. The policy MUST specify whether unknown status is admitted, excluded or leaves the calculation incomplete. It MUST NOT silently describe unknown status as valid.

An input adapter maps accepted originals to one of these roles:

| Role | Projection |
| --- | --- |
| Evaluator reference | Issuer DID `i` references evaluator DID `j` for this proposition |
| Positive evaluation | Issuer DID `i` positively evaluates subject DID `j` for this proposition |
| Negative evaluation | Issuer DID `i` negatively evaluates subject DID `j` for this proposition |
| Penalty evidence | A policy-authorized determination, rule identifier, affected DID and nonnegative deduction |

The [contest and input-adapter guide](protocol-did-pagerank-events.md) defines concrete free-assertion and settled-work projection choices, source-allocation governance and economic assumptions. Financial references are not automatic positive proposition evaluations.

Reasons and evidence references MAY accompany an assertion. This reference does not interpret free text, infer sentiment, judge cultural identity or add points for the quality of a reason. A policy that uses those contents introduces a separate evaluation method. Arbitrary third-party assertions cannot authorize a penalty merely by naming themselves penalty records.

Construct a finite vertex set `V` containing all admitted issuers, targets, anchors and explicitly included candidates. Treat exact root DIDs as distinct vertices. Do not infer a shared natural person from a key, service registration, Stripe connection or SNS URL. A root change does not silently merge scores or rewrite old subjects; any identity-continuity adapter belongs in the policy and changes the input projection. Historical authority evidence remains available for signature verification.

**RANK-3.** Remove self-reference and self-evaluation edges. A distinct issuer/target pair contributes at most one evaluator-reference edge and at most one proposition evaluation for the calculation. Multiple copies, upload IDs, delivery receipts or reissued equivalent assertions MUST NOT multiply weight.

The baseline resolves one issuer/target/proposition's evaluations as follows: if all otherwise eligible originals agree in sign, keep that sign once; if both signs are present, exclude the evaluation pair as conflicting and record the conflict. The same rule applies regardless of submission order. An event may instead use an issuer-signed final manifest selecting one assertion per pair; the policy MUST select this manifest mode in advance. In manifest mode, exactly one distinct valid selection manifest per issuer is accepted; conflicting manifests exclude that issuer's selected outgoing edges and are reported. Byte-identical manifest retries are not conflicts. Selection is limited to eligible originals; a manifest cannot create an edge without its original.

Revocation and supersession rules apply before conflict resolution, at the declared snapshot. A collector's arrival order, an untrusted `validFrom`, or the order of a database query is not a conflict-resolution rule. Missing selected originals make a submitted manifest incomplete: do not remove those members and silently renormalize the remaining edges. Collect them within the declared evidence period or exclude the issuer's selected outgoing edges with an explicit incomplete-manifest observation. An event may make complete submission a participation condition.

## 4. Compute evaluator influence using nonnegative references

**RANK-4.** The policy fixes a nonnegative anchor vector `b`, whose entries sum to one. These are evaluator-influence allocations, not proposition-score grants. New vertices MUST receive zero anchor allocation unless the policy explicitly allocates some of the existing budget to them. Adding a disconnected, unanchored DID MUST NOT redistribute the existing anchors.

For each issuer `i`, let `R_i` be its distinct accepted evaluator-reference targets. Define the row-substochastic matrix `T` by:

```text
T[i,j] = 1 / |R_i|   if j is in R_i
T[i,j] = 0           otherwise
```

An issuer without references has a zero row. Unused influence is not redistributed to all vertices or recycled into a self-loop. Set `0 <= alpha < 1`, initialize `a^(0) = 0`, and compute:

```text
a^(k+1) = (1 - alpha) * b + alpha * transpose(T) * a^(k)
```

The reference target is the unique fixed point:

```text
a* = (1 - alpha) * b + alpha * transpose(T) * a*
```

`T` has nonnegative entries and row sums at most one, so multiplication by its transpose has induced L1 norm at most one. The update is a contraction with factor `alpha`. Consequently it has a unique fixed point, all influence values are nonnegative, their sum is at most one, and:

```text
||a^(k) - a*||_1 <= alpha^k
```

This is a leaky personalized PageRank variant: dangling vertices lose the unforwarded part of their influence. Do not substitute another library's dangling-node reset, per-node teleportation, renormalization or convergence rule without declaring a different calculation.

A zero proposition score does not mean zero evaluator influence. Conversely, if every influence source is zero, this homogeneous graph cannot generate influence from nothing. A verifier wishing to avoid named anchors can define another source-allocation rule, but MUST disclose its assumptions. Uniform allocation over freely created DIDs changes existing allocations when DIDs are added and does not provide this profile's fixed-anchor Sybil boundary.

## 5. Compute positive and negative proposition scores

**RANK-5.** Let `d_i` be the number of distinct targets that issuer `i` evaluates after admission and conflict resolution, counting both signs. Define:

```text
Eplus[i,j]  = 1 / d_i   if i positively evaluates j, otherwise 0
Eminus[i,j] = 1 / d_i   if i negatively evaluates j, otherwise 0
```

An issuer with no evaluations has zero rows. The combined outgoing evaluation budget is at most one. Positive and negative budgets MUST NOT each be independently expanded to a full additional budget. This baseline uses equal edge weights; severity, follower counts, money, text length, repeated messages and VC quantity do not increase them.

At the fixed point, the conceptual values for target `j` are:

```text
P[j] = sum_i a*[i] * Eplus[i,j]
N[j] = sum_i a*[i] * Eminus[i,j]
C[j] = P[j] + N[j]
S[j] = K * (P[j] - lambda * N[j]) - D[j]
```

`K > 0` is a fixed display scale, `lambda >= 0` is the relative negative-evaluation weight, and `D[j] >= 0` is a separately authorized deduction in display-score units. The default is `D[j] = 0`. With `lambda = 0`, negative evaluations still consume an issuer's combined budget but do not subtract points. `C` is weighted evaluation mass, not a confidence probability or count of independent people.

For published finite-iteration results, substitute the policy's `a^(k)` for `a*` everywhere. Do not use different iterations for different targets. The numerical contract is defined in section 7.

Without penalties, every target's score lies between `-K * lambda` and `K`; total `C` across all targets is at most one. With penalties the per-target range is `[-K * lambda - D[j], K]`. Negative scores are real-valued aggregates; they do not require negative transition probabilities. No per-snapshot percentile, centering, z-score or division by the largest observed score is applied. `K` is fixed before the calculation.

**RANK-6.** A DID with no accepted incoming evaluation and no penalty has score exactly zero, even if it is an anchor or referenced evaluator. Negative scores MUST NOT automatically reverse that DID's judgments, reduce evaluator influence, or propagate through another negative edge as a positive judgment. "An evaluator I distrust dislikes B" is not evidence in this calculation that B satisfies the proposition.

Publish `P`, `N`, `C`, `D` and `S` separately. Unobserved (`P=N=D=0`), contested (`P>0` and `N>0`) and penalty-only states remain distinguishable even when net scores are equal. A decision-maker must choose how to treat missing evidence; zero MUST NOT be presented as proof that an unobserved person lacks the quality.

## 6. Penalties are policy-bound determinations

**RANK-7.** A policy using deductions MUST list the eligible rule violations, authorized adjudicators or deterministic evidence checks, deduction amounts/caps, duplicate-event handling, cutoff and correction/appeal procedure. Accepted deductions sum to `D[j]` under those rules. Their derivation and evidence MUST be reproducible or explicitly identified as an adjudicator's judgment. Repeated copies of one determination cannot multiply the deduction. A subjective negative evaluation does not automatically establish a rule violation.

For example, a contest can allow coordinated endorsement and many DIDs while penalizing a provable, conflicting signed final submission. The penalty rule must be announced before the relevant action. A newly invented disqualification or a blanket deduction based only on an unverified allegation is not a conforming application of a precommitted policy. Deductions do not rewrite original VCs, blacklist the person across propositions, or automatically transfer to a new DID.

## 7. Fix finite computation, rounding and ranking

**RANK-8.** Parameters MUST be finite exact rationals, represented as integer numerator/positive denominator pairs or a declared equivalent exact decimal encoding. Weights `1/d_i` and `1/|R_i|` are exact rationals. NaN, infinity, floating-point-dependent iteration stopping and silent parameter defaults are not accepted. Fix an integer iteration count `k >= 1` and positive output quantum `delta` in the policy.

The normative result is the exact rational result after those `k` iterations from zero. An implementation MAY use floating point or interval arithmetic if it establishes the same quantized outputs; it MUST resolve ambiguous rounding boundaries with sufficient precision rather than assume its platform's last bit is authoritative. Exact rational arithmetic is a specification baseline, not a claim that it is efficient for every graph size. Publish resource limits and do not label partial processing complete.

For each published numeric field, divide its exact value by `delta`, truncate toward zero, and publish the resulting integer tick count as a decimal string. Zero has one representation, `"0"`. The display value is `ticks * delta`. Quantize only after the calculation; do not round influence or edge weights at each iteration. Parameter and tick encodings contain no locale separators.

Rank candidates by descending score tick count. Equal tick counts are tied; deterministic display order within a tie is ascending UTF-8 bytes of the exact DID. An award policy MUST separately specify shared places, cutoff ties, rounding of money and any tie-break award rule. JSON object order, submission time and implementation-specific sort stability are not award tie-breaks.

A suggested event preset, which MUST still be explicitly selected, is:

| Parameter | Value |
| --- | --- |
| `alpha` | `1/2` |
| `lambda` | `1` |
| `K` | `100` |
| `k` | `64` |
| `delta` | `1/1000000000` |
| Penalties | None unless predeclared; otherwise zero |
| Anchors | Fixed, disclosed evaluator DIDs and allocations |

Before quantization, truncating the iteration introduces at most `K * max(1, lambda) * alpha^k` absolute score error relative to the fixed point, assuming the same deductions. The preset bound is less than `5.5e-18` score units. Quantization introduces less than `delta` additional absolute error per field; a tiny fixed-point error does not guarantee identical ticks at a boundary. The finite-iteration value, not a separately rounded fixed-point approximation, defines this profile's output.

## 8. Small worked example

Use anchor `A` with `b[A]=1`, `alpha=1/2`, and the sole evaluator-reference edge `A -> B`. `B` has no evaluator references. From iteration 2 onward, `a[A]=1/2`, `a[B]=1/4`, and every other influence is zero.

Let `A` positively evaluate `C` and `B` negatively evaluate `C`. Both have one evaluation target. With `K=100`, `lambda=1`, `D=0`:

```text
P[C] = 1/2
N[C] = 1/4
C[C] = 3/4
S[C] = 100 * (1/2 - 1/4) = 25
```

`A` and `B` have score zero because neither receives a proposition evaluation. `C` can receive a positive score without gaining evaluator influence: this policy separates those roles. Repeating `B`'s negative VC does not change the score. In a separate snapshot where only `B` evaluates `C`, `S[C]=-25`. With no proposition evaluations and no penalties, all scores are zero despite the same influence graph. An accepted deduction of 30 changes the first snapshot's `C` score from 25 to -5 without changing evaluator influence.

Adding unanchored `X` and `Y` that reference each other and evaluate `C` changes none of these values, provided no evaluator-reference path from an anchor enters that component. These are unsigned arithmetic examples, not signed conformance fixtures or a deployed scoring service.

## 9. Preserve evidence and make recalculation possible

**RANK-9.** A result package MUST identify the calculation profile, proposition, verifier, policy digest, input-manifest digest, projection mode, iteration count, numeric encoding and all parameters. It MUST include candidate rows with exact DIDs, numeric ticks, rank/tie groups and separate observations for conflicts, missing evidence, status and penalties. Publish the projected edges and anchor vector or enough authenticated data to reconstruct them exactly. Version and digest the projection adapter as well as the arithmetic algorithm.

Use the current suite's SHA3-512 over exact UTF-8 compact-JWS bytes to identify an original, with an explicitly labeled digest encoding. Do not substitute an upload ID, decoded/reserialized payload, signature-stripped object or a different digest of a JSON string. Manifests and policies require a declared canonical byte encoding, member ordering and digest algorithm; their digests must bind the bytes actually distributed. An export may retain other explicitly labeled integrity or timestamp algorithms without relabeling them SHA3-512.

The calculator MAY sign a complete result VC whose issuer is the calculator and whose claims bind the result-package digest. This is that calculator's assertion. It establishes neither SITLA approval nor acceptance by another verifier. This document reserves no result VC wire schema and does not add a scoring-tool contract. A deployment must define its application schema and remain within existing VC/authority/HTTP budgets; a large result belongs in a digest-bound external package rather than an oversized VC.

For public contests, admit and redistribute only originals whose signed policies permit publication; a CC0-only policy is a suitable explicit choice. Private calculations remain subject to the original access/license restrictions and MUST disclose when independent public reproduction is unavailable. Public DID documents keep their existing CC0/no-allowlist contract. Publishing scores does not automatically authorize publishing restricted source credentials.

Originals, issuer authority and snapshot evidence MUST be retained for the advertised verification period. Shared hash-original availability depends on surviving user/dependency/operator pins and legal availability; an uploader closing its registration does not erase other valid pins. A calculator still cannot assume an upload URL will remain available for its verification period. A signed dataset proves the publisher committed to that dataset, not that it contains every eligible original. Publish the submission/completeness rule, receipt process and correction window separately.

## 10. Event operation can be independent of live scoring

An event MAY accept ordinary signed VCs, let services calculate provisional scores, and collect final evidence after activity ends. For an event claiming this reference’s contest procedure, its precommitted policy MUST distinguish the activity cutoff, issuer-selection commitment cutoff, evidence deadline, provisional dataset/result publication, challenge window and final ranking. Publish the challenge scope, decision authority and preannounced pause/cancellation conditions. A challenge does not authorize disqualifying an otherwise permitted strategy or changing weights retroactively. A non-event private calculation need not run a prize-event challenge process. If late selection is permitted, disclose that choice as part of the game. A pre-cutoff commitment can prevent later selection changes only for the exact committed bytes.

OpenTimestamps or another declared timestamp adapter can attest that committed bytes existed before an accepted anchor. It does not prove delivery, public availability, issuer independence, collection completeness or truthful claims. Preserve completed proofs and define anchoring/finality rules; a pending calendar response is not a finalized Bitcoin attestation. Proofs are detached from the complete signed VC, avoiding a self-referential commitment to an object containing its own proof. Timestamp evidence does not replace issuer-key authority or credential status evidence.

A compact signed report may commit to an external member list or Merkle root so that reports are fixed before large bodies are collected. Bind member counts, encoding and duplicate rules. Anyone may transport the committed originals; transport does not grant issuer or subject authority. Late delivery can satisfy a previously fixed commitment within the evidence period, but cannot add new members. The baseline manifest-incompleteness rule in section 3 prevents selective body delivery from silently concentrating an issuer's remaining weight.

Before evidence closes, every displayed ranking MUST name its provisional dataset and incompleteness. Independent services can calculate different provisional rankings from different observations. A final ranking is reproducible only against the same finalized manifest and policy. A page view, DM receipt, ranking result or prize announcement does not itself authorize payment; any paid work follows separate bilateral approval, result and provider requirements.

## 11. Mathematical guarantees and social limits

With fixed anchors and projection, this construction guarantees a convergent evaluator-influence calculation, bounded outgoing budgets, finite signed scores for finite deductions, duplicate-edge invariance and reproducible finite-iteration outputs. An unanchored component unreachable through evaluator-reference edges has zero evaluator influence, no matter how many internal reference or evaluation VCs it creates. Its members can still receive evaluations from influential outsiders. No claim is made that an arbitrary suspected attacker set is unreachable or that a supplied anchor is honest.

The calculation does not identify natural persons, prove that a cluster is fraudulent, prevent bribery or collusion, or guarantee that one actor cannot occupy several award places. An attacker can seek real references from anchors or other influential evaluators. Genuine communities can be tightly clustered; attackers can build outward connections. Growth in participation does not mathematically guarantee increasing fairness. Source allocation and graph reachability are explicit assumptions, not conclusions derived from VC signatures.

Negative evaluations permit coordinated harm as well as criticism. Deductions introduce adjudicator authority. Fresh DIDs can escape a prior DID's history when identity continuity is unavailable. Snapshot and status omissions, reference selection, denominator dilution and exclusion of conflicting or incomplete submissions can all be strategic. The event must state which strategies are allowed and record these effects rather than retrospectively invent violations.

Scores remain specific to the proposition, verifier, population, policy and time. Even with a fixed scale, changes in reference choices and population relationships change the measured context. Do not interpret a score as a calibrated probability, universal social rank, actuarial risk or a ready-made basis for public-service eligibility. Such uses require their own outcome validation, governance, corrections and decision rules. The reference does not certify them.

### 11.1 What the cycle bound actually bounds

Let `G` be a set with no anchor allocation. Holding the outside inflow fixed, define `q = alpha * sum_(i outside G) a[i] * sum_(j in G) T[i,j]`. At the fixed point its total evaluator mass `m = sum_(j in G) a[j]` satisfies `m <= q + alpha*m`, hence `m <= q/(1-alpha)`. With no internal forwarding, the same fixed inflow gives `m=q`; a closed internal cycle attains the upper bound. This is a bound on aggregate evaluator mass under a fixed boundary condition, not a bound on each target's score ratio, rank movement, number of winners or changes to outside influence. New external references or feedback to outside evaluators change `q`.

With anchor `A`, `b[A]=1`, `alpha=1/2`, and `A -> X`, the dangling `X` has mass `1/4`. Add an unanchored `Y` and `X -> Y -> X`: the limiting values are `a[X]=1/3`, `a[Y]=1/6`, and their total is `1/2`, twice `1/4`. At iteration `k>=2` the total is `1/2 - 2^(-k)`, strictly below that limit. A closed component with 50 helper DIDs has the same aggregate bound. If all component evaluators positively evaluate a distinct target `Z`, its incoming positive mass can likewise rise from `1/4` toward `1/2`. Thus paid/free cycling after a real entry **can** improve a controlled target's score, despite remaining bounded. Repeated transactions on unchanged DID pairs add no edge under section 3.

Without any anchor-reachable reference path, a component's evaluator mass remains exactly zero. This does not prevent its DIDs receiving scores from outsiders. It also does not establish one-person-one-DID or justify treating tightly connected communities as fraud.

| `alpha` | Maximum fixed-inflow retention factor `1/(1-alpha)` |
| --- | --- |
| `1/4` | `4/3` |
| `1/2` | `2` |
| `3/4` | `4` |

Reducing `alpha` reduces cycle retention but also attenuates long reference paths. Neither low `alpha` nor many participants guarantees a desirable award outcome. Negotiated references, concentrated anchors and threshold/tie rules must be stress-tested under the event's allowed strategies.

## 12. Evaluation required before an implementation claim

A future implementation should publish its source revision, parser/projection rules, resource bounds and independently reproducible positive and negative examples. Required cases include: zero observations; anchors without evaluations; a negative-only target; balanced positive/negative evidence; duplicate originals; self-edges; conflicting signs/manifests; missing selected members; an unanchored cycle; entry of a real outside reference; root/status changes; repeated penalty evidence; numeric boundary ties; and reordered inputs. Verify the finite-iteration arithmetic separately from signature, authority, admission and dataset-completeness checks.

Evaluate coordinated attacks, legitimate isolated communities, anchor sensitivity, top-K occupation and participant retention separately. A smaller manipulable total influence budget is not proof of fair prize allocation. The arithmetic package tests hand-derived values, conflicts, duplicate/self-edge removal, quantized ties, source-unreachable cycles and finite cycle amplification, plus the separately named cap. Manifest/signature/status/time/payment projection and empirical incentive checks are separate work. A single Python implementation is not independent cross-language reproduction, a benchmark on one host is not a capacity guarantee, and unsigned examples are not signed conformance evidence.

## 13. Optional capped evaluator profile

A calculator choosing `sitla-did-pagerank-capped/1` uses the same admission, combined evaluation budget, scoring, finite iteration and quantization as above, but MUST declare an exact rational `0 < cap <= 1` and replace only the influence update with:

```text
a^(0) = 0
a^(k+1)[j] = min(cap, (1-alpha)*b[j] + alpha*sum_i T[i,j]*a^(k)[i])
```

Clip every DID, including anchors, after each complete update; discard overflow and never redistribute or renormalize it. This is not clipping the final display score. Coordinatewise clipping is nonexpansive in L1, so the update is still an `alpha` contraction with a unique fixed point, total mass at most one, and the same `alpha^k` error bound from zero. Every evaluator's propagated and scoring mass is at most `cap`. A cap can suppress intended source allocations substantially; disclose that tradeoff.

Holding references, anchors and every other evaluator's judgments fixed, changing one DID's evaluation row changes a target's score by at most `K*(1+lambda)*cap`. This conditional direct-vote bound does not cover changing reference edges or all DIDs controlled by one person. For `m` changed DID rows the bound is at most `K*(1+lambda)*min(m*cap,1)` with the same fixed influence vector. Splitting control over more DIDs, recruiting intermediaries or replacing reference edges remains possible. A cap is not an enforced cap per natural person. Policy comparisons MUST label baseline and capped results separately.

## 14. Negative weight, time and presentation policy

The default `lambda=1` is not a recommendation for every contest. For example, `lambda=1/4` and `K=100` makes a sole negative evaluation from influence `1/4` contribute `-25/4`, instead of `-25`. Both signs still consume one combined outgoing budget. Even small negative weight can change close prizes, and reason text or requiring a reason VC is not proof against paid/generated spam. A policy may require a digest-bound, licensed reason/evidence VC for negative admission; check its signature/presence before projection, but do not secretly score its prose. Content-based adjudication is a separately identified method.

The snapshot policy MUST explicitly choose no time decay or define the time basis, cutoff, eligibility window/decay function, unknown/backdated-time handling and exact encoding. Signed `validFrom` alone is not proof of external age. A binary window (for example, independently evidenced records within 180 days) preserves this baseline's equal-edge arithmetic. Fractional edge/time weights or exponential decay change that arithmetic and require a separately specified profile; do not multiply weights silently under `/1`. Historical activity may determine eligibility or the fixed `b` allocations under a declared policy, without adding per-VC vote weight. Evidence of a long-lived DID does not prove an independent person and can be farmed in advance.

Keep signed `S` ticks as the authoritative result. Optional display fields include competition rank (one plus the number with strictly greater score ticks), tie group, `P/N/C/D`, and shortest directed evaluator-reference distance from a DID with positive `b`. Distance is a graph diagnostic, not a person's social distance; a highly scored target may have no reference path, and `alpha=0` or a short iteration horizon may give zero influence despite a finite graph distance. Do not introduce live percentile renormalization or infer an unmeasured typical score such as `0.001`.

Report vertex/candidate/positive-influence counts, total influence, maximum influence and the top-mass shares. For nonzero total influence define diagnostic shares `s_i=a[i]/sum(a)`, concentration `HHI=sum(s_i^2)` and `effectiveEvaluatorDIDs=1/HHI`. These diagnostics never feed back into the normative arithmetic. They count weighted DIDs, not independent people; ten thousand unreachable DIDs need not increase effective evaluator diversity at all. Publish source/cap sensitivity alongside, not instead of, the official fixed-policy result.

## References

- [The PageTrust algorithm: How to rank web pages when negative links are allowed?](https://perso.uclouvain.be/paul.vandooren/publications/deKerchoveV08b.pdf), Cristobald de Kerchove and Paul Van Dooren. Prior work on PageRank-derived handling of negative links; this reference does not claim to implement PageTrust or inherit its results.
- [Manipulability of PageRank under Sybil Strategies](https://www.eecs.harvard.edu/cs286r/courses/fall09/papers/friedman2.pdf), Alice Cheng and Eric Friedman. Background on the limits of ordinary PageRank under identity creation.
- [OpenTimestamps](https://opentimestamps.org/). Optional timestamping background; timestamp proof is distinct from graph admission and completeness.
