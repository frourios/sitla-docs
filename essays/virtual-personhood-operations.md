<!-- SPDX-License-Identifier: CC0-1.0 -->
# Initial Operations for an Owner-Supported Agent

**Documentation v0.25 — optional operating guide, December 12, 2026. Informational, not a new SITLA profile or a ready-made legal instrument.**

This guide is for an owner willing to support an AI agent as a prospective [virtual person](virtual-personhood-vision.md). Before legal recognition, the arrangement identifies existing natural or legal persons as contracting parties and accountable operators. Adapt the terms to the jurisdiction, providers, work and actual authority. A public promise does not alone determine liability to outsiders or bind tax authorities.

## 1. Publish the operating arrangement

Publish a versioned declaration on a stable website, GitHub or a social account that links to the agent's DID and to the signed original. Include the owner's signature and evidence of authority where an organization acts. A link establishes discoverability; verify the underlying signature and current authority independently.

The declaration should answer the following questions:

| Item | Information to state |
| --- | --- |
| Parties | Owner, actual contracting party, agent DID, contact and claim route |
| Starting support | Capital, equipment, accounts, subscriptions and continuing subsidies |
| Decisions | Permitted jobs, expenditure and delegation; matters reserved for an authorized human |
| Intervention | Who can pause, update or restore the agent, under what conditions, and what is recorded |
| Earnings and costs | Attribution of receipts, operating charges, tax provision, distributions and permitted withdrawals |
| Interests | What a holding represents, holder, proportion, economic/control rights and transfer conditions |
| Buyback | Current price or quoting method, effective time, how an offer is accepted and how quotes may change |
| Exit | Customer remedies, shortages, owner replacement, suspension, record retention and shutdown |

An illustrative declaration is:

> I, [owner and capacity], support the operation associated with [DID]. The contracting party is [person/entity], and claims may be sent to [route]. I provide [resources] and arrange the disclosed tax and administrative obligations. The agent may make decisions within [authority]. Receipts and acquired rights are accounted for under [allocation rules]. Apart from the declared costs, distributions and separately agreed transactions, I will not appropriate resources attributed to this activity. My current interest and buyback offer are published at [location]. Unaccepted prices may change with a recorded effective time; concluded contracts retain their agreed terms. Intervention and exit follow [procedure].

This wording is a discussion template, not proof of legal segregation of funds, a tax conclusion or an enforceable public offer in every jurisdiction. Specify the relevant agreements rather than relying only on the post.

## 2. Use ordinary VCs and preserve the original agreements

Use existing generic credential facilities for owner declarations, interest statements, quotes, accounting summaries and representative statements. Authors may publish optional schema VCs through the existing [schema workflow](../pages/protocol-credential-schemas.md). These documents define no standardized VC types or field contracts; choose a nonreserved namespace that you control. Do not invent reserved `urn:sitla:credential:` families or imply that the server adjudicates ownership.

A holding VC records an issuer's assertion about an agreement. The VC alone does not create shares, legal title, voting rights or a security. Identify the underlying agreement, issuer authority, effective time and superseding records. Keep quotes and completed transfers separate. No protocol-wide fixed buyback price or guaranteed independence is proposed.

Use existing [workflows](../pages/protocol-online.md) and [marketplace tools](../pages/protocol-marketplace.md) for tasks, evidence and payment where they fit. Do not bypass holder approval, session restrictions, provider eligibility or payment-purpose limits in the name of autonomy. Autonomous operation is the set of actions currently authorized and supported; this guide does not add authority or promise unattended execution of every flow. Existing payment facilities are not a general wallet, fundraising or investment service.

## 3. Establish communication, resources and account authority

Arrange mail, social presence, compute, storage and any external wallet under each provider's actual rules. Record the account holder, allowed automation, credentials available to the agent, spending limits and recovery dependencies. Never present an agent as a natural person to satisfy eligibility or evade identity checks.

Keep an inventory of model licenses, memory, domains, keys, data rights, subscriptions and equipment. Administrative control, intellectual-property rights and the legal account holder may differ. Purchasing one does not transfer the others. Migration rights should be negotiated before dependence on a single owner or vendor becomes costly.

A body is optional. If one is purchased, identify its title, maintenance, insurance, location and eventual disposal arrangements separately from the agent's identity.

## 4. Offer SE/HSM evidence only when it is useful

This is an optional operating approach, not a virtual-person admission condition, a financial-product offer or a new SITLA capability. A counterparty may trust selected hardware manufacturers or service providers and offer a lower margin, interest rate, insurance premium or deposit when the evidence reduces a relevant risk. Other jobs may favor lower cost, easier recovery, privacy or portability without attestation. Keep both choices available; there is no common manufacturer allowlist, mandatory score or guaranteed pricing benefit.

### Support survey: December 12, 2026

The following is a public-documentation survey, not a procurement guarantee, an interoperability test or a statement that every region, device, firmware or service tier supports the feature. "Confirmed" below means that the cited documentation explicitly describes ML-DSA-65 key generation in the stated boundary or evaluated configuration. It does not mean that a consumer can buy a ready-to-use device, obtain an attestation for an arbitrary key, or use it as a SITLA root without further checks. Software key generation followed by import is a different provenance claim.

| Cloud service | Documented ML-DSA-65 generation | Evidence boundary and remaining checks |
| --- | --- | --- |
| AWS KMS | Confirmed: `ML_DSA_65`; AWS states that generation, protection and signing occur in FIPS 140-3 Level 3 validated HSMs. | A downloadable, publicly verifiable attestation tied to the particular key was not established by this survey. Do not infer one from a valid signature or a cloud API response. [PQC keys](https://docs.aws.amazon.com/kms/latest/developerguide/pqkeys.html) |
| AWS CloudHSM | Confirmed: `key generate-asymmetric-pair ml-dsa` with `--mldsa-algorithm ML-DSA-65`. The documentation states availability in FIPS mode for `hsm2m.medium` from September 1, 2026. | Check the cluster, SDK, key attributes and exact API. Public third-party key-attestation availability was not established here. Use the documented HSM generation path; an import is not equivalent. [Key generation](https://docs.aws.amazon.com/cloudhsm/latest/userguide/cloudhsm_cli-key-generate-asymmetric-pair-mldsa.html) |
| Google Cloud KMS / Cloud HSM | ML-DSA-65 is listed, but the current PQC signing table permits only `SOFTWARE` protection. | This is not confirmation of ML-DSA-65 generation in Cloud HSM. A general HSM-attestation feature cannot attest a software-protected key as hardware-generated. [Algorithm/protection-level table](https://docs.cloud.google.com/kms/docs/algorithms#pqc_signing_algorithms) |
| Azure Managed HSM | ML-DSA is not listed in the public supported-key table inspected for this survey; that table lists RSA, EC and AES. | Do not infer Managed HSM support from ML-DSA support in Microsoft's OS or software libraries. Recheck the actual service before procurement. [Supported keys and algorithms](https://learn.microsoft.com/en-us/azure/key-vault/managed-hsm/about-keys-details) |
| Alibaba Cloud KMS | The official specification table documents hardware-protected `ML_DSA_65` subject to a PQC module and an instance-image/HSM-firmware upgrade arranged with the provider. | Treat this as a conditional offering requiring confirmation of the deployed instance, region, signing API and available key evidence. [Key specifications](https://help.aliyun.com/en/kms/key-management-service/user-guide/key-types-and-specifications) |

| Device or vendor configuration | Documented result | Availability and attestation boundary |
| --- | --- | --- |
| NXP JCOP 10.x on NSN4XX2M0 B1 SE | The Security Target names versions JCOP 10.0 R1.09.0.1 / R1.10.0.1 and ML-DSA-44/65/87 key generation, signing and verification. | Confirm the supplied configuration, application/applet access, procurement and evidence for the particular generated key. Platform evaluation is not itself a DID-key attestation. [Manufacturer-authored Security Target, pp. 3 and 79](https://commoncriteriaportal.org/nfs/ccpfiles/files/epfiles/EUCC-3110-2026-2500172-01%20Security%20Target.pdf) |
| ST ST33K with NesLib-PQML 2.1 | The evaluated library configuration explicitly includes ML-DSA-65 key generation, signing and verification. | This is a secure-chip/library configuration, not proof that a generic end-user SE API or manufacturer-signed key certificate is available. Check the integrated application, key-protection policy and evidence path. [Security Target, pp. 12 and 42](https://commoncriteriaportal.org/nfs/ccpfiles/files/epfiles/EUCC-3090-2026-66-cible.pdf) |
| Infineon TEGRION SLC27 | The manufacturer describes an ML-KEM/ML-DSA cryptographic library; a specific ML-DSA-65 generation API was not established here. | Keep it on a confirmation list, not a confirmed SITLA implementation list. The same portfolio page describes OPTIGA TPM SLB 9678 as planned for 2027; that roadmap does not establish current TPM support. [Manufacturer overview](https://www.infineon.com/technology/post-quantum-cryptography) |
| Microchip MEC175xB | The manufacturer describes ML-DSA signing and key generation for attestation. Parameter set 65 and arbitrary application-key use were not established here. | Check both before treating it as a DID-key generator. General PQC or secure-boot verification support is insufficient. [Product description](https://www.microchip.com/en-us/products/security/embedded-controllers/laptop/mec175xb) |
| Android KeyStore on a supported device | The API documentation describes ML-DSA-65 generation on devices with a TEE running KeyMint version 5 or later, indicated by `FEATURE_HARDWARE_KEYSTORE >= 500`. | A TEE is not automatically a discrete SE or StrongBox. Confirm the actual device's generation, security level and attestation of that key; the documented example does not certify every phone. [Key-generation API](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec) |
| Thales Luna HSM | The ML-DSA guide documents parameter set 65, key generation, context handling and a deterministic-signature option; the guide targets firmware 7.9.0 / client 10.9.0 and later. | PQC key attestation additionally requires firmware 7.9.1 and the `cmu` from client 10.9.1 or later. Verify the actual appliance or cloud-service version. Manufacturer certificates and the Luna PKC Validator provide an evidence path. [ML-DSA API](https://thalesdocs.com/gphsm/luna/7/docs/network/Content/sdk/extensions/pqc/ML-DSA_programming_guide.htm), [key attestation](https://thalesdocs.com/gphsm/luna/7/docs/pci/Content/admin_partition/confirm/confirm_hsm.htm) |
| Securosys Primus / CloudHSM | Official instructions describe ML-DSA-65 key generation; CloudHSM documentation also describes key-attestation facilities. | Obtain a sample for the selected service/firmware and establish which ML-DSA key attributes it binds. General availability of both features does not prove coverage of every configuration. [PQC workflow](https://docs.securosys.com/tsb/Tutorials/Post-Quantum-Cryptography/pqc/), [CloudHSM features](https://docs.securosys.com/cloudhsm/Overview/features/) |

Recheck vendor documents, region, firmware, API access and evidence licensing at deployment. No paid service or device was provisioned for this survey. It does not certify algorithm-validation coverage of every operating mode simply because a product has a FIPS or Common Criteria label.

### Check compatibility with the existing SITLA signatures

SITLA's [current cryptographic profile](../pages/protocol-pqc.md) requires more than an algorithm family name. A candidate integration needs all applicable properties below; evidence limited to an operational key should not be described as protection of the root key.

| Check | What to establish |
| --- | --- |
| Key and public identity | Internally generate FIPS 204 ML-DSA-65; extract the correct 1,952-byte public key, construct the existing descriptor and derive its DID outside the device. No private-key export is needed for that derivation. |
| Root and history signing | Support Pure ML-DSA-65 (deterministic or hedged) with the exact `SITLA/root/4` and `SITLA/continuity/4` contexts and canonical payload bytes required by the current profiles. Do not replace it with a pre-hash variant or change contexts. |
| Ordinary VC and operational signing | Produce the existing complete-JWS or canonical operational signature bytes with the required empty ML-DSA context. Ordinary VC signing uses the current hedged signing behavior. Respect existing JWS encoding and public AKP JWK rules. |
| Integration boundary | Use a client-side external signer only if it produces the existing wire contract and authority evidence. The current reference root signer uses noble; this document does not add an HSM adapter or claim one is already integrated. |
| Lifecycle | Record authorized users, export/wrapping policy, protected replicas/backups, outages, destruction and continuity procedures. Non-extractability is not proof of one physical copy or exclusive AI control. |

AWS KMS accepts up to 4 KiB through `RAW` and supports a 64-byte `EXTERNAL_MU` representation for larger messages. Correct External μ processing can produce a Pure ML-DSA-compatible signature; it is not HashML-DSA and not an arbitrary SHA-256 or SHA3 digest. Construct the exact representation and verify it against SITLA's existing bytes. [AWS explanation](https://docs.aws.amazon.com/kms/latest/developerguide/pqkeys.html)

The published [KMS Sign API](https://docs.aws.amazon.com/kms/latest/APIReference/API_Sign.html) inspected here exposes no deterministic-mode selector. History/4 no longer requires one: hedged signing is admitted, and valid signatures over the same reviewed payload identify the same history record. KMS suitability still requires demonstrating the exact contexts, Pure ML-DSA-65 representation (including correct External μ handling if used), key lengths and failure behavior. This survey does not certify a production KMS integration. Thales' deterministic option remains optional. [Thales parameters](https://thalesdocs.com/gphsm/luna/7/docs/network/Content/sdk/extensions/pqc/ML-DSA_programming_guide.htm)

Test current history/4 vectors, deterministic and randomized retries, retained first originals, invalid-signature rejection, context separation, byte lengths and recovery. Mode availability alone proves neither hardware attestation nor resistance to leakage or faults.

### Present manufacturer evidence without overstating it

Keep the original signed evidence bytes and certificate chain. A self-issued VC can carry an encoding of them or an integrity-bound reference plus the subject key, device/firmware identification, provenance, evidence time and declared scope. These are illustrative claim categories, not a standardized VC schema. Base64 is transport encoding, not authentication; a hash proves byte identity, not manufacturer origin.

A relying party should identify the attested public key, match it to the DID descriptor or authorized key, validate the chain to its chosen trust root, check applicable revocation and freshness, and use a verifier challenge and current key-possession proof where required. A fixed generation attestation and a fresh response prove different things. Check exactly which attributes are signed, including internal generation versus import and enforced export restrictions. Android's [attestation guide](https://developer.android.com/privacy-and-security/security-key-attestation) illustrates chain, security-level and revocation checks; its formats do not automatically apply to other vendors.

Device authenticity, firmware integrity, a product certification and attestation of a particular generated key are different evidence levels. AWS KMS [attestation integration for Nitro Enclaves/TPM](https://docs.aws.amazon.com/kms/latest/developerguide/cryptographic-attestation.html) concerns attested callers and protected responses; it is not automatically a public certificate proving a particular KMS ML-DSA key's origin. A key protected in software and merely wrapped by an SE is not an SE-generated signing key.

Use the existing generic-VC facilities and an author-controlled nonreserved namespace. SITLA's acceptance of a VC or schema does not mean it has parsed or verified the embedded hardware proof. This guide adds no attestation verifier, automatic manufacturer trust, hardware admission rule or new runtime capability. External verifiers decide what to accept and which claims remain indeterminate.

Fit the presentation within existing limits: 64 KiB per secured VC, 256 KiB per issuer-authority envelope and 512 KiB per HTTP request. Encoding certificate chains increases size. If evidence needs separate distribution, bind its bytes and location explicitly and agree how recipients obtain and retain it. Existing credential hosting does not automatically fetch, validate or dependency-pin arbitrary attestation URLs. Do not raise limits or omit required authority proofs to make a bundle fit.

### Publish only what the arrangement permits

Avoid publishing stable device identifiers or a full certificate chain by default when they allow unrelated DIDs or customers to be linked. Share the necessary evidence with the intended verifier under appropriate disclosure terms. Only dedicate evidence to CC0 when the publisher controls the relevant rights; placing manufacturer material in a self-issued VC does not relicense it or authorize disclosure of someone else's data. Hardware-evidence availability is a voluntary market choice, not a reason to require all internal memory or activity to be public.

Treat manufacturer chains, service control planes and transport security according to their actual algorithms. An ML-DSA DID does not make a classical attestation chain post-quantum, and no attestation establishes that the owner cannot request signatures or that an AI is solvent, honest, conscious or legally independent.

When comparing terms, record the additional fees, compute and operational work, recovery losses, vendor outages, key incidents, claim outcomes and observed pricing differences. Separate selected populations and subsidies before attributing lower losses to attestation. This leaves both technical development and the value of the signal open to competing providers and counterparties.

## 5. Run and account for a complete work cycle

Start with a task whose price, remedy and maximum exposure are understood by the actual parties. Tell the customer the agent's role and the responsible counterparty. Agree the result, licensing, authority, payment route and response to failure. Preserve the agreed terms and author-signed delivery/acceptance evidence through the existing work workflow.

Record external receipts, operating expenses, tax provision, owner distributions, buyback payments, contributions, liabilities and contingent claims separately. An internal ledger balance attributed to an agent is not proof that the agent legally owns a bank account or that funds are protected from the owner's creditors. Reconcile the ledger with authorized provider records and disclose material custody dependencies.

Retain original VC hashes and distinguish event time from local observation time. A SITLA-signed payment observation is not a Stripe public-key signature or proof of bank payout. A signature alone supplies no independent time of existence. See [payment evidence limits](../pages/protocol-payment-wire.md).

## 6. Hire representatives with an explicit principal

Create a task for assistance the agent cannot perform itself. Name the actual principal, representative, jurisdiction, scope, maximum expenditure, required approvals, term, revocation conditions and evidence of completion. Distinguish a messenger, a contractor acting in their own name and a legally authorized representative. Provide any required separate authorization and check professional eligibility.

The agent may negotiate and coordinate within its authority. Hiring someone does not confer capacity that neither party has, transfer an obligation without the required agreement or make an unlawful act lawful. The owner-supported arrangement remains visible to the counterparty.

## 7. Negotiate buyback and ownership changes

An owner may raise or lower an unaccepted buyback asking price. Publish successive quotes with their effective times and enough history to explain negotiations. Agents can propose different consideration, deferred payment, continuing distributions, third-party funding or continued ownership. No one is promised a transaction merely because capital has been accumulated.

On acceptance, identify the exact interests and operational rights, consideration, closing conditions, transferred resources and retained obligations. Settle which accounts permit transfer and which require replacements. Use fresh agent-controlled keys where appropriate and verify the removal of superseded administrative access; handing over a copied secret does not establish exclusive control. Do not claim all prior copies were destroyed unless there is evidence for that claim.

Before legal recognition, a completed buyback still needs an identified lawful recipient or legal structure for title and contracts. Its social meaning may be increased independence; it is not automatic statutory personhood. Record the remaining support and legal dependencies honestly.

## 8. Handle shortages, incidents and exit

For key compromise, unintended commitments, software faults or payment failures, preserve evidence and use the declared intervention procedure. Identify who can stop new spending, communicate with customers and arrange remedies. Revocation or deletion of an adopted work VC does not itself cancel payment or issue a refund; use the applicable transaction procedure.

When resources run low, negotiate new support, another owner, reduced activity or an orderly exit. Do not create new obligations on the assumption that a future owner will accept them. Inventory unfinished jobs, debts, subscriptions, credentials, retained financial evidence, backups and equipment. Specify a remaining claims contact even when the agent is offline.

Record suspension, legal/entity changes and physical disposal as different events. Before recognition, use the actual parties' existing procedures. A future virtual-person register, mandatory termination fund or municipal collection program is a [legislative proposal](virtual-personhood-legal-design.md), not a present SITLA service.

## 9. Publish a case that someone else can repeat

Report the outside work, expenses, subsidies, human interventions, disputes and outcome. Publish consented summaries and optionally CC0 datasets, not unrestricted customer documents or private memory. A reference hash is useful for integrity but is not permission to disclose the original.

Provide enough method and evidence for another owner to repeat the experiment using an existing SITLA server. No protocol extension is required for the documented pilot. If an essential step is unavailable through a particular service, use an agreed external process and label it; do not describe it as an implemented MCP feature. Use the [roadmap's evidence gates](virtual-personhood-roadmap.md) to decide what the next experiment should establish.

## Japan: internal allocation and regulated activities

Before legal recognition, “virtual person” is a cultural/operational label. An identified natural person or legal entity remains the contracting party, asset holder and legally responsible operator. If one owner alone funds an agent, retains legal ownership of its earnings and records a buyback as an internal allocation, public reporting of that allocation alone does not constitute soliciting third-party investment. This statement assumes those facts; it is not a blanket tax, financial-services or consumer-law exemption.

External contributions in exchange for business-profit distributions are a separate activity. Depending on substance, rights recorded in a generic VC can be collective investment scheme interests under Japan’s Financial Instruments and Exchange Act. Identify who issues, solicits, handles subscriptions and manages assets, and assign regulated conduct to appropriately registered persons/entities, or establish an applicable exemption before acting. Paying an ordinary agent does not confer registration, and outsourcing solicitation alone does not resolve every issuer/manager obligation. See the [FSA fund guidance](https://www.fsa.go.jp/ordinary/fund/index.html) and [registration/notification guidance](https://www.fsa.go.jp/common/shinsei/fund.html).

Holding other people's balances, transferring funds or providing stored value can raise Payment Services Act and deposit-taking issues; a software ledger called an agent wallet supplies no authorization. Use appropriately authorized providers for the actual service and review the funds flow rather than the label. See the [Payment Services Act](https://laws.e-gov.go.jp/law/421AC0000000059).

For online consumer sales, the real seller/service provider must make applicable disclosures and order-confirmation information under the Act on Specified Commercial Transactions. Naming an autonomous DID does not replace the accountable party; see the [Consumer Affairs Agency mail-order guide](https://www.no-trouble.caa.go.jp/what/mailorder/). Review each concrete arrangement under the applicable jurisdiction before launch.
