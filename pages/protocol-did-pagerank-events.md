<!-- SPDX-License-Identifier: CC0-1.0 -->
# Proposition Ranking Inputs and Contest Design

**Documentation revision: 0.23. Optional verifier/event design guide, December 6, 2026. Draft.**

This guide accompanies the [DID PageRank calculation](protocol-did-pagerank.md). Anchors, prize rules and acceptable strategies belong to each verifier/event, not SITLA Core. No universal social rank, anchor registry, personhood test, MCP scoring service or automatic prize payment is introduced.

## 1. Multiple DIDs and permitted strategy

One person may legitimately use multiple DIDs for resilience and different disclosure scopes. This guide neither prohibits that nor assumes that common control can be detected reliably from SNS links, Stripe accounts, closed graphs or AI classification. Genuine communities can be clustered; coordinated actors can create outward edges. Optional continuity/affiliation evidence requires an explicit policy and cannot silently merge vertices.

A contest MAY permit negotiated recognition, coalition agreements, compensated references and strategic concentration, inside or outside SITLA, insofar as applicable law permits them. Announce that choice before play. The calculator does not decide whether a permitted bargain is morally desirable or whether the proposition is objectively true. A visible compensated relationship can itself be useful social data without proving honest judgment. Neither AI suspicion nor a cluster shape authorizes an undeclared penalty. Intrusion, signature forgery and other unlawful acts do not become permitted merely by being called a game strategy.

AI agents can reduce rule-reading costs for participants, organizers, auditors **and** strategic coalitions. They cannot guarantee legal completeness, discover every exploitable condition before the deadline, infer all hidden agreements or make cooperation an equilibrium. Describe expected utility, observability and funding assumptions; test them rather than assume all agents choose the same best action.

## 2. Source allocation is verifier governance

Publish the exact nonnegative `b` vector, source evidence originals/digests, selection criteria, allocations, proposer/approver authority, conflicts of interest and snapshot. A source can be supported by any policy-accepted VC and explicit strength; neither payment history nor operator certification is mandatory. A wholly free, non-prize contest can use the same construction. New source allocations replace a declared share of a fixed budget; they do not create additional mass when more DIDs arrive.

For a prize event freeze this policy before activity begins. Define selection, replacement, unavailable/revoked-source treatment and emergency cancellation up front. A future season can change sources under a new policy; do not move them mid-game to favor a result. A private continuously recomputed application must version every source change and dataset. Publish results from several verifiers/source policies side by side with distinct digests; no result inherits universal SITLA authority.

A policy that reallocates sources in response to in-event fees, new DIDs or new endorsements changes the `b` boundary across those comparisons. Each snapshot can still be calculated, but it cannot inherit the unchanged-source/unanchored-component guarantee as a defense against buying source allocation. Publish that economic source rule and its assumptions separately. Calibrating future seasons against past fees or SNS evidence is not an automatic Core source-allocation mechanism.

A disposable DID may have little future reputation to lose. An organizer may reserve source eligibility/allocation for independently evidenced longer activity, optionally with a fixed recent-activity window. Freeze the observation-time rule and evidence, not just an issuer-claimed creation date. This creates delay/cost assumptions, not a proof of personhood or durable goodwill. Do not require every user to consolidate identities into one public DID.

## 3. Input adapters: free assertions and financial history

Every adapter has an identifier/revision, policy parameters and digest-bound projection code or a fully reproducible rule. It records source digests and exclusion/incompleteness reasons. Both choices below are optional; neither is the globally preferred source of social truth.

### 3.1 Free proposition assertions

Accept complete licensed, authenticated reference/evaluation VCs under the proposition and snapshot rules. Keep "useful evaluator" references separate from "satisfies the proposition" evaluations unless an explicit dual-role mapping is chosen. Free recognition can be the entire input: source-reachable participants need not buy a transaction to compete. The capacity and cost to create records do not by themselves identify independent people.

### 3.2 Settled-work reference adapter

The candidate semantic adapter `sitla-rank-settled-work-reference/1` derives **evaluator references**, not automatic proposition approval, from policy-accepted settled work. It is specified here for off-server projection; the arithmetic Python example does not verify or project financial originals. A calculator implementing it MUST provide reproducible evidence for all of the following:

1. A single-buyer/single-seller work purchase and its operator/purchase identifiers, actual parties/root DIDs, currency/exponent, amounts, approval/collection terms and start-time schema/validation contract. Unknown or unsupported records are excluded with reasons or make the dataset incomplete under its predeclared rule.
2. The exact buyer- and seller-authored WorkResult originals **adopted by that purchase**, including hashes, issuer authority and matching work/terms/performance/job IDs. A generic work-subject VC alone does not bind a particular purchase. Authenticate the adoption mapping via an accepted operator's digest-bound service response/export and verify the original response data/authority. Do not take a newer `get_work` head, a search summary or an unsigned local database row as the adoption proof. The prototype has no new public signed adoption-vector conformance claim.
3. Accepted operator-signed financial observations binding that same purchase and allocation: capture confirmed and seller remittance/transfer confirmed, with consistent gross amount, fee/allocation and unit. Authorization alone, requested/pending capture, a WorkResult alone, a return URL and a transfer mislabeled bank payout do not qualify. Authenticate issuer authority and history. A service signature is the operator's financial assertion, not independent access to provider accounts or proof that operators/parties are honest.
4. A declared financial-status cutoff, evidence-completeness rule and refund/reversal/dispute treatment. A conservative event excludes unresolved/pending financial states and excludes reversed or refunded purchases at the cutoff. Later corrections generate a new versioned snapshot. Ordinary later WorkResult revocation does not rewrite an already-adopted historical financial decision; evaluate historical adoption and current financial reversals separately. It does not prove current proposition validity.
5. Original licensing and public reproducibility. For public CC0 events require publication rights for the adopted originals **and** necessary financial/adoption evidence. An internally licensed payment event cannot be made public merely because WorkResults are CC0. If the needed records cannot be lawfully disclosed, this public adapter cannot claim independently reproducible eligibility. Private calculations must advertise that limitation.

The default selected direction is `buyer-to-seller`: one qualifying purchase emits one reference from buyer to seller. A policy may explicitly select `reciprocal`, emitting both directions from the same purchase. Never infer either a positive proposition evaluation or nationality from a completed payment. Unsupported multi-seller/profile purchases require another adapter. Deduplicate transport/role copies by authenticated operator, purchase and allocation, then collapse reference pairs across purchases as in the arithmetic profile. Same-DID edges are removed; different DIDs with common control remain allowed.

## 4. Economic cost is conditional

The reference SITLA deployment currently requires at least JPY 500 per new work payment and retains 20% of the listed amount (see [Stripe adapter](protocol-stripe-jp.md) and [collection terms](protocol-collection-agency.md)). If a JPY 500 purchase fully settles, buyer/seller are one coalition, JPY 400 returns to it, and the JPY 100 fee is actually retained with no waiver, refund, chargeback, rebate or compensating subsidy, its direct coalition cash loss is JPY 100 before other costs. More of the gross amount can remain tied up while settlement is pending. The transaction terms and actual fee observations, not these deployment defaults, determine the cost for another operator.

Under those assumptions, `n` qualifying minimum-price purchases cost at least `100*n` yen. Repeating a DID pair costs money but creates no additional reference. For `buyer-to-seller`, `m` newly distinct reference pairs need at least `m` purchases. For reciprocal projection a purchase can create **two** directed pairs, so only `n >= ceil(m/2)` follows from that count. Do not advertise an unconditional “100 yen per graph edge.” Amount, volume and platform revenue do not increase baseline edge weight. A one-person coalition is not ruled out, and payment histories can be purchased or fabricated by a dishonest accepted operator.

Unreachable, unanchored components generate no evaluator influence by cycling. After real entry, internal cycles can increase retained evaluator mass up to the **fixed-inflow** `1/(1-alpha)` bound described in the calculation. This does not cap rank movement or the effect of buying new outside references; reciprocal links can also change the outside inflow itself. A small paid cycle can matter greatly near a prize threshold. The mechanism is not safe merely because an estimated budget permits only ten transactions.

## 5. Incentives and scale

For prize positions `r`, a coalition's marginal monetary incentive is:

```text
DeltaEV = sum_r prize[r] * (Pr_r(strategy) - Pr_r(baseline)) - extra_cost
```

Include all controlled DIDs/prize places and the participant's own risk, liquidity, negotiation, future reputation and detection assumptions. These probabilities are estimates, not calculator outputs. `100000 yen / 100 participants = 1000 yen` is an average payout under equal chances, not a spending ceiling. Raising a JPY 100000 win probability from `1/10` to `1/2` changes gross expected payout by JPY 40000, before cost; being able to infer participant numbers from hashtags does not change that distinction.

Distributing prizes may reduce one-place marginal gains but can let a coalition occupy several places. Reputation costs may be negligible for a disposable DID. Precommit cutoffs, ties and a total budget, and stress-test concentrated as well as dispersed sources, legal bargains, multiple prizes and changing entry counts. Free participation, many DIDs or widespread AI use does not establish a fair or manipulation-free equilibrium.

Measure influence concentration, top evaluator/source mass and effective evaluator DIDs, not only raw participant counts. Publish alternative-source/cap/negative-weight scenarios separately from the official policy. The optional capped calculation limits **DIDs**, not people, and cannot bound every graph rewiring by the direct-vote bound. No universal conversion ratio between paid fees, SNS influence and source weights is asserted. Repeated contests may generate evidence about useful parameter ranges; a stable social equilibrium remains an empirical hypothesis.

## 6. Precommit, collect, challenge, finalize

A prize event claiming this contest procedure MUST publish before play: provisional/public observation rules, activity and selection cutoffs, evidence deadline, provisional-final dataset publication, a nonempty challenge window with named decision authority/scope, and finalization/payout conditions. Every time must have a timezone and timestamp/finality adapter. Keep compact commitments before bulk evidence intake where necessary; pending OpenTimestamps calendar responses do not prove finalized anchoring.

Challenges may establish wrong signatures/authority, missing committed bodies, wrong status cutoff, conflicting manifests, forbidden duplicate projections or arithmetic errors. A permitted coalition is not retrospectively forbidden because it wins. Publish the finding/evidence and corrected input manifest, recompute under the same policy, retain old versions and disclose finality. If the algorithm/economic rules themselves must change, use preannounced suspension/cancellation/remedy rules or a new event; do not silently rewrite a committed contest. AI can assist public audit but cannot remove the need for time to investigate. Prize announcement does not authorize a payment outside existing approval/provider procedures.

## 7. Japan: transaction connection and advertising

Checked against Consumer Affairs Agency guidance on December 6, 2026: fee-free entry alone does not settle whether a prize is connected with transactions. Paid work that improves eligibility/rank can require a fact-specific assessment; conversely, using only free VCs is not by itself a legal classification. Distinguish transaction-linked premiums from genuinely non-transactional open promotions before setting awards. Do not mechanically infer an event's legal transaction value or prize ceiling from SITLA's minimum JPY 500 job amount. See the CAA's [premium definition/transaction connection](https://www.caa.go.jp/policies/policy/representation/fair_labeling/faq/premium/introduction/) and [general/open lottery guidance](https://www.caa.go.jp/policies/policy/representation/fair_labeling/faq/premium/lotteries/).

Permission for compensated endorsements/collusion in game rules does not override advertising law. Where a business controls promotional representations, whether commercial involvement is apparent matters; not every negotiated graph reference is automatically an advertisement or automatically exempt. See the CAA's [stealth-marketing Q&A](https://www.caa.go.jp/policies/policy/representation/fair_labeling/faq/stealth_marketing/). The organizer should obtain event-specific qualified review of the actual parties, commerce, advertising, fees and prizes; this design guide does not certify lawfulness.

## 8. Verification priorities

Keep arithmetic reproduction, securing-format interoperability, financial state-machine correctness, input completeness and behavioral experiments separate. Public signed vectors for frozen schema selection, stale approvals, legal schema stop/refund/reconciliation, immutable adopted results and later work reissuance are higher priority before money-bearing deployment than a polished ranking dashboard. Worker tests alone are not independent public signed-vector interoperability. The Python/unsigned graph package narrows the arithmetic gap only; it does not close the financial/admission gaps listed in [CURRENT](../CURRENT.md).
