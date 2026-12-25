---
section: 
level: 3
words: 175
refs_cited: 0
parent: "[[5. Mechanisms]]"
---
# Curiosity/novelty weights (§5.6.6, initial hypotheses)

`score = w1·unfamiliarity + w2·learning_gain + w3·useful_surprise
        − w4·repetition − w5·noise − 0.5·cost_norm − 2.0·risk_norm`

| Weight | w1 unfamiliarity | w2 learning gain | w3 useful surprise | w4 repetition | w5 noise |
|---|---|---|---|---|---|
| Initial value | 0.6 | 1.0 | 0.7 | 0.8 | 1.2 |

All terms normalised to [0, 1] before weighting; cost_norm = estimated tokens /
per-goal cap; risk_norm from governor risk class (low 0, medium 0.25, high 0.6,
forbidden = rejected outright, not scored). Learning gain is weighted highest
and noise penalised hardest so the noisy-TV trap loses by construction; [[6.3 Goal generation quality|§6.3]]
tests whether it loses in practice. Ablation grid: each weight × {0.5, 1, 2}
one at a time on the goal-generation protocol.

Goal ranking uses the same form; goal bounds (single set, [[5.6.3 Background heartbeat tick|§5.6.3]]): allowed
domains = {create_artefact, design_adventure_or_game, learn_named_skill,
maintain_world, reflect_or_consolidate, prepare_message_for_approval};
horizon ≤ 7 days; queue cap 12 proposed + 1 active background goal; expiry
default 48 h; one active episode wall-span ≤ 2 h; any goal outside allowed
domains requires Duck approval before queueing.

## Sub-sections
- [[5.7.3 Retrieval confidence provenance extends 4.5.4 4.6 5.1 5.6.1]]
- [[5.7.4 Tool schemas clamps sandbox limits extends 4.5.9 4.5.10 5.4]]
- [[5.7.5 Workspace and prediction log extends 4.5.3]]
