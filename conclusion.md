# Conclusion

## Learnings
Rebuilding the customer-support workflow with Google’s A2A protocol reinforced how valuable clear agent boundaries are. Once each assistant exposed an AgentCard and a JSON-RPC endpoint, orchestration became a matter of passing tasks rather than wiring bespoke function calls. Pairing that with MCP meant the Customer Data Agent never needed to know *how* the database was implemented—it simply invoked standardized tools. The Router/Specialist pattern worked well in this setting: once the router knew which intents required data first (premium customers, billing escalations, etc.), the rest of the pipeline felt like composing Lego bricks.

## Challenges
The hardest problem was getting the negotiation scenarios to feel natural. Support needs customer IDs and billing context, but the Router must stay in control, so the prompts had to encourage the specialists to explicitly request missing context instead of hallucinating. Automating the demo helped shake out timing issues—spinning up three uvicorn servers, waiting for AgentCards, and then streaming queries uncovered race conditions I wouldn’t have spotted manually. Finally, running everything through a single script (and capturing logs) exposed how sensitive the Gemini API is to throttling, so I added conservative delays between scenarios to keep the run stable.
