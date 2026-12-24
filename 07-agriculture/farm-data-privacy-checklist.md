# Farm Data Privacy Checklist for AI Applications

A practical checklist for AI tools that read a grower's records. Each item points to where [Precision Farm MCP](https://github.com/lynnlangit/precision-farm-mcp) implements it, so you can copy the pattern.

## Quick Reference: Where Does the Data Go?

```
Does the AI tool send farm records off the farmer's machine?
    │
    ├─ YES ──> Contract must cover ownership, sharing, AI training,
    │          deletion (see ag-data-principles.md)
    │
    └─ NO (local-first)
        │
        └─ Can anyone else on the network reach the app?
            │
            ├─ YES ──> Make it opt-in and say so on screen
            │
            └─ NO ──> ✅ Data stays with the farmer. Prove it with a test.
```

## Sensitive Farm Data

| Category | Examples | Why it matters |
|----------|----------|----------------|
| **Location** | Field boundaries, yield monitor GPS points | Identifies the farm and its land |
| **Identity** | Grower, owner, operation name | Links records to a person |
| **Financial** | Cost ledger, rent terms, profit by field | Landlords, lenders and buyers could use it against the grower |
| **Agronomic** | Yields, input rates, as-applied logs | Market and competitive value |
| **Free text** | Ledger notes | May hold anything, including injected instructions |

## Checklist

### Data Location

| ✓ | Item | Precision Farm MCP |
|---|------|--------------------|
| ☐ | Model runs locally | Gemma 3 4B on Ollama |
| ☐ | Tool servers use stdio, not HTTP | [`mcp_client.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/host/src/farm_host/mcp_client.py): six stdio child processes |
| ☐ | A test proves no outbound network | [`test_no_network.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/host/tests/test_no_network.py): socket patch during a real question, plus an AST scan of every server for network imports |
| ☐ | Web UI binds to localhost by default | `127.0.0.1`; `--lan` opens it to the shared Wi-Fi and must be chosen |

### Access and Writes

| ✓ | Item | Precision Farm MCP |
|---|------|--------------------|
| ☐ | Read-only by default | `HostConfig.require_write()` in [`governance.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/core/src/farm_core/governance.py): one choke point for every write |
| ☐ | Servers can't change the data | MCP tools are read-only; DuckDB is an in-memory copy |
| ☐ | Exports redact location and identity by default | `redact()` strips lat/lon and grower, owner and operation names unless explicitly overridden |

### Audit

| ✓ | Item | Precision Farm MCP |
|---|------|--------------------|
| ☐ | Every query, tool call, confirmation and export is logged | [`audit.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/core/src/farm_core/audit.py) |
| ☐ | Log is tamper-evident | Each entry hashes the previous one; `verify()` detects edits, reorders and deletes |
| ☐ | Safe under concurrent writers | [`test_audit_multiprocess.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/host/tests/test_audit_multiprocess.py): host and two live server processes |
| ☐ | Governance metrics come from the log | `farm-metrics`: human catch rate, grounding, faithfulness, sovereignty integrity ([`metrics.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/core/src/farm_core/metrics.py)) |

### Transparency to the Grower

| ✓ | Item | Precision Farm MCP |
|---|------|--------------------|
| ☐ | Show which records produced the answer | **Show the records**: every file, tab and row |
| ☐ | Label AI-written text | Blue "Added by the AI, then checked"; code-written text is green |
| ☐ | Show failed AI output, not hide it | **How we checked it** shows the withheld sentence, struck out |

## Common Pitfall: "Nothing Leaves" Without Proof

The sovereignty metric reports `network_calls_attempted: 0` as a **structural guarantee** backed by tests, not an audit-log count. An empty log search would always say 0 and prove nothing ([`metrics.py`](https://github.com/lynnlangit/precision-farm-mcp/blob/main/core/src/farm_core/metrics.py) `sovereignty_integrity`).

## Future Tension: Live Data

Live weather would need a sync boundary, weakening "no outbound network" to "no network at query time". The repo keeps weather synthetic and says any change to `test_no_network.py` must update its architecture doc first ([ARCHITECTURE.md](https://github.com/lynnlangit/precision-farm-mcp/blob/main/docs/ARCHITECTURE.md#known-future-tensions)).
