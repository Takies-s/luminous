# Project Eidolon

Creating a new type of creative AI — a bounded creative host. Caine is the target example, AM is the anti-goal. The goal is a genuinely new way to train an AI: not an LLM harness, not standard generative AI, not turn-based.

- `paper.md` — the full paper (source of truth, nothing trimmed)
- `paper.pdf` — rendered PDF
- `section-5-5-companion.md` — retained §5.5 research
- `reports/` — hourly progress reports

## For AI agents: query the paper as a graph

Don't read 260k+ words blind. Run:

```bash
python3 eidolon.py overview          # map of the paper in seconds
python3 eidolon.py section 1B.36     # full text of a section
python3 eidolon.py search governor   # sections mentioning a term, ranked
python3 eidolon.py neighbors 1B.36   # what it links to / is linked from
python3 eidolon.py refs 1B.36        # references cited
python3 eidolon.py path 1A 1B.36     # how two sections connect
python3 eidolon.py json              # machine-readable graph index
```

The graph is an index, never a replacement: every command can print the full original section text.
