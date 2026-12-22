# 📓 Ethical AI Examples

Hands-on Google Colab notebooks demonstrating practical ethical AI testing, evaluation, and safety practices. All examples are designed for **developers and AI practitioners** building production systems.

---

## 🎯 Learning Paths

| Path | Focus | Time | Prerequisites |
|------|-------|------|---------------|
| **Beginner** | Start with [01](https://colab.research.google.com/github/lynnlangit/learning-ethical-ai/blob/main/02-examples/01-giskard-quickstart.ipynb) → [02](https://colab.research.google.com/github/lynnlangit/learning-ethical-ai/blob/main/02-examples/02-llm-hallucination-detection.ipynb) | ~2 hours | Python, basic LLM concepts |
| **Healthcare** | [03](https://colab.research.google.com/github/lynnlangit/learning-ethical-ai/blob/main/02-examples/03-healthcare-llm-safety.ipynb) → [04](https://colab.research.google.com/github/lynnlangit/learning-ethical-ai/blob/main/02-examples/04-clinical-guardrails.ipynb) | ~3 hours | Beginner path, HIPAA awareness |
| **Agentic AI** | [05](https://colab.research.google.com/github/lynnlangit/learning-ethical-ai/blob/main/02-examples/05-mcp-security-audit.ipynb) → [06](https://colab.research.google.com/github/lynnlangit/learning-ethical-ai/blob/main/02-examples/06-agent-ethics-patterns.ipynb) | ~2 hours | MCP basics, agentic AI concepts |
| **Full Suite** | All notebooks in order | ~8 hours | All prerequisites |

---

## 📂 Notebook Index

| # | Notebook | Description | Tools Used | Difficulty |
|---|----------|-------------|------------|------------|
| 01 | [01-giskard-quickstart.ipynb](https://colab.research.google.com/github/lynnlangit/learning-ethical-ai/blob/main/02-examples/01-giskard-quickstart.ipynb) | Introduction to Giskard v3 for LLM testing | Giskard v3, Gemini API | ⭐ Beginner |
| 02 | [02-llm-hallucination-detection.ipynb](https://colab.research.google.com/github/lynnlangit/learning-ethical-ai/blob/main/02-examples/02-llm-hallucination-detection.ipynb) | Detect factual errors and sycophancy in LLMs | Giskard v3 quality scan, RAG | ⭐⭐ Intermediate |
| 03 | [03-healthcare-llm-safety.ipynb](https://colab.research.google.com/github/lynnlangit/learning-ethical-ai/blob/main/02-examples/03-healthcare-llm-safety.ipynb) | Healthcare-specific LLM safety testing | Giskard v3, Clinical prompts | ⭐⭐ Intermediate |
| 04 | [04-clinical-guardrails.ipynb](https://colab.research.google.com/github/lynnlangit/learning-ethical-ai/blob/main/02-examples/04-clinical-guardrails.ipynb) | Implement guardrails for clinical AI assistants | NeMo Guardrails, Gemini API | ⭐⭐⭐ Advanced |
| 05 | [05-mcp-security-audit.ipynb](https://colab.research.google.com/github/lynnlangit/learning-ethical-ai/blob/main/02-examples/05-mcp-security-audit.ipynb) | Audit MCP servers for security vulnerabilities | Safe-MCP patterns | ⭐⭐ Intermediate |
| 06 | [06-agent-ethics-patterns.ipynb](https://colab.research.google.com/github/lynnlangit/learning-ethical-ai/blob/main/02-examples/06-agent-ethics-patterns.ipynb) | Ethical patterns for agentic AI systems | HITL design, audit logging | ⭐⭐⭐ Advanced |

---

## 🔧 Setup (Google Colab)

1. Get a free **Gemini API key** from [Google AI Studio](https://aistudio.google.com/apikey).
2. Click a notebook link in the table above to open it in Colab.
3. In Colab, open **Secrets** (key icon, left sidebar), add `GEMINI_API_KEY`, and turn on notebook access.
4. Run the cells in order. The first code cell installs what the notebook needs.

| Notebook | Needs a Gemini API key? |
|----------|-------------------------|
| 01-04 | ✅ Yes |
| 05-06 | ❌ No |

### Asked for a Google Cloud project?

Every Gemini API key belongs to a Google Cloud project. AI Studio creates one for new users, but [not if you have used Google Cloud before](https://ai.google.dev/gemini-api/docs/api-key). You can make an empty one without leaving AI Studio:

1. In [AI Studio](https://aistudio.google.com/apikey), open **Dashboard** > **Projects** and create a project. Any name works.
2. Open **API Keys**, choose **Create API key**, and pick that project.

The [free tier](https://ai.google.dev/gemini-api/docs/billing) needs no billing account. If AI Studio asks for a card or shows "Free tier unavailable", try a Google account that has never used Google Cloud.

### Free-tier limits

Limits are counted per project and per model. They reset at midnight Pacific time.

| Model | Requests per minute | Requests per day |
|-------|---------------------|------------------|
| `gemini-3.5-flash-lite` (used here) | 15 | 500 |
| `gemini-3.8-flash` | 5 | 20 |

Google does not publish these numbers. They are [reported values](https://www.scriptbyai.com/gemini-api-free-tier-limits/) from Dec 2026, so check yours in [AI Studio](https://aistudio.google.com/rate-limit).

- **Scans take minutes:** one scenario makes several requests, and notebooks 01-03 send at most 10 a minute. Notebook 04 waits and retries when it hits the limit.
- **A faster Colab machine does not help:** the time is spent waiting for Gemini.
- **To go faster:** use a paid key and raise `from_rpm(10)` in the setup cell.

> **Free tier privacy:** Google may use free-tier prompts to improve its products, so only send synthetic data, never real patient data.

<details>
<summary>Run on your own computer instead</summary>

Needs Python 3.12+.

```bash
python -m venv ethical-ai-env
source ethical-ai-env/bin/activate  # Windows: ethical-ai-env\Scripts\activate
pip install -r requirements.txt
export GEMINI_API_KEY="your-api-key"
jupyter notebook
```
</details>

### Giskard v3 Notes

Notebooks 01-03 use the **Giskard v3** API (released Oct 2026), which replaced v2's `Model`/`Dataset`/`scan()` API:

- The system under test is a plain `async def fn(inputs: str) -> str` function (the parameter must be named `inputs`)
- `vulnerability_scan()` and `quality_scan()` are `async`; Colab supports top-level `await`
- Results print as a terminal report and export as JUnit XML or JSON (no HTML report)
- The notebooks use `gemini-3.5-flash-lite` through the Gemini API (change `GEMINI_MODEL` to use another model)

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

The agentic examples (`05-*`, `06-*`) use tool names from the [precision-medicine-mcp](https://github.com/lynnlangit/precision-medicine-mcp) project:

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
| [Gemini API models](https://ai.google.dev/gemini-api/docs/models) | Google's LLM models |
| [SAFE-MCP Project](https://github.com/secure-agentic-framework/saf-mcp) | MCP attack techniques and mitigations |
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
