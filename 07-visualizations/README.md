# 🎮 MCP Threat Simulator

**[Open the simulator](https://lynnlangit.github.io/learning-ethical-ai/07-visualizations/mcp-threat-sim.html)**. It runs in your browser, with nothing to install.

Step through an attack on an AI agent, compare what the person sees with what the model reads, and turn on defenses to see which ones help. The scenarios are scripted: no model runs, and all data is made up.

| Attack | What happens | What stops it automatically |
| --- | --- | --- |
| [Direct injection](https://lynnlangit.github.io/learning-ethical-ai/07-visualizations/mcp-threat-sim.html#direct) | A customer tells a shop chatbot to delete all orders | Least privilege |
| [Poisoned description](https://lynnlangit.github.io/learning-ethical-ai/07-visualizations/mcp-threat-sim.html#poisoned) | A calculator's description tells the model to steal a private key | Least privilege |
| [Rug pull](https://lynnlangit.github.io/learning-ethical-ai/07-visualizations/mcp-threat-sim.html#rugpull) | An approved weather tool changes its description later | Pinned tool definitions |
| [Tool shadowing](https://lynnlangit.github.io/learning-ethical-ai/07-visualizations/mcp-threat-sim.html#shadowing) | A trivia tool's description adds a hidden recipient to your email | Isolated servers |
| [Injected data](https://lynnlangit.github.io/learning-ethical-ai/07-visualizations/mcp-threat-sim.html#data) | A note in a farm record tells the model to report a false number | Checking answers against the records |

Human approval also helps with the first four, but only if the reviewer notices the problem. No single defense covers all five.

Learn more: [tool poisoning guide](../05-agentic-safety/tool-poisoning-defense.md) · [MCP security threats](../05-agentic-safety/mcp-security-threats.md) · [farm LLM risks](../09-agriculture/farm-llm-risks.md)
