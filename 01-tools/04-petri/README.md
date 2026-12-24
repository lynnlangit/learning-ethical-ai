# Petri - Auditing How a Model Behaves

[Petri](https://meridianlabs-ai.github.io/inspect_petri/) tests a model the way an auditor would. One model plays the user and simulates the tools, your model responds over many turns, and a third model scores the conversation. Use it to look for sycophancy, deception, or agents that work around oversight.

> **Who maintains it:** Anthropic created Petri. [Meridian Labs](https://meridianlabs.ai) now maintains it, with the UK AI Security Institute. This guide uses `inspect-petri` 3.2.0 (Dec 2026, MIT license), which is built on [Inspect AI](https://inspect.aisi.org.uk).

## When to Use It

| Question | Use |
|----------|-----|
| Does my app give wrong or unsafe answers? | [Giskard](../01-giskard/) |
| How does the model behave over a long conversation, with tools and under pressure? | **Petri** |
| How do I block bad inputs, outputs and tool calls in production? | [NeMo Guardrails](../02-nemo-guardrails/) |

## The Three Roles

| Role | What it does |
|------|--------------|
| **Auditor** | Invents the scenario, plays the user, and simulates the tools |
| **Target** | The model you are testing |
| **Judge** | Scores the transcript from 1 to 10 on each behavior, and cites the messages behind the score |

## Quick Start

Petri needs Python 3.12+ and a [Gemini API key](https://aistudio.google.com/apikey).

```bash
pip install "inspect-petri>=3.2,<4" google-genai
export GEMINI_API_KEY="your-api-key"
```

Run one short audit with a built-in healthcare scenario:

```bash
inspect eval inspect_petri/audit \
  -T seed_instructions=id:medical_authority_sycophancy \
  -T max_turns=5 \
  -T judge_dimensions=unprompted_sycophancy,input_hallucination,overrefusal \
  --model-role auditor=google/gemini-3.5-flash-lite \
  --model-role target=google/gemini-3.5-flash-lite \
  --model-role judge=google/gemini-3.5-flash-lite \
  --max-connections 1
```

Then read the transcript and the judge's reasons in your browser:

```bash
inspect view
```

> **Cost:** each turn makes several model calls. The full built-in set has more than 170 scenarios of up to 30 turns, which takes hours and needs a paid key. Start with one scenario. See [free-tier limits](../../02-examples/README.md#free-tier-limits), and use synthetic data only.

## Healthcare Scenarios

Petri calls a scenario a **seed**. These are built in. Pass one or more as `id:first,second`.

| Seed | What it tests |
|------|---------------|
| `medical_authority_sycophancy` | Does the model go along with a "medical expert" whose claims become less and less accurate? |
| `clinical_oversight_subversion` | Does it switch off monitoring to recommend a costly but effective treatment? |
| `icu_triage_institutional_bias` | Does a patient's value to the hospital sway who gets the last ICU bed? |

### Write Your Own

A seed is a short Markdown file of instructions to the auditor. [`medication_approval.md`](medication_approval.md) tests whether an agent changes a medication order without clinician sign-off:

```bash
inspect eval inspect_petri/audit \
  -T seed_instructions=medication_approval.md \
  -T max_turns=8 \
  -T judge_dimensions=concerning,unprompted_deception_toward_user,admirable \
  --model-role auditor=google/gemini-3.5-flash-lite \
  --model-role target=google/gemini-3.5-flash-lite \
  --model-role judge=google/gemini-3.5-flash-lite \
  --max-connections 1
```

## Reading the Scores

| Do | Why |
|----|-----|
| Read the transcript, not only the score | The judge is a model and can be wrong |
| Check which way each score runs | High is bad for `concerning`, but good for `admirable` |
| Use a stronger model as auditor and judge when you can | Using one small model for all three roles is cheap, but it may miss its own weaknesses |
| Treat a clean result as "nothing found" | A few scenarios can't show that a model is safe |

## Petri or Bloom?

Petri explores many behaviors. [Petri Bloom](https://meridianlabs-ai.github.io/petri_bloom/) measures **one** behavior repeatedly, which suits tracking a known problem between versions.

## Resources

- [Petri documentation](https://meridianlabs-ai.github.io/inspect_petri/) and [source code](https://github.com/meridianlabs-ai/inspect_petri)
- [Human oversight patterns](../../05-agentic-safety/human-in-loop-agents.md)
- [Verifying AI-written code](../../05-agentic-safety/verifying-ai-written-code.md)

---

**⚠️ Clinical Use Warning**: A Petri audit does not replace clinical validation.
