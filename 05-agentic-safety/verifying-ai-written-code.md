# Verifying AI-Written Code

AI can write code faster than people can check it. No single method settles whether to trust that code, so use several.

| Question | Method | Start with |
|----------|--------|------------|
| Does it do what we asked? | Tests written first | [Test-driven development](#1-does-it-do-what-we-asked) |
| Do we trust it yet? | Team practices | [Review, pairing, small steps](#2-do-we-trust-it-yet) |
| Can we prove it? | Counterexample search and formal proof | [Hypothesis](#3-can-we-prove-it) |
| Would we catch an agent evading its controls? | Limits, monitoring and red-teaming | [Oversight](#4-would-we-catch-an-agent-evading-its-controls) |

## 1. Does It Do What We Asked?

Kent Beck, known for test-driven development (TDD), uses it to keep AI on track in [Augmented Coding: Beyond the Vibes](https://newsletter.kentbeck.com/p/augmented-coding-beyond-the-vibes) (Jun 2025):

- Write one failing test, then only enough code to pass it.
- Commit only when every test passes.
- Keep refactoring and behavior changes in separate commits.

Beck lists three signs that the AI is going off track. The responses are our suggestions:

| Warning sign | What to do |
|--------------|------------|
| It goes in loops | Stop, and give it a smaller task |
| It adds features nobody asked for | Remove them |
| It disables or deletes tests | Restore them, and review every test change yourself |

## 2. Do We Trust It Yet?

In [Trust Factory](https://newsletter.kentbeck.com/p/trust-factory) (Jun 2026), Beck writes: "We're accumulating code faster than we are accumulating trust." The essay's answer is to go slower on purpose, with practices that build trust: programmer testing, pairing, continuous integration, refactoring and watching the code in production.

## 3. Can We Prove It?

**Searching** for counterexamples finds bugs, but usually can't show there are none. A **proof** covers every input, but only for what the specification says.

| Tool | What you get | Best for | Status (Dec 2026) |
|------|--------------|----------|-------------------|
| [Hypothesis](https://hypothesis.readthedocs.io/) | 🔍 Search: many generated tests | The easiest start in Python. Claude used it to [find real bugs in Python packages](https://www.anthropic.com/research/property-based-testing). | Active |
| [CrossHair](https://github.com/pschanely/CrossHair) | 🔍 Search with a solver. Small functions can sometimes be confirmed for all inputs. | Ordinary Python with type hints | Active |
| [Dafny](https://dafny.org/) | ✅ Proof | New code with its specification alongside. Compiles to Python, Java, Go, C# and JavaScript. | Nightly builds are active, but the last numbered release was Aug 2025 |
| [Lean](https://lean-lang.org/) | ✅ Proof | Critical logic. AWS [proves properties of a model of Cedar](https://lean-lang.org/use-cases/cedar/), its access-policy language, then tests the real code against that model. | Active |
| [Rattle](https://github.com/anthropics/rattle) | ✅ Proof, down to machine code | Learning and research only | ⚠️ Experimental: unmaintained research preview from Anthropic, not security audited, known holes |

### Try It: A Dose Limit Bug

This function caps a dose, then rounds it to the nearest 50 mg. It looks right:

```python
# dose.py
def capped_dose(weight_kg: int, mg_per_kg: int, max_mg: int) -> int:
    """Dose in mg, rounded to the nearest 50 mg.

    pre: 0 < weight_kg <= 300 and 0 < mg_per_kg <= 100 and 0 < max_mg <= 5000
    post: 0 <= __return__ <= max_mg
    """
    dose = min(weight_kg * mg_per_kg, max_mg)
    return (dose + 25) // 50 * 50
```

```python
# test_dose.py
from hypothesis import given, strategies as st
from dose import capped_dose

def test_example():  # one hand-picked case
    assert capped_dose(80, 15, 1000) == 1000

@given(st.integers(1, 300), st.integers(1, 100), st.integers(1, 5000))
def test_never_exceeds_max(weight_kg, mg_per_kg, max_mg):
    assert 0 <= capped_dose(weight_kg, mg_per_kg, max_mg) <= max_mg
```

```bash
pip install hypothesis crosshair-tool pytest
pytest test_dose.py
crosshair check dose.py   # reads the pre: and post: lines
```

| Check | Result |
|-------|--------|
| `test_example` | ✅ Passes, and misses the bug |
| Hypothesis | ❌ Finds a 50 mg dose where the maximum is 25 mg |
| CrossHair | ❌ Finds the same kind of error |

The cause is rounding up after the cap. Rounding down (`dose // 50 * 50`) fixes it: the tests pass, and `crosshair check --report_all dose.py` reports "Confirmed over all paths". That confirms the **limit**, not that the dose is right for a patient. *Teaching example only, not for clinical use.*

**People still own the specification.** If it leaves out a rule, a proof won't notice. Review it as carefully as the code.

## 4. Would We Catch an Agent Evading Its Controls?

Tests and proofs check code. They don't check what an agent does with its access.

[METR's assessment of Anthropic](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) (Dec 2026) tested that. Its researchers inserted 861 realistic attacks into Anthropic's monitoring of its own agents, and human reviewers flagged none of them. It did not test whether the models would try such attacks, and by early December Anthropic had fixes for most of the gaps, many of them partial.

| Lesson | Guide |
|--------|-------|
| Don't rely on monitoring alone. Limit what agents can reach. | [Sandboxing](tool-poisoning-defense.md#defense-strategy-b3-runtime-sandboxing) |
| Block risky actions before they run | [Human approval gates](human-in-loop-agents.md) |
| Attack your own monitoring to see what it misses | [Audit logging](audit-logging-agents.md) |

## Checklist

- [ ] Tests were written before the code, and a person reviewed any test changes
- [ ] Safety limits are written as properties and checked with Hypothesis or CrossHair
- [ ] A person reviewed the specification
- [ ] Critical logic has a formal proof, or a written reason why not
- [ ] The agent that wrote the code can't merge or deploy it alone
