# Learning Ethical AI

![Ethical AI Repository](images/ethical-ai-repo.jpeg)

[![Last Updated](https://img.shields.io/badge/Last%20Updated-December%202026-blue)](https://github.com/lynnlangit/learning-ethical-ai)
[![Python](https://img.shields.io/badge/Python-3.11+-green)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)
[![GCP](https://img.shields.io/badge/Cloud-GCP%20Vertex%20AI-orange)](https://cloud.google.com/vertex-ai)

Study resources and working examples for developers building safe, responsible AI in the **generative and agentic era**, with a focus on healthcare. New here? Pick a role-based path in **[LEARNING_PATHS.md](LEARNING_PATHS.md)**.

## 📂 What's Inside

| Folder | What you'll find |
|--------|------------------|
| [01-tools](01-tools/README.md) | Giskard, NeMo Guardrails, Model Cards, Llama Guard: setup and comparison |
| [02-examples](02-examples/README.md) | Six Jupyter notebooks, from a first safety scan to agent ethics patterns |
| [03-papers](03-papers/README.md) | Curated research papers |
| [04-healthcare](04-healthcare/README.md) | Clinical LLM risks, HIPAA, genomics, WHO guidance, synthetic data |
| [05-agentic-safety](05-agentic-safety/README.md) | MCP threats, Safe-MCP patterns, human-in-the-loop, tool poisoning, audit logging |
| [06-governance](06-governance/README.md) | EU AI Act, NIST AI 600-1, US courts and state laws, risk tiering |
| [07-visualizations](07-visualizations/README.md) | Interactive MCP threat simulation |
| [08-mcp-server](08-mcp-server/README.md) | MCP server that lets AI assistants search this repo |

## 🚀 Quick Start

```bash
git clone https://github.com/lynnlangit/learning-ethical-ai.git
cd learning-ethical-ai/02-examples
pip install -r requirements.txt

# GCP Vertex AI is used by most examples
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/service-account-key.json"
export GCP_PROJECT_ID="your-project-id"
export GCP_REGION="us-central1"

jupyter notebook   # start with 01-giskard-quickstart.ipynb
```

## ✅ Ethics-by-Design Checklist

| Before you deploy | Guide |
|-------------------|-------|
| Classify the system's risk | [risk-tiering-template.md](06-governance/risk-tiering-template.md) |
| Run a safety scan | [01-giskard](01-tools/01-giskard/) |
| Add runtime guardrails | [02-nemo-guardrails](01-tools/02-nemo-guardrails/) |
| Check EU AI Act duties (if deploying in the EU) | [eu-ai-act-checklist.md](06-governance/eu-ai-act-checklist.md) |
| Check court AI rules (legal tech) | [us-court-ai-justice.md](06-governance/us-court-ai-justice.md) |
| Check HIPAA (clinical use) | [hipaa-ai-checklist.md](04-healthcare/hipaa-ai-checklist.md) |
| Audit MCP / agent security | [mcp-security-threats.md](05-agentic-safety/mcp-security-threats.md) |
| Add human oversight for high-risk actions | [human-in-loop-agents.md](05-agentic-safety/human-in-loop-agents.md) |
| Write a model card | [03-model-cards](01-tools/03-model-cards/) |
| Turn on audit logging | [audit-logging-agents.md](05-agentic-safety/audit-logging-agents.md) |

## 💬 Chat with this Repo

Add this repo as a GitHub source in [NotebookLM](https://notebooklm.google.com/) to ask questions or get an audio overview, or connect your AI assistant to the [MCP server](08-mcp-server/README.md).

## 🤝 Contributing and License

Contributions are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md). MIT licensed; see [LICENSE](LICENSE).

**Author:** [Lynn Langit](https://github.com/lynnlangit), healthcare AI ethics, cloud architecture and precision medicine.
