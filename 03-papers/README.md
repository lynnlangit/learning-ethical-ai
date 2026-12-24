# 📜 Research Summaries (TL;DR)

One takeaway per publication, grouped by topic. **Last checked:** December 22, 2026.

**Source types:** 🔬 peer-reviewed · 📝 not yet peer-reviewed · 🏢 a company describing its own work · 🏛️ law, public body, or annual report

## 🤖 Agents and Tools

| Publication | Date | Type | Key takeaway |
| --- | --- | --- | --- |
| [Security oversight agent for coding agents](https://storage.googleapis.com/gdm-deepmind-com-prod-public/media/documents/SecurityOversightAgent.pdf) (Google DeepMind) | Dec 2026 | 🏢 | Check each tool call before it runs: fixed rules first, an LLM only for unclear cases. It flagged 1.43% of live tool calls for review. |
| [Assessment of Anthropic's agent controls](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) (METR) | Dec 2026 | 📝 | Researchers inserted 861 realistic attacks into Anthropic's agent monitoring, and human reviewers flagged none. It did not test whether models would try. See [verifying AI-written code](../05-agentic-safety/verifying-ai-written-code.md). |
| [MCP Tool Poisoning in Agentic AI Frameworks](https://arxiv.org/abs/2611.03555) | Nov 2026 | 📝 | Attacks succeeded in 22.9% of the 9,215 tests that could be scored, across 12 frameworks. Resistance depended mainly on the model. See the [tool poisoning guide](../05-agentic-safety/tool-poisoning-defense.md). |
| [AI Agent Traps](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6372438) (Google DeepMind) | Mar 2026 | 📝 | Names six kinds of web content that can hijack an agent, including traps aimed at its memory and at the human overseeing it. |
| [Trustworthy Agentic AI: A Cross-Layer Review](https://f1000research.com/articles/14-905) | Sep 2025 | 📝 | Reviews agent architectures, threats, and governance together, rather than treating security as a single layer. |

## 🧪 Safety and Evaluation

| Publication | Date | Type | Key takeaway |
| --- | --- | --- | --- |
| [Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations) (Anthropic) | Nov 2026 | 🏢 | Test over-refusal as well as harm, use multi-turn conversations, and check AI graders against human labels. |
| [Frontier Safety Framework v3.1](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf) (Google DeepMind) | Apr 2026 | 🏢 | Adds Tracked Capability Levels, an earlier warning tier below the Critical Capability Levels (CCLs) used for severe risks. |
| [Sycophantic AI Decreases Prosocial Intentions and Promotes Dependence](https://www.science.org/doi/10.1126/science.aec8352) (*Science*, [free preprint, earlier figures](https://arxiv.org/abs/2510.01395)) | Mar 2026 | 🔬 | 11 models affirmed users' actions 49% more often than people did. Users became less willing to repair conflicts, yet preferred those models. |

## 🏥 Health

| Publication | Date | Type | Key takeaway |
| --- | --- | --- | --- |
| [Racial and Gender Disease Stereotypes in Reasoning LLMs](https://www.jmir.org/2026/1/e82256) (*JMIR*) | May 2026 | 🔬 | In 36,000 generated patient cases, o3-mini and DeepSeek-R1 showed no improvement over published GPT-4 results. |
| [Automation Bias among Physicians Trained in AI Literacy](https://doi.org/10.1056/AIoa2501001) (*NEJM AI*, [free preprint](https://www.medrxiv.org/content/10.1101/2025.08.23.25334280v2)) | Apr 2026 | 🔬 | In a trial of 44 AI-trained physicians, flawed LLM advice lowered diagnostic reasoning scores by 14 percentage points. |
| [Guidance on Large Multi-Modal Models](https://www.who.int/publications/i/item/9789240084759) (WHO) | Mar 2025 (first released Jan 2024) | 🏛️ | Warns about automation bias in clinical use. See the [WHO summary](../04-healthcare/who-lmm-guidelines.md). |

## ⚖️ Policy and Industry

| Publication | Date | Type | Key takeaway |
| --- | --- | --- | --- |
| [AI Index 2026: Responsible AI](https://hai.stanford.edu/ai-index/2026-ai-index-report/responsible-ai) (Stanford HAI) | Apr 2026 | 🏛️ | Recorded AI incidents rose from 233 to 362 in a year. The average model transparency score fell from 58 to 40. |
| [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) | 2024, amended 2026 | 🏛️ | High-risk AI needs a conformity assessment. For most stand-alone systems this is [internal, not a third-party audit](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-43). See the [checklist and dates](../06-governance/eu-ai-act-checklist.md). |

Older papers are in [archive](archive/).
