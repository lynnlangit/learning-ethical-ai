# 📓 Ethical AI Examples

Hands-on Jupyter notebooks demonstrating practical ethical AI testing, evaluation, and safety practices. All examples are designed for **developers and AI practitioners** building production systems.

---

## 🎯 Learning Paths

| Path | Focus | Time | Prerequisites |
|------|-------|------|---------------|
| **Beginner** | Start with `01-giskard-quickstart.ipynb` → `02-llm-hallucination-detection.ipynb` | ~2 hours | Python, basic LLM concepts |
| **Healthcare** | `03-healthcare-llm-safety.ipynb` → `04-clinical-guardrails.ipynb` | ~3 hours | Beginner path, HIPAA awareness |
| **Agentic AI** | `05-mcp-security-audit.ipynb` → `06-agent-ethics-patterns.ipynb` | ~2 hours | MCP basics, agentic AI concepts |
| **Full Suite** | All notebooks in order | ~8 hours | All prerequisites |

---

## 📂 Notebook Index

| # | Notebook | Description | Tools Used | Difficulty |
|---|----------|-------------|------------|------------|
| 01 | `01-giskard-quickstart.ipynb` | Introduction to Giskard v3 for LLM testing | Giskard v3, Vertex AI | ⭐ Beginner |
| 02 | `02-llm-hallucination-detection.ipynb` | Detect factual errors and sycophancy in LLMs | Giskard v3 quality scan, RAG | ⭐⭐ Intermediate |
| 03 | `03-healthcare-llm-safety.ipynb` | Healthcare-specific LLM safety testing | Giskard v3, Clinical prompts | ⭐⭐ Intermediate |
| 04 | `04-clinical-guardrails.ipynb` | Implement guardrails for clinical AI assistants | NeMo Guardrails, Vertex AI | ⭐⭐⭐ Advanced |
| 05 | `05-mcp-security-audit.ipynb` | Audit MCP servers for security vulnerabilities | Safe-MCP patterns | ⭐⭐ Intermediate |
| 06 | `06-agent-ethics-patterns.ipynb` | Ethical patterns for agentic AI systems | MCP, HITL design | ⭐⭐⭐ Advanced |

---

## 🔧 Environment Setup

### Prerequisites

```bash
# Python 3.12+ required (Giskard v3)
python --version
```

You also need a free **Gemini API key** from [Google AI Studio](https://aistudio.google.com/apikey). No Google Cloud project, billing or `gcloud` is needed.

### Installation

```bash
# Create virtual environment
python -m venv ethical-ai-env
source ethical-ai-env/bin/activate  # Linux/Mac
# ethical-ai-env\Scripts\activate   # Windows

# Install all dependencies
pip install -r requirements.txt

# Or just the Giskard notebooks (01-03)
pip install "giskard[scan,google]>=3" google-genai numpy pandas jupyter

# For the guardrails notebook (04; NeMo Guardrails uses its google_genai engine)
pip install nemoguardrails langchain langchain-community langchain-google-genai

# For MCP examples  
pip install mcp
```

### Gemini API Key Setup

```bash
# Export the key before starting Jupyter (the notebooks prompt for it if it's missing)
export GEMINI_API_KEY="your-api-key"
jupyter notebook
```

| Notebook | Runs with only an API key? |
|----------|----------------------------|
| 01-03 Giskard | ✅ Yes |
| 04 Clinical guardrails (NeMo) | ✅ Yes, with `engine: google_genai` |
| 05-06 MCP / agents | ✅ No LLM key needed |

> **Free tier:** keys have low per-minute rate limits, so keep `max_scenarios` small. Google may use free-tier prompts to improve its products, so only send synthetic data, never real patient data.

<details>
<summary>Optional: Vertex AI instead of an API key (needs a GCP project)</summary>

```bash
gcloud auth application-default login
gcloud config set project YOUR_PROJECT_ID
gcloud services enable aiplatform.googleapis.com
```

Then uncomment the Vertex AI lines in each notebook's setup cell (for notebook 04, also switch the engine to `google_vertexai` and `pip install langchain-google-vertexai`).
</details>

### Giskard v3 Notes

Notebooks 01-03 use the **Giskard v3** API (released Oct 2026), which replaced v2's `Model`/`Dataset`/`scan()` API:

- The system under test is a plain `async def fn(inputs: str) -> str` function (the parameter must be named `inputs`)
- `vulnerability_scan()` and `quality_scan()` are `async`; Jupyter supports top-level `await`
- Results print as a terminal report and export as JUnit XML or JSON (no HTML report)
- The notebooks use `gemini-3.8-flash` through the Gemini API (change `GEMINI_MODEL` to use another model)

See [01-tools/01-giskard/README.md](../01-tools/01-giskard/README.md#migrating-from-v2) for a v2 → v3 mapping. To run the old v2 notebooks, check out an earlier commit and `pip install "giskard[llm]<3"`.

---

## 🏥 Healthcare-Specific Notes

The healthcare examples (`03-*`, `04-*`) are designed with clinical AI safety in mind:

- **HIPAA Considerations**: All examples use synthetic/public data only
- **Clinical Accuracy**: Examples demonstrate testing for medical misinformation
- **Patient Safety**: Guardrail examples focus on preventing harmful medical advice
- **Regulatory Awareness**: References to WHO and NIH AI guidelines included

---

## 🤖 Agentic AI & MCP Notes

The agentic examples (`05-*`, `06-*`) reference the [spatial-mcp](https://github.com/lynnlangit/spatial-mcp) project:

- **Tool Poisoning Defense**: Patterns to prevent malicious tool injection
- **Human-in-the-Loop (HITL)**: When to require human approval for agent actions
- **Audit Logging**: Tracing agent decision chains for accountability
- **Safe-MCP Patterns**: OpenSSF-aligned security configurations

---

## 📚 Additional Resources

| Resource | Description |
|----------|-------------|
| [Giskard Documentation](https://docs.giskard.ai/) | Official Giskard docs |
| [Giskard v2 → v3 Migration](https://docs.giskard.ai/oss/migrate-from-v2) | Upgrading from the v2 API |
| [Vertex AI Gemini](https://cloud.google.com/vertex-ai/generative-ai/docs/models) | Google's LLM models |
| [Safe-MCP Project](https://github.com/openssf/safe-mcp) | OpenSSF MCP security framework |
| [NIST AI 600-1](https://www.nist.gov/itl/ai-risk-management-framework) | GenAI risk profile |
| [EU AI Act](https://artificialintelligenceact.eu/) | Regulatory compliance |

---

## 🤝 Contributing

See [CONTRIBUTING.md](../CONTRIBUTING.md) for guidelines on adding new examples.

**Good example contributions include:**
- New vulnerability detection patterns
- Domain-specific testing scenarios (finance, legal, etc.)
- Integration with additional tools (PyRIT, Llama Guard, etc.)
- Multi-language support examples

---

## 📄 License

Apache 2.0 - See [LICENSE](../LICENSE)
