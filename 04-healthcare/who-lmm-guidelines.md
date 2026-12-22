# WHO Guidance on Large Multi-Modal Models (LMMs) for Health (2025)

Summary of the World Health Organization's guidance on generative AI that accepts and produces more than one type of data (text, images, audio, video).

| | |
|---|---|
| **Title** | Ethics and governance of artificial intelligence for health: Guidance on large multi-modal models |
| **Published** | 25 March 2025 ([first released 18 January 2024](https://www.who.int/news/item/18-01-2024-who-releases-ai-ethics-and-governance-guidance-for-large-multi-modal-models)) |
| **Full document** | [WHO website](https://www.who.int/publications/i/item/9789240084759) |
| **Status** | Guidance, not law. It sets principles and recommendations, **not numeric accuracy or fairness thresholds** |

## Five Uses of LMMs in Health

| Use | Example |
|-----|---------|
| **Diagnosis and clinical care** | Drafting answers to patients' written questions |
| **Patient-centred applications** | Symptom checkers, health chatbots |
| **Clerical and administrative tasks** | Visit notes, EHR summaries |
| **Medical and nursing education** | Simulated patient conversations |
| **Scientific research and drug development** | Literature analysis, trial design |

## Six Ethical Principles

| WHO principle | What it means in practice |
|---------------|---------------------------|
| **1. Protect autonomy** | People stay in control of medical decisions; patients know when AI is used |
| **2. Promote human well-being, human safety and the public interest** | Test for the specific use before deployment, and keep monitoring |
| **3. Ensure transparency, explainability and intelligibility** | Publish what the model is for, how it was trained and where it fails |
| **4. Foster responsibility and accountability** | Name who answers for errors, and give harmed people a way to get redress |
| **5. Ensure inclusiveness and equity** | Check performance across groups, languages and settings |
| **6. Promote AI that is responsive and sustainable** | Update for new evidence; limit energy, carbon and water use |

## What WHO Recommends, by Role

| Role | Recommendations |
|------|-----------------|
| **Developers** | Data protection impact assessments, transparent training data, fair pay for data workers, design for accuracy and predictability, better energy efficiency |
| **Governments** | Data protection laws, a regulatory agency that assesses and approves health LMMs, independent audits after release, labels on AI-generated content |
| **Deployers** (hospitals, health systems) | Avoid unsuitable settings, communicate known risks, train health workers on LMM use and bias |

**Liability**: WHO asks governments for rules that let people harmed by an LMM get compensation or other redress. Options it discusses include a presumption of causality, strict liability and no-fault compensation funds. It does not rank who is liable.

## Putting It into Practice

> These steps are **this repository's suggestions**, not WHO requirements. Set thresholds with clinicians for your own use case.

| Principle | Suggested check | Tool or guide |
|-----------|-----------------|---------------|
| Autonomy | A clinician approves every clinical action; outputs are labeled as suggestions | [Human-in-the-loop patterns](../05-agentic-safety/human-in-loop-agents.md) |
| Safety | Pre-deployment scan, then local clinical validation | [Giskard](../01-tools/01-giskard/) |
| Transparency | Published model card with limits and subgroup results | [Model cards](../01-tools/03-model-cards/) |
| Accountability | Audit logs and incident reporting | [Audit logging](../05-agentic-safety/audit-logging-agents.md) |
| Equity | Compare results across groups (example below) | [Clinical LLM risks](./clinical-llm-risks.md) |
| Patient chatbots | Escalate emergencies; refuse diagnosis and dosing | [NeMo Guardrails](../01-tools/02-nemo-guardrails/) |

### Example: Compare Performance Across Groups

```python
# Sensitivity of a diagnostic model, by group (made-up numbers)
sensitivity = {
    "Women 18-40": 0.89,
    "Men 18-40": 0.91,
    "Women 65+": 0.87,
    "Low-resource setting": 0.76,
}

MAX_GAP = 0.05  # example value; choose yours with clinicians

best = max(sensitivity.values())
for group, value in sensitivity.items():
    if best - value > MAX_GAP:
        print(f"⚠️ {group}: {value:.0%}, {best - value:.0%} below the best group")
```

## Related Frameworks

| Framework | Overlap |
|-----------|---------|
| [EU AI Act](../06-governance/eu-ai-act-checklist.md) | High-risk rules for medical AI |
| [NIST AI 600-1](../06-governance/nist-ai-600-1-summary.md) | Generative AI risk management |
| [HIPAA](./hipaa-ai-checklist.md) | US patient privacy |
| [Genomics ethics](./genomics-ethics.md) | Genetic AI applications |

---

**Last Updated**: December 2026
