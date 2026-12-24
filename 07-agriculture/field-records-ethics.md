# Field Records Ethics: Identity, Confirmation and Cause

Farm records are messier than they look. A field's name drifts, fields split and merge, two sources disagree, and a bad year has more than one possible cause. Each is a place where an AI can be confidently wrong. This page covers the ethics of each, using [Precision Farm MCP](https://github.com/lynnlangit/precision-farm-mcp).

## Overview: Why Farm Records Are Hard

```
┌─────────────────────────────────────────────────────┐
│      ETHICAL CHALLENGES IN FARM RECORDS AI          │
├─────────────────────────────────────────────────────┤
│  Identity ────> Which field is "Hom Corner"?        │
│  Consent ─────> A human confirms every guess, once  │
│  Honesty ─────> Two records disagree: show both     │
│  Cause ───────> Weather or management? Don't claim  │
│  Resolution ──> Don't answer finer than the data    │
└─────────────────────────────────────────────────────┘
```

## 1. Field Identity Across Ten Years

A field name isn't a stable key. It drifts ("N 80", "north eighty", "N80"), is renamed, and stops meaning anything across a split or merge. [`field_identity.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/core/src/farm_core/field_identity.py) rebuilds the ten-year timeline from raw files using **acreage continuity**, not string matching. The repo built and proved this first, as the riskiest piece.

## 2. Human Confirmation, Not Auto-Approval

The synthetic data includes one trap, `DEF-ALIASTIE`: a ledger misspells "Home Quarter" as **"Hom Corner"**, and two fields have the same acreage.

```
"Hom Corner" (misspelled ledger row)
     │
     ├─ String similarity ──> "Section Corner"  ✗ wrong field,
     │   (auto-approve)        profit record silently dropped
     │
     └─ Human at ingest ────> "Home Quarter"    ✓ correct
```

| Rule | Where |
|------|-------|
| Every alias, field change and column mapping is confirmed once by a person at ingest, then saved | `ConfirmationGate` in [`governance.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/core/src/farm_core/governance.py), `farm-ingest` |
| A correction appends a new version, never overwrites | `confirmed_mappings*.json` |
| MCP servers can't prompt a person, so they refuse (`confirmation_required`) instead of guessing | [`confirm.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/core/src/farm_core/confirm.py) `refuse_unconfirmed` |
| Auto-approve refuses to run outside the example farms' folders | [`ingest_cli.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/host/src/farm_host/ingest_cli.py) `SyntheticDataRequired` |
| A test proves auto-approval gives a confidently wrong answer and confirmation fixes it | [`test_confirmation_gate.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/core/tests/test_confirmation_gate.py) |

**Lesson:** human-in-the-loop belongs where the data enters, not where the question is asked. See also [human-in-loop-agents.md](../05-agentic-safety/human-in-loop-agents.md).

## 3. Reconciliation: Disagreement Is a Finding

Some figures have two independent sources: yield monitor vs. scale tickets, ledger cost vs. as-applied cost. [`reconciliation.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/core/src/farm_core/reconciliation.py) returns **both figures and a neutral flag**, never a claim that the farmer's records are wrong. Check 5 stops the AI from misreporting whether they agree.

## 4. Weather or Management? Estimate Is Not Cause

[`expectation.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/core/src/farm_core/expectation.py) splits a yield shortfall using the field's own history:

| Term | Meaning |
|------|---------|
| `season_effect` | Shortfall a weather model expects for that season |
| `field_effect` | The field's persistent difference from the farm average |
| `residual` | What weather doesn't explain (hail lands here) |

These are **modeled**, kept in a separate `modeled` part of each response. Check 6 fails a sentence like "the main reason was a bad year with a seasonal effect of -5.16", and the model refuses (`AttributionUnavailable`) when there's too little data.

The weather is synthetic on purpose: with real weather the true split is unknowable, so an attribution claim can't be tested. With generated weather the answer is known, and a forced drought is correctly attributed to weather ([`test_expectation.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/core/tests/test_expectation.py)).

## 5. Don't Answer Finer Than the Data

| Case | Honest limit in the code |
|------|--------------------------|
| Zone profitability | Ledger cost is per acre, so only yield varies by zone; zone cost is field-uniform |
| Weeding robot | Herbicide **quantity** only; no cost or yield claims (check 7 fails any sentence that claims them) |
| Nitrogen | Always lb N/ac; UAN 32% is converted from gal/ac before comparing |

## Further Reading

- [precision-medicine-mcp](https://github.com/lynnlangit/precision-medicine-mcp): the healthcare design this repo adapts
- [genomics-ethics.md](../04-healthcare/genomics-ethics.md): the healthcare counterpart to this page
