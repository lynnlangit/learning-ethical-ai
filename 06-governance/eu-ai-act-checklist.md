# EU AI Act Compliance Checklist (2026)

Practical checklist for healthcare AI systems under the European Union's AI Act.

## Overview

**Status**: Entered into force 1 August 2024. Phased application through 2 August 2028, as amended by the Digital Omnibus on AI ([Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj))
**Scope**: AI systems placed on EU market or affecting EU persons

## 📅 Key Dates

| Date | What applies |
|------|--------------|
| 1 Aug 2024 | AI Act ([Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)) enters into force |
| 2 Feb 2025 | Prohibited AI practices (Article 5) and AI literacy obligations apply |
| 2 Aug 2025 | General Purpose AI (GPAI) model obligations apply; national authorities and penalty rules in place |
| 2 Aug 2026 | Most remaining rules apply, incl. Article 50 transparency; enforcement starts for GPAI, prohibitions, transparency, AI literacy |
| 2 Dec 2026 | New prohibitions on AI-generated non-consensual intimate imagery and CSAM; end of grace period for Article 50(2) content marking for systems already on the market before 2 Aug 2026 |
| 2 Aug 2027 | GPAI models placed on the market before 2 Aug 2025 must comply |
| **2 Dec 2027** | **High-risk rules apply to stand-alone (Annex III) systems** (was 2 Aug 2026) |
| **2 Aug 2028** | **High-risk rules apply to AI embedded in regulated products (Annex I, e.g. medical devices under MDR/IVDR)** (was 2 Aug 2027) |

Source: [European Commission AI Act Service Desk timeline](https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act)

## 🆕 2026 Changes: Digital Omnibus on AI

The Digital Omnibus on AI, [Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj), was adopted on 8 July 2026, published in the Official Journal on 24 July 2026, and entered into force on 27 July 2026. Key changes for this checklist:

- **High-risk deadlines postponed**: Annex III (stand-alone) systems move to 2 December 2027; Annex I (product-embedded) systems move to 2 August 2028 (Recital 40).
- **Two new prohibitions** added to Article 5(1), applying from 2 December 2026: (ba) AI that generates non-consensual intimate or sexually explicit imagery of identifiable people, and (bb) AI that generates child sexual abuse material.
- **Transparency grace period**: Article 50 duties still apply from 2 August 2026, but providers whose generative systems were already on the market get until 2 December 2026 to meet the content-marking requirement in Article 50(2).

> **Healthcare note**: Most diagnostic and imaging AI is a medical device (or a safety component of one), so it is high-risk through **Annex I** (MDR/IVDR) and the new date is **2 August 2028**. Use cases listed directly in **Annex III**, such as emergency triage and access to essential public services, follow the **2 December 2027** date. GPAI, prohibitions and transparency dates are unchanged by the high-risk postponement.

## AI Risk Classification

### High-Risk AI Systems (Healthcare: Annex I via MDR/IVDR, or Annex III)

**Your AI is HIGH-RISK if it**:
- ✅ Used for diagnosis, treatment decisions, or triage
- ✅ Determines access to healthcare services
- ✅ Prioritizes patients for treatment
- ✅ Interprets medical imaging for diagnostic purposes

**Required Actions for High-Risk Systems**:

#### 1. Risk Management System
- [ ] Documented risk assessment (technical & clinical risks)
- [ ] Risk mitigation measures implemented
- [ ] Post-market monitoring plan
- [ ] Incident reporting process

#### 2. Data Governance
- [ ] Training data representative of target population
- [ ] Bias testing across demographics
- [ ] Data quality assurance process
- [ ] Documentation of data provenance

#### 3. Technical Documentation
- [ ] Detailed system description
- [ ] Model Card (see `../01-tools/03-model-cards/`)
- [ ] Training methodology documented
- [ ] Performance metrics (overall + subgroups)

#### 4. Record-Keeping
- [ ] Automatic logging of AI decisions (keep logs [at least 6 months](https://artificialintelligenceact.eu/article/19/); other laws may require longer)
- [ ] Audit trail of training data versions
- [ ] Model version control
- [ ] Update history documented

#### 5. Transparency
- [ ] Users informed AI is being used
- [ ] Capabilities and limitations explained
- [ ] Human oversight mechanisms visible
- [ ] Instructions for use provided

#### 6. Human Oversight
- [ ] Human-in-the-loop for critical decisions
- [ ] Override capability for human operators
- [ ] Stop button / emergency shutdown
- [ ] Ongoing human monitoring

#### 7. Accuracy, Robustness, Cybersecurity
- [ ] Minimum accuracy thresholds defined and met
- [ ] Tested against adversarial attacks
- [ ] Cybersecurity measures (encryption, access control)
- [ ] Resilience to errors and anomalies

#### 8. Conformity Assessment
- [ ] Correct assessment route identified ([Article 43](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-43)):
  - **Annex III, points 2-8** (e.g. emergency triage): internal control, no notified body
  - **Annex III, point 1** (biometrics): internal control only if harmonised standards or common specifications are fully applied; otherwise a notified body
  - **Annex I products** (e.g. medical devices): the route set by that product's own law (MDR/IVDR), which may require a notified body
- [ ] Assessment completed
- [ ] CE marking obtained
- [ ] EU Declaration of Conformity signed
- [ ] Registered in EU AI database

#### 9. General Purpose AI (GPAI) Models (Aug 2025)
**If you provide a GPAI model (e.g., LLM base model):**
- [ ] Maintain technical documentation.
- [ ] Comply with EU Copyright Law.
- [ ] Publish a detailed summary of training content.
- [ ] **Systemic Risk?** (High compute): Conduct adversarial testing and report incidents.

**Source**: [EU AI Act Obligations](https://artificialintelligenceact.eu/)

## Prohibited AI Practices (Article 5)

Applies since **2 February 2025** (the last two items since **2 December 2026**).

**DO NOT** deploy AI that:
- ❌ Manipulates behavior causing psychological/physical harm
- ❌ Exploits vulnerable groups (children, disabled)
- ❌ Social scoring that leads to unjustified or unrelated detrimental treatment, by public or private actors
- ❌ Infers emotions at work or in education (except for medical or safety reasons)
- ❌ Real-time biometric identification in public spaces (with exceptions)
- ❌ Generates non-consensual intimate or sexually explicit imagery of identifiable people (Art. 5(1)(ba), from 2 Dec 2026)
- ❌ Generates child sexual abuse material (Art. 5(1)(bb), from 2 Dec 2026)

## Limited-Risk AI (Transparency Only)

**Your AI is LIMITED-RISK if it**:
- Chatbots / AI assistants (general health info)
- Content generation (health education materials)
- Emotion recognition where it is allowed (also check the high-risk list in Annex III)

**Required Actions**:
- [ ] Disclose to users they're interacting with AI
- [ ] Make disclosure clear and intelligible

## Minimal-Risk AI (No Requirements)

- Spam filters
- Inventory management
- AI-enabled search (non-diagnostic)

## Penalties

| Violation | Fine (Up To) |
|-----------|--------------|
| Prohibited AI practices | €35M or 7% global annual turnover |
| Non-compliance (high-risk) | €15M or 3% global annual turnover |
| Incorrect information to authorities | €7.5M or 1% global annual turnover |

## Quick Start: Minimum Viable Compliance

*Deadline: 2 Dec 2027 (Annex III) or 2 Aug 2028 (Annex I medical devices).*

**For Healthcare High-Risk AI**:
1. Conduct risk assessment
2. Test for bias across demographics
3. Create Model Card (see `../01-tools/03-model-cards/`)
4. Implement human oversight (see `../05-agentic-safety/human-in-loop-agents.md`)
5. Enable audit logging (see `../05-agentic-safety/audit-logging-agents.md`)
6. Plan the conformity assessment (see section 8 for whether a notified body is needed)

## Resources
- [EU AI Act Full Text (EUR-Lex)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)
- [Digital Omnibus on AI, Regulation (EU) 2026/1744 (EUR-Lex)](https://eur-lex.europa.eu/eli/reg/2026/1744/oj)
- [AI Act Service Desk timeline](https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act)
- [EU AI Act Explorer](https://artificialintelligenceact.eu/)
- [WHO LMM Guidelines](../04-healthcare/who-lmm-guidelines.md) - Aligned with EU AI Act
- [Model Cards guide](../01-tools/03-model-cards/) - Required documentation
