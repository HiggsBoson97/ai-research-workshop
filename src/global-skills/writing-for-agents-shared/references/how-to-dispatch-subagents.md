# Dispatching Subagents from a Skill

When a skill delegates work to a subagent (for example, fresh-eyes review or parallel research tracks), make the dispatch **cold and self-contained**:

- State the **goal**, **current constraints**, and **exact input files** (never assume the subagent can see your chat history).
- State what the subagent **must not change** (e.g., never edit source files) and any step/round cap so it never loops.
- Specify the **proof of work** required (actual run outputs, verbatim quotes, rendered checks, and explicit limits)—not just a summary saying "looks good."
- Include a graceful fallback: if subagents are unavailable in the current session, execute the track or fresh check directly from disk.
