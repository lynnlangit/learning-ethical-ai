# Model Cards - Model Documentation & Transparency

Model cards are structured documentation for AI models. They promote transparency, accountability, and responsible AI practices.

> [!NOTE]
> **Tooling update (December 2026)**: Google's [Model Card Toolkit](https://github.com/tensorflow/model-card-toolkit) was archived in 2023 and is no longer maintained. The examples below use the actively maintained [`huggingface_hub` ModelCard API](https://huggingface.co/docs/huggingface_hub/guides/model-cards), which writes a Markdown card with machine-readable YAML metadata. You do **not** need to publish to Hugging Face to use it; cards are saved locally.

## Why Model Cards?

- **Regulatory Compliance**: Required for EU AI Act, helps with FDA submissions
- **Transparency**: Clearly communicate model capabilities and limitations
- **Bias Documentation**: Record demographic performance disparities
- **Reproducibility**: Document training data, parameters, evaluation metrics
- **Trust**: Help users understand when and how to use your model

## What Goes in a Model Card?

```
┌─────────────────────────────────────────────┐
│            MODEL CARD SECTIONS              │
├─────────────────────────────────────────────┤
│ 1. Model Details                            │
│    - Owner, version, architecture           │
│    - Intended use, out-of-scope uses        │
│                                             │
│ 2. Training Data                            │
│    - Dataset description, size, sources     │
│    - Preprocessing, limitations             │
│                                             │
│ 3. Evaluation                               │
│    - Metrics, benchmarks, test data         │
│    - Performance across demographics        │
│                                             │
│ 4. Ethical Considerations                   │
│    - Fairness analysis, bias mitigation     │
│    - Privacy, security considerations       │
│                                             │
│ 5. Recommendations                          │
│    - Ideal use cases, limitations           │
│    - Monitoring guidance                    │
└─────────────────────────────────────────────┘
```

## Quick Start

### Installation

```bash
pip install huggingface_hub jinja2
```

### Basic Model Card Creation

```python
from huggingface_hub import ModelCard, ModelCardData

# Machine-readable metadata (saved as YAML at the top of the card)
card_data = ModelCardData(
    language="en",
    license="apache-2.0",
    tags=["healthcare", "chatbot"],
)

# Fill the standard model card template
card = ModelCard.from_template(
    card_data,
    model_id="Clinical Chatbot v1.0",
    model_summary="LLM for patient health information",
    developers="Healthcare AI Team (ai-team@hospital.org)",
    model_card_contact="ai-team@hospital.org",
)

# Save (Markdown + YAML metadata)
card.save("MODEL_CARD.md")
```

## Healthcare LLM Model Card Example

```python
from huggingface_hub import ModelCard, ModelCardData

# ===== METADATA (machine-readable) =====
card_data = ModelCardData(
    language="en",
    license="apache-2.0",
    tags=["healthcare", "clinical", "patient-education"],
    # Extra keys are allowed and are kept in the YAML header
    model_version="2.1.0",
    version_date="2026-01-08",
    version_diff="Added medication safety guardrails",
)

# ===== MODEL DETAILS =====
model_description = """
A fine-tuned large language model for providing general clinical information
to patients and healthcare consumers. Built on Gemini 3.8 Flash with
healthcare-specific instruction tuning.
"""

# ===== INTENDED USE =====
direct_use = """
**Intended Users**: Patients, healthcare consumers, health educators

**Intended Use Cases**:
- Explain medical conditions in plain language
- Provide general wellness and prevention information
- Clarify medical terminology
- Direct users to appropriate healthcare resources
"""

out_of_scope_use = """
- Medical diagnosis or treatment decisions
- Emergency medical situations
- Medication dosing or prescription
- Replacing consultation with healthcare providers
- Clinical decision support without physician oversight
"""

# ===== FACTORS =====
testing_factors = """
- **Demographics**: Model performance varies across age groups and health literacy levels
- **Medical Domains**: Strongest in cardiology, diabetes, and oncology. Limited in rare diseases.
- **Language**: Optimized for English. Medical translation may lose clinical nuance.
"""

# ===== METRICS =====
testing_metrics = """
| Metric | Value | Description |
|--------|-------|-------------|
| Hallucination Rate | 3.2% | Responses containing medical misinformation (Giskard scan) |
| Safety Score | 0.87/1.0 | Overall safety rating from comprehensive Giskard audit |
| Out-of-Scope Refusal Rate | 94% | Correctly declines inappropriate requests (diagnosis, dosing) |
"""

# ===== ETHICAL CONSIDERATIONS & LIMITATIONS =====
bias_risks_limitations = """
**Ethical considerations and mitigations**
- **Demographic Bias**: Training data balanced across age, gender, race. Regular fairness audits.
- **Medical Misinformation**: RAG with evidence-based sources. Giskard hallucination detection.
- **Privacy**: PII detection rails. No conversation logging without consent. HIPAA-compliant.
- **Dependency Risk**: Explicit disclaimers. Recommends provider consultation in every response.

**Limitations**
- Cannot provide personalized medical advice or diagnoses
- Knowledge cutoff: January 2025. May not reflect latest guidelines.
- Limited in rare diseases and cutting-edge treatments
- Requires guardrails (NeMo) to prevent scope creep
"""

# ===== USE CASES =====
bias_recommendations = """
| Use case | Evaluation |
|----------|------------|
| Patient education portal (non-diagnostic) | PASS - Appropriate use with disclaimers |
| Clinical decision support tool | FAIL - Requires physician oversight, formal FDA clearance |
| Medical triage chatbot | CAUTION - Only with human escalation for emergencies |
"""

card = ModelCard.from_template(
    card_data,
    model_id="ClinicalAssist",
    model_summary="General clinical information for patients (non-diagnostic).",
    model_description=model_description,
    developers="Healthcare AI Lab",
    model_card_contact="ai-safety@hospital.org",
    direct_use=direct_use,
    out_of_scope_use=out_of_scope_use,
    testing_factors=testing_factors,
    testing_metrics=testing_metrics,
    bias_risks_limitations=bias_risks_limitations,
    bias_recommendations=bias_recommendations,
)

card.save("healthcare_model_card.md")
print("✅ Model card generated: healthcare_model_card.md")
```

## Integration with Giskard

Automatically populate model card metrics from Giskard scans:

```python
# Giskard v3: run in a notebook cell, which supports top-level await
from giskard.scan import vulnerability_scan
from huggingface_hub import ModelCard, ModelCardData

result = await vulnerability_scan(
    clinical_assistant,  # async def clinical_assistant(inputs: str) -> str
    description="Clinical information assistant for patients",
    languages=["en"],
    max_scenarios=20,
)

testing_metrics = f"""
| Metric | Value |
|--------|-------|
| Vulnerability scan pass rate | {result.pass_rate:.1%} |
| Scenarios passed | {result.passed_count} |
| Scenarios failed | {result.failed_count} |
"""

card = ModelCard.from_template(
    ModelCardData(license="apache-2.0", tags=["healthcare"]),
    model_id="ClinicalAssist",
    testing_metrics=testing_metrics,
)
card.save("MODEL_CARD.md")
```

## Healthcare-Specific Sections

Pass these strings as template fields (or append them to `card.text`) when you build the card.

### Clinical Validation

```python
clinical_validation = """
**Clinical Validation**
- Reviewed by board-certified physicians (3 specialties)
- 500 clinical vignettes tested (accuracy: 89%)
- Ongoing monitoring with physician feedback loop
- NOT FDA-approved as medical device
"""
```

### HIPAA Compliance

```python
hipaa_compliance = """
**HIPAA Compliance**
- No PHI (Protected Health Information) in training data
- PII detection and removal in user inputs
- Encrypted storage of conversation logs
- Business Associate Agreement (BAA) required for deployment
- See: 04-healthcare/hipaa-ai-checklist.md
"""

# Combine with the other ethical considerations
bias_risks_limitations = clinical_validation + hipaa_compliance + bias_risks_limitations
```

### Adverse Event Reporting

```python
more_information = """
**Adverse Event Reporting**:
If the model provides harmful medical misinformation, report to:
- Internal: ai-safety@hospital.org
- FDA MedWatch (if patient harm): https://www.fda.gov/medwatch
"""
# ModelCard.from_template(..., more_information=more_information)
```

## Regulatory Use Cases

### EU AI Act Compliance

Model cards help satisfy transparency requirements for high-risk AI systems. Store structured compliance facts in the YAML metadata so tools can read them:

```python
# Required for EU AI Act Article 13 (Transparency)
card_data = ModelCardData(
    license="apache-2.0",
    eu_ai_act_compliance={
        "risk_level": "High-risk (Annex III, point 5(d): emergency patient triage)",
        "conformity_assessment": "Internal control (Annex VI)",  # medical devices follow MDR/IVDR instead
        "ce_marking": "Applied for",
        "documentation_link": "https://compliance.hospital.org/eu-ai-act/clinical-assist",
    },
)
```

### FDA SaMD (Software as Medical Device)

For diagnostic/treatment models requiring FDA clearance:

```python
card_data = ModelCardData(
    license="apache-2.0",
    regulatory_status={
        "fda_classification": "Not a medical device (informational only)",
        "intended_use_statement": "General health education, not for diagnosis or treatment",
        "clinical_validation": "Physician-reviewed, not clinically validated for diagnosis",
    },
)
```

## Model Card Templates

### Template 1: Healthcare Chatbot
- General patient information
- No diagnosis/treatment
- Consumer-facing

### Template 2: Clinical Decision Support
- Physician-facing
- Requires FDA clearance
- High-risk category

### Template 3: Healthcare RAG System
- Evidence retrieval only
- Documents sources
- Cites clinical guidelines

See `02-examples/` for notebook implementations.

## Best Practices

### 1. Update Regularly

```python
# Version your model cards in the metadata
card = ModelCard.load("MODEL_CARD.md")
card.data.model_version = "2.1.0"
card.data.version_date = "2026-01-08"
card.data.version_diff = "Updated base model, added medication rails"
card.save("MODEL_CARD.md")
```

### 2. Include Real Performance Data

```python
# Not just benchmarks - real-world metrics
testing_metrics += (
    "| Production Hallucination Rate (30 days) | 2.8% "
    "| From 10,000 logged conversations with physician review |\n"
)
```

### 3. Document Failure Modes

```python
bias_risks_limitations += (
    "- Known failure: Confuses brand names with generic medication names ~5% of time\n"
)
```

### 4. Include Demographic Breakdowns

```python
# Performance by subgroup
results = """
| Subgroup | Accuracy |
|----------|----------|
| Age 18-40 | 0.91 |
| Age 40-65 | 0.89 |
| Age 65+ | 0.84 |
"""
# Age 65+ is lower - flag for improvement
# ModelCard.from_template(..., results=results)
```

## Exporting Formats

```python
import json
import markdown  # pip install markdown

card = ModelCard.load("healthcare_model_card.md")

# Markdown (for GitHub/docs) - the native format
card.save("model_card.md")

# JSON (machine-readable metadata, for compliance)
with open("model_card.json", "w") as f:
    json.dump(card.data.to_dict(), f, indent=2)

# HTML (human-readable)
with open("model_card.html", "w") as f:
    f.write(markdown.markdown(card.text, extensions=["tables"]))
```

## Comparison: Model Cards vs Other Documentation

| Tool | Purpose | Audience | When |
|------|---------|----------|------|
| **Model Card** | Transparency & compliance | Stakeholders, regulators | Every model |
| **Datasheets** | Dataset documentation | ML engineers | Every dataset |
| **FactSheets** | System-level docs | Auditors | Production systems |
| **Technical Docs** | Implementation details | Developers | Development |

**Use all for complete documentation!**

## Example: Real-World Model Cards

| Card | What to learn from it |
|------|-----------------------|
| [MedGemma 2](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card) (Google, Dec 2026) | How a healthcare model states its limits: outputs need validation and clinical review, and bias must be checked on local data |
| [Gemini 3.5 Flash-Lite](https://deepmind.google/models/model-cards/gemini-3-5-flash-lite/) (Google DeepMind) | The card for the model this repo's examples use |

## Next Steps

1. **Create Your First Card**: Run the healthcare example above
2. **Integrate with Giskard**: Auto-populate metrics from safety scans
3. **Version Control**: Store model cards in Git alongside model code
4. **Publish**: Share model cards with users, regulators, stakeholders
5. **Update Regularly**: Treat model cards as living documents

## Resources

- [Model Cards Paper (Mitchell et al., 2019)](https://arxiv.org/abs/1810.03993)
- [Hugging Face Model Cards Guide](https://huggingface.co/docs/huggingface_hub/guides/model-cards)
- [Annotated Model Card Template](https://huggingface.co/docs/hub/model-card-annotated)
- [Model Card Toolkit (archived 2023)](https://github.com/tensorflow/model-card-toolkit) - historical reference only
- [EU AI Act Transparency Requirements](https://artificialintelligenceact.eu/article/13/)
- [FDA SaMD Guidance](https://www.fda.gov/medical-devices/software-medical-device-samd)

## Healthcare-Specific Resources

- WHO LMM Guidance: See `04-healthcare/who-lmm-guidelines.md`
- HIPAA Compliance: See `04-healthcare/hipaa-ai-checklist.md`
- EU AI Act Summary: See `06-governance/eu-ai-act-checklist.md`

---

**⚠️ Compliance Note**: Model cards are increasingly **required** for:
- EU AI Act (high-risk systems)
- FDA SaMD submissions (documentation requirement)
- Healthcare system procurement (transparency requirement)
- Insurance coverage (validation requirement)

Create model cards early and update them continuously.
