# 🏛️ Global Governance & Compliance (2027 Update)

By 2026, AI ethics has transitioned from voluntary principles to enforceable law. **Last checked:** January 1, 2027.

## 🗺️ Map of AI Laws: US and Europe

Follow your region from left to right. White boxes with a solid border are in effect now. Orange boxes have passed but start later. Dashed boxes are not in force. Select a box to open its source or guide.

```mermaid
flowchart LR
    start(["AI laws"])

    start --> us["United States"]
    start --> eur["Europe"]

    us --> fed["Federal"]
    us --> states["States"]
    us --> courts["Court rules"]

    eur --> eu["European Union"]
    eur --> nat["National laws"]
    eur --> treaty["Treaty"]

    fed --> tida["TAKE IT DOWN Act"]
    fed --> eo["Executive orders 14365, 14409"]
    fed --> bills["Bills: KIDS, CHATBOT, FRONTIER"]

    states --> frontier["Most powerful models"]
    states --> health["Health care"]
    states --> chat["Chatbots"]
    states --> work["Hiring and other big decisions"]
    states --> general["Broad rules"]

    frontier --> f1["California SB 53, New York RAISE Act, Illinois SB 315"]
    health --> h1["Therapy: Illinois, Maine, Tennessee"]
    health --> h2["Care and coverage: California, Colorado, Georgia"]
    chat --> c1["California SB 243, Colorado, Connecticut, Washington"]
    chat --> c2["California SB 1119"]
    work --> w1["Illinois HB 3773, Colorado SB 26-189"]
    work --> w2["California SB 947, Connecticut"]
    general --> g1["Texas HB 149, California SB 942"]

    courts --> ct1["Federal, California, New York, Florida"]

    eu --> aia["EU AI Act: bans, GPAI, transparency"]
    eu --> aih["EU AI Act: high-risk rules"]
    eu --> pld["Product Liability Directive"]
    nat --> it["Italy Law 132/2025"]
    nat --> uk["UK Data (Use and Access) Act"]
    treaty --> coe["Council of Europe AI Convention"]

    click tida href "https://www.congress.gov/bill/119th-congress/senate-bill/146"
    click eo href "https://github.com/lynnlangit/learning-ethical-ai/blob/main/06-governance/README.md#us-federal"
    click bills href "https://github.com/lynnlangit/learning-ethical-ai/blob/main/06-governance/README.md#not-yet-law"
    click f1 href "https://github.com/lynnlangit/learning-ethical-ai/blob/main/06-governance/us-state-laws.md"
    click h1 href "https://github.com/lynnlangit/learning-ethical-ai/blob/main/06-governance/us-state-laws.md"
    click h2 href "https://github.com/lynnlangit/learning-ethical-ai/blob/main/06-governance/us-state-laws.md"
    click c1 href "https://github.com/lynnlangit/learning-ethical-ai/blob/main/06-governance/us-state-laws.md"
    click c2 href "https://github.com/lynnlangit/learning-ethical-ai/blob/main/06-governance/us-state-laws.md"
    click w1 href "https://github.com/lynnlangit/learning-ethical-ai/blob/main/06-governance/us-state-laws.md"
    click w2 href "https://github.com/lynnlangit/learning-ethical-ai/blob/main/06-governance/us-state-laws.md"
    click g1 href "https://github.com/lynnlangit/learning-ethical-ai/blob/main/06-governance/us-state-laws.md"
    click ct1 href "https://github.com/lynnlangit/learning-ethical-ai/blob/main/06-governance/us-court-ai-justice.md"
    click aia href "https://github.com/lynnlangit/learning-ethical-ai/blob/main/06-governance/eu-ai-act-checklist.md"
    click aih href "https://github.com/lynnlangit/learning-ethical-ai/blob/main/06-governance/eu-ai-act-checklist.md"
    click pld href "https://eur-lex.europa.eu/eli/dir/2024/2853/oj/eng"
    click it href "https://www.normattiva.it/eli/id/2025/09/25/25G00143/CONSOLIDATED/20260924"
    click uk href "https://www.legislation.gov.uk/ukpga/2025/18/section/80"
    click coe href "https://www.coe.int/en/web/conventions/full-list?module=signatures-by-treaty&treatynum=225"

    classDef region fill:#1B2A41,stroke:#1B2A41,color:#ffffff
    classDef group fill:#E6ECF4,stroke:#2F6FC0,color:#1B2A41
    classDef live fill:#ffffff,stroke:#1B2A41,stroke-width:2px,color:#1B2A41
    classDef soon fill:#FDF1E7,stroke:#E8833A,stroke-width:3px,color:#1B2A41
    classDef pending fill:#ffffff,stroke:#6B7280,stroke-dasharray:5 4,color:#1B2A41
    class start,us,eur region
    class fed,states,courts,eu,nat,treaty,frontier,health,chat,work,general group
    class tida,eo,f1,h1,h2,c1,w1,g1,ct1,aia,pld,it,uk live
    class c2,w2,aih soon
    class bills,coe pending
```

## 🇺🇸 United States

### US Federal

There is no broad federal AI law. [No act of Congress generally overrides state AI laws](https://www.recordinglaw.com/us-laws/ai-laws/state-ai-law-preemption/) (tracker updated December 2026).

| Law or order | Date | What it does |
|--------------|------|--------------|
| [TAKE IT DOWN Act](https://www.congress.gov/bill/119th-congress/senate-bill/146) (Public Law 119-12) | Signed May 19, 2025; platform rules [enforced since May 19, 2026](https://www.ftc.gov/news-events/news/press-releases/2026/05/ftc-begins-enforcing-take-it-down-act) | Bans posting intimate images without consent, including AI-made ones. Platforms must remove them within 48 hours of a valid request. |
| [Executive Order 14365](https://www.federalregister.gov/documents/2025/12/16/2025-23092/ensuring-a-national-policy-framework-for-artificial-intelligence) | Dec 11, 2025 | Tells agencies to challenge state AI laws. It does not cancel any state law by itself. |
| [Executive Order 14409](https://www.govinfo.gov/content/pkg/FR-2026-06-05/pdf/2026-11415.pdf) | June 2, 2026 | Strengthens federal cyber defense and sets up voluntary early government access to the most powerful models. |

### US States and Courts

| Topic | Guide |
|-------|-------|
| State laws: powerful models, health care, chatbots, hiring | [us-state-laws.md](us-state-laws.md) |
| Court rules: federal, CA, NY, FL | [us-court-ai-justice.md](us-court-ai-justice.md) |

## 🇪🇺 Europe

| Law | Applies from | What it does |
|-----|--------------|--------------|
| [EU AI Act](eu-ai-act-checklist.md) | In phases, Feb 2025 to Aug 2028 | Sets rules by risk level. Details below. |
| [EU Product Liability Directive](https://eur-lex.europa.eu/eli/dir/2024/2853/oj/eng) (2024/2853) | [Products placed on the market from Dec 9, 2026](https://single-market-economy.ec.europa.eu/single-market/goods/free-movement-sectors/liability-defective-products_en) | Counts software, including AI systems, as a product, so makers can be liable for harm from defects. Each country must pass its own version, and [many are late](https://www.insurancebusinessmag.com/uk/news/legal-insights/eu-product-liability-overhaul-goes-live-with-most-member-states-yet-to-transpose-it-600952.aspx). |
| [Italy Law 132/2025](https://www.normattiva.it/eli/id/2025/09/25/25G00143/CONSOLIDATED/20260924) (in Italian) | Oct 10, 2025 | Adds national rules to the EU AI Act. In health care, AI [supports clinicians and does not replace their judgment](https://eurohealthobservatory.who.int/monitors/health-systems-monitor/updates/hspm/italy-2023/italy-introduces-new-law-to-regulate-ai-in-healthcare). |
| [UK Data (Use and Access) Act 2025, section 80](https://www.legislation.gov.uk/ukpga/2025/18/section/80) | Feb 5, 2026 | Allows more fully automated decisions, but people must be told, can contest them and can ask for a human. Health data has tighter limits. The UK has no general AI law. |

## Not Yet Law

None of these is in force. The three bills had not become law as of January 1, 2027. The Senate [finished its work for 2026 in December](https://rollcall.com/2026/12/20/senate-closes-books-on-2026-defense-authorization-left-on-cutting-room-floor), and any bill that isn't law when this Congress ends on January 3, 2027 must be introduced again.

| Proposal | Status | What it would do |
|----------|--------|------------------|
| [KIDS Act](https://www.congress.gov/bill/119th-congress/house-bill/7757) (H.R. 7757) | Passed the House in June 2026; not voted on by the Senate | Online safety rules for minors, including AI chatbot disclosures |
| [CHATBOT Act](https://www.congress.gov/bill/119th-congress/senate-bill/4407) (S. 4407) | Sent to the full Senate Dec 3, 2026; not voted on | Parental controls and [consent for teen chatbot accounts](https://www.ecomm-alliance.org/blog/two-chatbot-bills-head-to-the-senate-floor/) |
| [FRONTIER Act](https://www.congress.gov/bill/119th-congress/house-bill/9925) (H.R. 9925) | Introduced July 23, 2026; stayed in House committees | Would [limit new state rules](https://www.recordinglaw.com/us-laws/ai-laws/state-ai-law-preemption/) for developers of the most powerful models |
| [Council of Europe AI Convention](https://www.coe.int/en/web/conventions/full-list?module=signatures-by-treaty&treatynum=225) | Not in force: 3 of the 5 ratifications it needs (EU, Bosnia and Herzegovina, Albania) as of Dec 24, 2026 | First binding international treaty on AI and human rights |

## EU AI Act (Phased Through August 2028)

The definitive global benchmark for risk-based AI regulation. It categorizes systems into Unacceptable, High, Limited, and Minimal risk.

> **2026 update**: The Digital Omnibus on AI ([Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj)) postponed high-risk obligations to **2 Dec 2027** (Annex III, stand-alone) and **2 Aug 2028** (Annex I, product-embedded). Prohibitions have applied since 2 Feb 2025, GPAI obligations since 2 Aug 2025, and transparency rules since 2 Aug 2026. See the [checklist](eu-ai-act-checklist.md) for the full timeline.

- **Official**: [EU AI Act Compliance Tracker](https://artificialintelligenceact.eu/)
- **Implementation Guide**: [eu-ai-act-checklist.md](eu-ai-act-checklist.md)
- **Actionable for Devs**: Check the [GPAI Code of Practice](https://artificialintelligenceact.eu/high-level-summary/)

## NIST AI 600-1: Generative AI Profile (July 2024)

A specialized extension of the NIST Risk Management Framework (RMF). It covers 12 risks, including "Confabulation" (Hallucination) and "CBRN" information access.

- **Official**: [NIST AI RMF Resource Center](https://www.nist.gov/itl/ai-risk-management-framework)
- **Summary**: [nist-ai-600-1-summary.md](nist-ai-600-1-summary.md)

## 🔐 Who Gets the Strongest Security AI?

Some cybersecurity models can find software flaws for defenders or attackers, so their makers limit access. [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) (Google, Dec 2026) is open only to vetted partners, such as critical infrastructure operators and allied governments.

| Question | The trade-off |
|----------|---------------|
| **Safety** | Limits may slow attackers, but are [unlikely to stop them](https://labs.cloudsecurityalliance.org/research/csa-research-note-gated-cyber-models-titanium-concentration/) |
| **Fairness** | Regional hospitals and small software teams may be left without access |
| **Accountability** | Most performance claims come from the vendors and haven't been independently checked |

**Ask your security vendor:** which restricted models do you use, and how will you share what they find about our systems?

## Risk Assessment

Use the [risk-tiering-template.md](risk-tiering-template.md) to classify your own system.
