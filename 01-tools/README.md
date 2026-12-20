# AI Safety & Ethics Tools

This folder contains setup guides, configuration templates, and working examples for key AI safety and ethics tools. Examples that call an LLM use **Gemini with a free Gemini API key** by default, so no Google Cloud project is needed. Vertex AI still works as an option.

## Quick Start Guide

```bash
# Install core dependencies
pip install "giskard[scan,google]" nemoguardrails huggingface_hub

# Gemini API key (free): https://aistudio.google.com/apikey
export GEMINI_API_KEY="your-api-key"

# Optional: Vertex AI instead (needs a GCP project with billing)
# gcloud auth application-default login
# export GEMINI_BACKEND="vertexai" GCP_PROJECT_ID="your-project-id" GCP_REGION="global"
```

### What runs with only an API key

| Tool | API key only? | Notes |
|------|---------------|-------|
| Giskard | ✅ Yes | `google/` provider reads `GEMINI_API_KEY`; Vertex AI optional via `GEMINI_BACKEND=vertexai` |
| NeMo Guardrails | ✅ Yes | `engine: google_genai` (needs `langchain-google-genai`); use `google_vertexai` for Vertex AI |
| Model Cards | ✅ No LLM needed | Metadata only |
| Llama Guard | ❌ No Gemini key option | Llama Guard is a Meta model, not Gemini. Run it locally from Hugging Face, or deploy it on a Vertex AI Model Garden endpoint (needs a GCP project) |

## Tool Comparison Matrix

| Tool | Primary Use Case | Best For | Setup Complexity | Healthcare Support |
|------|-----------------|----------|------------------|-------------------|
| **Giskard** | LLM testing & vulnerability scanning | Quick safety audits, RAG evaluation, hallucination detection | ⭐⭐ Low | ✅ Excellent |
| **NeMo Guardrails** | Runtime safety controls | Production guardrails, input/output filtering, topic control | ⭐⭐⭐ Medium | ✅ Strong |
| **Model Cards** (`huggingface_hub`) | Model documentation & transparency | Compliance documentation, model governance | ⭐ Very Low | ✅ Good |
| **Llama Guard** | Content moderation | Toxicity filtering, safety classification | ⭐⭐ Low | ⚠️ Limited |
| **OpenAI Model Spec** | Behavioral guidelines | Defining intended model behavior | ⭐ Low | ⚠️ Limited |
| **Wallarm for LLMs** | Security & defense | Protecting agents from prompt injection/jailbreaks | ⭐⭐ Low | ✅ Good |

## Getting Started Paths

### Path 1: Safety Testing (Beginners)
1. Start with **Giskard** → `01-giskard/README.md`
2. Run the healthcare scan example
3. Review results and interpret safety scores

### Path 2: Production Guardrails (Intermediate)
1. Learn **NeMo Guardrails** basics → `02-nemo-guardrails/README.md`
2. Deploy the healthcare rails example
3. Customize rails for your use case

### Path 3: Compliance & Documentation (All Levels)
1. Use **Model Cards** → `03-model-cards/README.md`
2. Generate model cards for existing models
3. Integrate into CI/CD pipeline

### Path 4: Content Moderation (Intermediate)
1. Deploy **Llama Guard** → `04-llama-guard/README.md`
2. Test with healthcare-specific taxonomy
3. Combine with Giskard for comprehensive testing

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    AI Application Layer                     │
│                  (Your LLM Application)                      │
└────────────────────┬────────────────────────────────────────┘
                     │
        ┌────────────┼────────────┐
        │            │            │
┌───────▼──────┐ ┌──▼─────────┐ ┌▼────────────┐
│  Pre-Deploy  │ │  Runtime   │ │Post-Deploy  │
│   Testing    │ │ Guardrails │ │Monitoring   │
└───────┬──────┘ └──┬─────────┘ └┬────────────┘
        │           │             │
  ┌─────▼─────┐ ┌──▼──────────┐  │
  │ Giskard   │ │NeMo Rails   │  │
  │ Scanning  │ │Input/Output │  │
  └───────────┘ │Filtering    │  │
                └─────────────┘  │
  ┌─────────────────────────────▼┐
  │   Model Cards Documentation   │
  │   (Compliance & Governance)   │
  └───────────────────────────────┘
```

## Tool Deep Dives

### [Giskard](./01-giskard/) - LLM Testing & Vulnerability Scanning
- **What**: Automated testing framework for LLMs and ML models
- **Why**: Detect hallucinations, biases, and safety vulnerabilities before deployment
- **Healthcare Strengths**: Clinical context understanding, HIPAA-aware testing scenarios
- **Gemini Integration**: Giskard v3's `google/` provider (`google-genai` SDK) with a Gemini API key, or Vertex AI

**Working Example**: `01-giskard/healthcare_scan.py` - Complete healthcare LLM safety audit

### [NeMo Guardrails](./02-nemo-guardrails/) - Runtime Safety Controls
- **What**: NVIDIA's framework for controlling LLM behavior with programmable rails
- **Why**: Enforce safety policies, prevent jailbreaks, control output boundaries
- **Healthcare Strengths**: Clinical appropriateness checks, PII prevention, scope limiting
- **Language**: Colang (declarative safety rules)

**Working Example**: `02-nemo-guardrails/healthcare_rails/` - Production-ready clinical guardrails

### [Model Cards](./03-model-cards/) - Model Documentation
- **What**: Structured model documentation, built with the `huggingface_hub` ModelCard API (Google's Model Card Toolkit is archived)
- **Why**: Regulatory compliance, transparency, bias disclosure
- **Healthcare Strengths**: Maps to FDA guidance, supports clinical validation docs

**Working Example**: Linked in README - healthcare model card generation

### [Llama Guard](./04-llama-guard/) - Content Safety Classification
- **What**: Meta's safety classifier for prompt/response filtering
- **Why**: Fast content moderation, multi-category risk detection
- **Healthcare Strengths**: Customizable taxonomy for medical misinformation

**Working Example**: Linked in README - Healthcare taxonomy setup

## Integration Patterns

### Pattern 1: Pre-Deployment Testing Pipeline
```python
# 1. Test with Giskard (v3, async)
from giskard.scan import vulnerability_scan
report = await vulnerability_scan(assistant, description=DESC, languages=["en"])

# 2. Generate Model Card
from huggingface_hub import ModelCard, ModelCardData
card = ModelCard.from_template(
    ModelCardData(license="apache-2.0", tags=["healthcare"]),
    model_id="ClinicalAssist GPT",
    testing_metrics=str(report),  # summarize scan results
)
card.save("MODEL_CARD.md")

# 3. Deploy with Guardrails
# (See 02-nemo-guardrails/healthcare_rails/)
```

### Pattern 2: Runtime Protection Stack
```python
# Input → Llama Guard → NeMo Rails → LLM → NeMo Rails → Output
from nemoguardrails import RailsConfig, LLMRails

rails = LLMRails(RailsConfig.from_path("./healthcare_rails"))
response = rails.generate(user_input)  # Auto-filtered
```

### Pattern 3: Continuous Monitoring
```python
# Re-run the same Giskard scenarios on a schedule and track pass rates over time
suite = report.suite                      # scenarios from an earlier scan
result = await suite.run(target=assistant)
result.to_junit_xml("safety-results.xml")  # feed into your CI/test dashboard
```

## Cloud Cost Considerations

| Tool | Gemini Calls | Est. Cost (per 1000 tests) |
|------|----------------|---------------------------|
| Giskard | ~50-200 LLM calls | $0.10 - $2.00 |
| NeMo Guardrails | +1 call per user interaction | +$0.001 - $0.01 per user |
| Model Cards | 0 (metadata only) | $0.00 |
| Llama Guard | ~1 classifier call | ~$0.05 |

*Rough estimates originally based on Gemini 2.0 Flash pricing (January 2026). The examples now use Gemini 3.8 Flash, so check current [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing) (which has a free tier with rate limits) or [Vertex AI pricing](https://cloud.google.com/vertex-ai/generative-ai/pricing) before budgeting.*

## Next Steps

1. **Explore Tools**: Browse subfolders for detailed setup guides
2. **Run Examples**: Execute working scripts in each tool directory
3. **Check Notebooks**: See `02-examples/` for end-to-end tutorials
4. **Understand Healthcare Context**: Review `04-healthcare/` for clinical AI risks
5. **Learn Governance**: Check `06-governance/` for regulatory requirements

## Additional Resources

- [Giskard Documentation](https://docs.giskard.ai/)
- [NeMo Guardrails Guide](https://docs.nvidia.com/nemo-guardrails/)
- [Model Cards Paper (Mitchell et al.)](https://arxiv.org/abs/1810.03993)
- [Llama Guard Model Card](https://huggingface.co/meta-llama/LlamaGuard-7b)
- [Vertex AI Safety Guidance](https://cloud.google.com/vertex-ai/docs/generative-ai/learn/responsible-ai)

---

**⚠️ Healthcare Note**: All tools in this folder have been configured with healthcare-specific examples. If you're building clinical AI systems, review `04-healthcare/` for HIPAA compliance considerations before deployment.
