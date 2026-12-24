# Learning Ethical AI

![Ethical AI Repository](images/ethical-ai-repo.svg)

[![Last Updated](https://img.shields.io/badge/Last%20Updated-December%202026-blue)](https://github.com/lynnlangit/learning-ethical-ai)
[![Python](https://img.shields.io/badge/Python-3.12+-green)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-Apache_2.0-blue)](LICENSE)
[![Gemini API](https://img.shields.io/badge/LLM-Gemini%20API-orange)](https://ai.google.dev/gemini-api/docs)

Study resources and working examples for developers building safe, responsible AI in the **generative and agentic era**, with a focus on healthcare. New here? Pick a role-based path in **[LEARNING_PATHS.md](LEARNING_PATHS.md)**.

## 📂 What's Inside

| Folder | What you'll find |
|--------|------------------|
| [01-tools](01-tools/README.md) | Giskard, NeMo Guardrails, Model Cards, Petri: setup and comparison |
| [02-examples](02-examples/README.md) | Six Colab notebooks, from a first safety scan to agent ethics patterns |
| [03-papers](03-papers/README.md) | Curated research papers |
| [04-healthcare](04-healthcare/README.md) | Clinical LLM risks, HIPAA, genomics, WHO guidance, synthetic data |
| [05-agentic-safety](05-agentic-safety/README.md) | MCP threats, Safe-MCP patterns, human-in-the-loop, tool poisoning, audit logging, verifying AI-written code, interactive [threat simulator](05-agentic-safety/mcp-threat-simulator.md) |
| [06-governance](06-governance/README.md) | Map of US and European AI laws, EU AI Act, NIST AI 600-1, US courts and state laws, risk tiering |
| [07-agriculture](07-agriculture/README.md) | Farm data ethics, using Precision Farm MCP: ag data principles, farm LLM risks, privacy, synthetic farms |
| [08-mcp-server](08-mcp-server/README.md) | MCP server that lets AI assistants search this repo |

## 🚀 Quick Start

The notebooks run in your browser with Google Colab. There is nothing to install.

1. Get a free Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey). Asked for a Google Cloud project? [See this fix](02-examples/README.md#asked-for-a-google-cloud-project).
2. Open the [first notebook in Colab](https://colab.research.google.com/github/lynnlangit/learning-ethical-ai/blob/main/02-examples/01-giskard-quickstart.ipynb).
3. Save the key in Colab's **Secrets** (key icon, left sidebar) as `GEMINI_API_KEY`, then run the cells.

All six notebooks, and how to run them on your own computer, are in [02-examples](02-examples/README.md).

## ✅ Ethics-by-Design Checklist

| Before you deploy | Guide |
|-------------------|-------|
| Classify the system's risk | [risk-tiering-template.md](06-governance/risk-tiering-template.md) |
| Run a safety scan | [01-giskard](01-tools/01-giskard/) |
| Audit behavior over long conversations | [04-petri](01-tools/04-petri/) |
| Add runtime guardrails | [02-nemo-guardrails](01-tools/02-nemo-guardrails/) |
| Check EU AI Act duties (if deploying in the EU) | [eu-ai-act-checklist.md](06-governance/eu-ai-act-checklist.md) |
| Check court AI rules (legal tech) | [us-court-ai-justice.md](06-governance/us-court-ai-justice.md) |
| Check HIPAA (clinical use) | [hipaa-ai-checklist.md](04-healthcare/hipaa-ai-checklist.md) |
| Check farm data privacy (agtech) | [farm-data-privacy-checklist.md](07-agriculture/farm-data-privacy-checklist.md) |
| Audit MCP / agent security | [mcp-security-threats.md](05-agentic-safety/mcp-security-threats.md) |
| Check code that an AI wrote | [verifying-ai-written-code.md](05-agentic-safety/verifying-ai-written-code.md) |
| Add human oversight for high-risk actions | [human-in-loop-agents.md](05-agentic-safety/human-in-loop-agents.md) |
| Write a model card | [03-model-cards](01-tools/03-model-cards/) |
| Turn on audit logging | [audit-logging-agents.md](05-agentic-safety/audit-logging-agents.md) |

## 💬 Chat with this Repo

Add this repo as a GitHub source in [NotebookLM](https://notebooklm.google.com/) to ask questions or get an audio overview, or connect your AI assistant to the [MCP server](08-mcp-server/README.md).

## 🤝 Contributing and License

Contributions are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md). Licensed under Apache 2.0; see [LICENSE](LICENSE).

**Author:** [Lynn Langit](https://github.com/lynnlangit), healthcare AI ethics, cloud architecture and precision medicine.
