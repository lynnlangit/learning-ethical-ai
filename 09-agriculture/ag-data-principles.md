# Ag Data Principles: ADT Core Principles and the EU Code of Conduct

Farm data has no HIPAA. In the US it is governed mostly by contracts and a voluntary code; in the EU by a voluntary code plus the Data Act. This page summarizes both and maps them to [Precision Farm MCP](https://github.com/lynnlangit/precision-farm-mcp).

## The Two Codes

| | Ag Data Transparent (US) | EU Code of Conduct |
|---|---|---|
| **Full name** | Core Principles for Agricultural Data | EU Code of Conduct on Agricultural Data Sharing by Contractual Agreement |
| **Origin** | American Farm Bureau and industry, 2014; certification since 2016; updated 2024 | Copa-Cogeca, CEMA and other EU farm and agri-business groups, 2018 |
| **Shape** | 16 principles; providers can be certified | 5 principle areas for data contracts |
| **AI** | 2024 update: say whether farm data trains ML or AI models | Not addressed directly |
| **Official** | [agdatatransparent.com/principles](https://www.agdatatransparent.com/principles) | [FAO Agritech Observatory summary](https://agritechobservatory.review.fao.org/en/eu-code-of-conduct-on-agricultural-data-sharing-by-contractual-agreement) |

The EU Data Act (applicable since September 2025) adds a legal right for users of connected products, such as tractors and combines, to access the data those machines generate.

## Core Idea: The Farmer Owns the Data

```
┌───────────────────────────────────────────────────────────┐
│               WHO CONTROLS FARM DATA?                     │
├───────────────────────────────────────────────────────────┤
│  Typical cloud agtech     Farmer ──> Provider cloud ──> ? │
│                           (contract decides who sees it)  │
│                                                           │
│  Precision Farm MCP       Farmer ──> own laptop ──> Farmer│
│                           (nothing is sent anywhere)      │
└───────────────────────────────────────────────────────────┘
```

Most principles are about what a provider may do once data leaves the farm. A local-first design removes the provider from the data path, so many principles are met by construction. The rest still apply to the AI itself.

## ADT Principles Mapped to the Code

| Principle | What it asks | How Precision Farm MCP handles it |
|---|---|---|
| Ownership and control | Farmer owns their data | Records stay in the farmer's own folder; no account, no upload |
| Collection | Collect only with explicit consent | Nothing is collected; the app reads files the farmer puts in `data/` |
| Transparency | Say how data is used, including AI training | Gemma runs locally; it never trains on the records. Each answer shows **Show the records**: every file, tab and row used ([`records_behind.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/core/src/farm_core/records_behind.py)) |
| Choice | Opt in or out | The AI's sentence is optional; `farm-cli --intent` answers with zero model calls |
| Portability | Get your data back in a usable format | The data never leaves its original CSV, XLSX and GeoJSON files |
| Disclosure and sale limitation | Share only as agreed | No network code path ([`test_no_network.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/host/tests/test_no_network.py)) |
| Anonymization and aggregation | Prevent identifying one farm | Exports strip coordinates and grower names by default ([`governance.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/core/src/farm_core/governance.py) `redact()`) |
| Security | Reasonable safeguards | Read-only by default; hash-chained audit log ([`audit.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/core/src/farm_core/audit.py)) |
| Retention and deletion, termination | Delete on request | Delete the folder; no copies elsewhere |
| Anti-competitive activities | No commodity speculation with farm data | No third party ever sees the data |

## EU Code Areas Mapped to the Code

| Area | Precision Farm MCP |
|---|---|
| Data ownership | Farmer's files, farmer's disk |
| Access, control and portability | Original files untouched; confirmed mappings in a versioned JSON the farmer can read |
| Data protection and transparency | Every query, tool call, confirmation and export is logged |
| Privacy and security | No network, redacted exports, `--lan` sharing is opt-in |
| Liability and IP | Out of scope for code; the answers are never recommendations, which limits liability |

## What the Codes Don't Cover

The codes focus on data sharing. They say little about whether an AI **answer** is true. That is the subject of [farm-llm-risks.md](farm-llm-risks.md) and [field-records-ethics.md](field-records-ethics.md).
