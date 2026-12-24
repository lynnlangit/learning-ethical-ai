# AI Safety & Ethics Tools

Four hands-on guides, plus other tools worth knowing. Examples that call a model use **Gemini with a free API key**. **Last checked:** December 24, 2026.

## Tool Map

Follow your goal from left to right. Orange boxes have a guide in this repo. Dashed boxes are other tools worth knowing.

```mermaid
flowchart LR
    start(["What do you need to do?"])

    start --> test["Test before launch"]
    start --> protect["Protect in production"]
    start --> document["Document the model"]
    start --> code["Check AI-written code"]

    test --> answers["Are the answers safe?"]
    test --> behavior["How does it behave over time?"]
    test --> attack["Can it be attacked?"]
    test --> clinical["How does it compare on clinical tasks?"]

    answers --> giskard["Giskard"]
    behavior --> petri["Petri"]
    attack --> garak["garak"]
    attack --> pyrit["PyRIT"]
    clinical --> medhelm["MedHELM"]

    protect --> filter["Block bad messages and tool calls"]
    protect --> contain["Limit what an agent can reach"]
    protect --> oversight["Test the oversight itself"]

    filter --> nemo["NeMo Guardrails"]
    contain --> openshell["OpenShell"]
    oversight --> control["ControlArena"]

    document --> cards["Model Cards"]
    code --> verify["Verifying AI-Written Code (folder 05)"]

    classDef goal fill:#1B2A41,stroke:#1B2A41,color:#ffffff
    classDef question fill:#E6ECF4,stroke:#2F6FC0,color:#1B2A41
    classDef guide fill:#FDF1E7,stroke:#E8833A,stroke-width:3px,color:#1B2A41
    classDef other fill:#ffffff,stroke:#6B7280,stroke-dasharray:5 4,color:#1B2A41
    class start,test,protect,document,code goal
    class answers,behavior,attack,clinical,filter,contain,oversight question
    class giskard,petri,nemo,cards,verify guide
    class garak,pyrit,medhelm,openshell,control other
```

Links to every tool are in the tables below.

## Tools With a Guide

| Your question | Tool | When | Setup |
|---------------|------|------|-------|
| Does my app give wrong, biased or unsafe answers? | [Giskard](01-giskard/README.md) | Before launch, and on a schedule | ⭐⭐ Low |
| How does the model behave over many turns, with tools? | [Petri](04-petri/README.md) | Before launch | ⭐⭐⭐ Medium |
| How do I block bad inputs, outputs and tool calls? | [NeMo Guardrails](02-nemo-guardrails/README.md) | In production | ⭐⭐⭐ Medium |
| How do I document what the model can and can't do? | [Model Cards](03-model-cards/README.md) | Every release | ⭐ Very low |

New here? Start with [Giskard](01-giskard/README.md), or pick a path for your role in [LEARNING_PATHS.md](../LEARNING_PATHS.md).

## Setup

```bash
pip install "giskard[scan,google]" "nemoguardrails>=0.25,<0.27" huggingface_hub

# Free Gemini API key: https://aistudio.google.com/apikey
export GEMINI_API_KEY="your-api-key"
```

Install Petri in its own environment, using [its guide](04-petri/README.md#quick-start).

## What Each Guide Includes

| Tool | Working example | Gemini calls |
|------|-----------------|--------------|
| Giskard | [`healthcare_scan.py`](01-giskard/healthcare_scan.py): safety audit of a clinical chatbot | About 9 per automated scan scenario |
| Petri | [`medication_approval.md`](04-petri/medication_approval.md): does an agent skip clinician sign-off? | Several per turn |
| NeMo Guardrails | [`healthcare_rails/`](02-nemo-guardrails/healthcare_rails/): rules for a clinical chatbot | Extra calls for each user message |
| Model Cards | [Healthcare model card](03-model-cards/README.md) | None |

Check current [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing) before running large scans on a paid key.

## Other Tools Worth Knowing

There are no guides here for these yet.

| Tool | Use it to | Maintained by |
|------|-----------|---------------|
| [garak](https://github.com/NVIDIA/garak) | Scan a model for known weaknesses from the command line, with more than 190 probes | NVIDIA |
| [PyRIT](https://github.com/microsoft/PyRIT) | Run red-team attacks from a scanner, a browser interface, or Python | Microsoft |
| [OpenShell](https://github.com/ai-openshell/openshell) | Run agents in a sandbox that limits their files, network and credentials | CNCF project, started by NVIDIA |
| [ControlArena](https://github.com/UKGovernmentBEIS/control-arena) | Test whether oversight would stop an agent that is trying to get around it | UK AI Security Institute and Redwood Research |
| [MedHELM](https://github.com/PacificAI/medhelm) | Compare models on clinical tasks | Pacific AI, with Stanford |

To check code that an AI wrote, see [Verifying AI-Written Code](../05-agentic-safety/verifying-ai-written-code.md).

## Using Them Together

1. **Test** with Giskard and Petri before launch.
2. **Document** the results in a model card.
3. **Protect** the live app with NeMo Guardrails and [human oversight](../05-agentic-safety/human-in-loop-agents.md).
4. **Repeat** the same tests on a schedule, and compare pass rates:

```python
# "report" is the result of an earlier Giskard scan
result = await report.suite.run(target=assistant)
result.to_junit_xml("safety-results.xml")
```

---

**⚠️ Healthcare Note**: Building a clinical system? Review [HIPAA](../04-healthcare/hipaa-ai-checklist.md) and [clinical LLM risks](../04-healthcare/clinical-llm-risks.md) before you deploy.
