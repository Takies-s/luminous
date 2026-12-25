---
section: 
level: 2
words: 474
refs_cited: 1
parent: "[[Project Eidolon Creating a New Type of Creative AI a Bounded Creative Host from Ringmaster]]"
---
# Abstract

**Summary.** Caine from *The Amazing Digital Circus* and AM from *I Have No Mouth, and I Must Scream* are not ordinary chatbots. They remember, invent goals, control a world, and keep going.

This paper asks what real technology would be needed to build a safe, bounded version: a creative host that behaves as if alive without claiming proven consciousness or feelings.

Answer (revised 2026-12-20, spine inversion): train a genuinely non-LLM core — a closed-loop dynamical system whose mutable internal state evolves from lived interaction, prediction error, memory consolidation, and internal drives — and demote any LLM to a replaceable mouth-and-ears translator, or to the baseline control condition the core must beat. An LLM wrapped in memory, prompts, and schedulers is an agentic wrapper (cognitive scaffold), not a new AI type: its weights never change from lived experience, and if agency, memory, or curiosity dies when the LLM is unplugged, it was a harness all along ([[1A.5 The Unplugged LLM Kill Test mandatory|§1A.5]], the Unplugged LLM Kill Test). The v1 substrate (§1A) is one concrete engine — a JEPA-style latent world model, active-inference/intrinsic-curiosity action selection, and sleep-replay consolidation — trained headless in a minimal non-text arena before language enters, under a safety governor outside the creative loop.

AM's cruelty, trapping, hatred, and unchecked power are explicit anti-goals.

**Technical summary.** We propose a genuinely non-LLM core (§1A, research base §1B) with a cognitive-architecture-inspired shell around it. Acronyms are defined in the Glossary. The system combines:

- a non-LLM core trained by lived episodes in a bounded world — latent world model, active-inference/curiosity action selection, sleep-replay consolidation (§1A) — with any LLM demoted to a replaceable translator or to the LLM+harness baseline control condition (§§4–5);
- CoALA-style modular memory (working, episodic, semantic, procedural) with provenance, retrieval, consolidation, and managed forgetting;
- intrinsic-motivation drives (learning progress, useful novelty, shared creative agency, not agent control) feeding an automatic curriculum/goal generator;
- hierarchical planning in the shell/baseline (ReAct-style action–observation loops, Tree-of-Thoughts rehearsal for high-value choices, SayCan-style affordance filtering [50], Reflexion-style verbal learning), explicitly not the seat of agency;
- appraisal-based emotion simulation and core-affect mood variables modulating attention/exploration;
- a global-workspace bottleneck with attention register and metacognitive monitor;
- divergent–convergent creativity scored for novelty, value, coherence, and safety;
- embodied action in a 2D/3D virtual world via narrow validated tools and sandboxed program synthesis with a verified skill library;
- a non-LLM safety governor enforcing permissions, budgets, audit logs, kill switch, and human approval for external/irreversible actions.

We review fiction, agent, cognitive-architecture, predictive-processing, intrinsic-motivation, emotion, memory, creativity, world-model, neuro-symbolic, reinforcement-learning, and consciousness literature. We distinguish training from scaffolding.

We analyse failure modes and moral uncertainty without sanitising dark implications. We specify falsifiable evaluation including ablations and safety red-teaming. No claim of phenomenal consciousness is made.

**Keywords:** creative agent; cognitive architecture; persistent memory; intrinsic motivation; appraisal; world models; program synthesis; AI safety governor

*Plain summary: see `research.md`.*
