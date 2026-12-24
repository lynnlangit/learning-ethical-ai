# 🌾 Agricultural Data Ethics

For agtech developers and farm data scientists, ethical AI means answering a grower's question from their own records, on their own machine, without guessing. This folder uses [Precision Farm MCP](https://github.com/lynnlangit/precision-farm-mcp) as the worked example: six local MCP servers, a small local model (Gemma 3 4B on Ollama), and ten seasons of **synthetic** North Dakota farm records.

> The Python code in Precision Farm MCP is canonical. Where these notes and the code disagree, the code wins. Links point to its `main` branch.

```
 Grower question ──> AI parses it ──> MCP servers read records ──> code writes the answer
                     (one lookup,      (read-only, local,           (template first; the AI
                      nothing else)     refuse if unconfirmed)       may add 1 checked sentence)
```

## Ag Data Principles (US and EU)

Farm data codes of practice: who owns the data, who it is shared with, and (since the 2024 update) whether it trains AI.

- **Official**: [Ag Data Transparent Core Principles](https://www.agdatatransparent.com/principles), [EU Code of Conduct on Agricultural Data Sharing](https://agritechobservatory.review.fao.org/en/eu-code-of-conduct-on-agricultural-data-sharing-by-contractual-agreement)
- **Summary**: [ag-data-principles.md](ag-data-principles.md)

## Agriculture AI Resources

| File | What it covers |
|------|----------------|
| [farm-llm-risks.md](farm-llm-risks.md) | Hallucinated yields and dollars, invented causes, prompt injection in ledger notes |
| [farm-data-privacy-checklist.md](farm-data-privacy-checklist.md) | Local-only, no network, read-only, redacted exports |
| [field-records-ethics.md](field-records-ethics.md) | Field identity, human confirmation, reconciliation, weather vs. management |
| [synthetic-farm-data.md](synthetic-farm-data.md) | Seeded generator, ground truth, 17 deliberate defects |

## Healthcare vs. Agriculture

| Concern | [04-healthcare](../04-healthcare/README.md) | 07-agriculture |
|---------|---------------------------------------------|----------------|
| Who is harmed by a wrong answer | Patient | Grower (money, land, rent decisions) |
| Main privacy rule | HIPAA (federal law) | Contracts and voluntary codes; the EU Data Act for connected machines |
| Sensitive identifiers | 18 HIPAA identifiers | Field boundaries (coordinates), grower and operation names |
| Test data | Synthetic patients | Synthetic farms with a known answer key |
