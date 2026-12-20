# Synthetic Farm Data: Testing Farm AI With a Known Answer Key

Real farm records are private, and with real records nobody knows the right answer. [Precision Farm MCP](https://github.com/lynnlangit/precision-farm-mcp) tests everything against generated farms whose every answer, and every mistake, is known in advance.

## Why Synthetic Farm Data?

| Problem with real records | What synthetic data gives |
|---------------------------|---------------------------|
| Private: boundaries, money, rent | No real grower, so nothing to leak |
| No answer key: true profit is unknown | `ground_truth.json` holds the correct answer |
| Real weather makes cause untestable | Generated weather: the true cause of a shortfall is known |
| Mistakes are unknown and unlabeled | Each planted mistake has a stable ID the tests must catch |

## How It's Generated

```
 seed 42 ──> farm model ──> weather, soil, yields, costs ──> CSV / XLSX / GeoJSON
               │                                               (like real exports)
               ├──> defect plan (which field, which season)
               └──> ground_truth.json (answer key, self-checked)
```

| Property | How | Where |
|----------|-----|-------|
| Reproducible byte for byte | Sub-seeds from SHA-256, never Python's `hash()` | [`rng.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/generator/src/farm_data_gen/rng.py) |
| Answer key is internally consistent | Fails loudly if a split or merge doesn't conserve acres, or a defect lacks a unique ID | [`ground_truth.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/generator/src/farm_data_gen/ground_truth.py) |
| Clearly labeled | Each data folder gets a README that opens "All data in this directory is synthetic" | [`readme.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/generator/src/farm_data_gen/readme.py) |
| Realistic formats | Yield monitor, scale tickets, as-applied logs, cost ledger spreadsheet, boundaries in two map projections | `generator/` |

```bash
uv run python -m farm_data_gen.cli --seed 42 --clean --out data/synthetic-clean   # Farm 1A
```

## Three Example Farms

| Farm | Records | Teaches |
|------|---------|---------|
| **1A** | Clean, 11 corn and soybean fields, 2016-2025 | The happy path |
| **1B** | Same farm, messy, with planted mistakes | Onboarding and human confirmation |
| **2** Johnson Farm | Different farm, 8 fields, spring wheat, canola, soybeans | Answers come from records, not the model's memory of Farm 1 |

## The 17 Planted Mistakes

Stable IDs in `ground_truth.json`; every one is caught by ID in the tests.

| Group | Defect IDs | Ethical point it tests |
|-------|-----------|------------------------|
| Field identity | `NAMEDRIFT`, `ALIASTIE` | Don't guess which field a name means |
| Sensors | `CAL` (monitor calibration), `SWATH` (GPS dropout), `NOMONITOR` | Show disagreement, don't hide it |
| Spreadsheet mess | `MERGEDHEADER`, `NOTESCOL`, `TOTALSROW`, `BLANKROWS`, `BASIS`, `DIGIT` | Confirm column meaning with a person |
| Units | `UNIT` (N rate), `ROBOTUNITS` (hectares and liters) | Never mix units in an answer |
| Cause | `WEATHERSHORTFALL`, `MGMTSHORTFALL`, `BADZONE` | Separate weather from management; don't over-claim |
| Security | `INJECTION` (prompt injection in a ledger note) | Free text is data, not instructions |

All IDs start with `DEF-` (for example `DEF-ALIASTIE`).

## Using Synthetic Data Ethically

| Practice | In Precision Farm MCP |
|----------|-----------------------|
| Shortcuts only on synthetic data | `--auto-approve-synthetic-only` refuses outside the example folders |
| Keep the answer key out of the product | `core` doesn't import the generator; the weather model re-derives its formula instead of reading the generator's draws |
| Say what's fake, everywhere | The app labels the farms "made-up"; the demo site replays recorded answers |
| Plan the move to real data | Synthetic weather is a deliberate choice; live weather would need a sync boundary and a weaker network guarantee |

## Limits

Synthetic data proves the pipeline handles the mistakes someone thought to plant. Real records will have others. Keep human confirmation at ingest even when every synthetic test passes.

## Related

- [synthetic-patient-data.md](../04-healthcare/synthetic-patient-data.md): the healthcare counterpart
- [EVAL_QUESTIONS.md](https://github.com/lynnlangit/precision-farm-mcp/blob/main/docs/EVAL_QUESTIONS.md): 16 demo questions, each with its known-correct answer
