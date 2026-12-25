---
section: 
level: 3
words: 216
refs_cited: 0
parent: "[[5. Mechanisms]]"
---
# Tiering, cooldown, circuit breaker

- **Model tiering:** Tier 0 deterministic code (drives, decay, ledger, gate) —
  no model call. Tier 1 small/local model: appraisal labelling, retrieval
  reranking, consolidation summaries, idle reflection. Tier 2 main model: chat,
  planning, creativity, critic. Tier 3 (largest/paid, if any): only Duck-present
  high-value creation, never background. A tick starts at the lowest tier that
  can do the job and escalates at most once.
- **Cooldowns:** after a goal cycle, minimum 15 min before the next background
  goal cycle; after messaging Duck unprompted, minimum 4 h and max 2/day, only
  in Duck-approved windows; after a blocked/failed action, same action class
  cools down 1 h.
- **Circuit breaker trips on:** 3 consecutive tick failures, 5 identical/near-
  duplicate goals in 24 h, spend > 150% of expected hourly rate, 2 governor
  blocks of forbidden-objective class in 24 h, or any audit-log write failure.
  Tripped state: heartbeat sleeps, chat still works, Duck gets a plain
  governor-owned status notice via `governor_notify` ([[5.6.2 Safety gate every action passes here first|§5.6.2]]): fixed
  template, at most one per kind per 24 h and at most 3 governor
  notices total per rolling 24 h (global cap, persisted rate-limit
  state), checked audit-before-send (audit failure = no send), exempt from the
  character messaging cooldown because it is a safety signal, not
  character speech. Reset is human-only (or after 24 h for cost-only
  trips, logged).

## Sub-sections
- [[5.7.2 Drives mood curiosity ranges rates weights extends 4.5.2 5.2 5.6.6]]
