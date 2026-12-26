# AI Handover

Last updated: 2026-12-25

## Purpose

This file provides the **current session handover** for the next AI working on the Axis & Allies R&D project.

It is intentionally temporary and must not become a second source of truth for the project's rules or technology data.

For the permanent AI-memory structure, read:

- `docs/ai/README.md`
- the relevant numbered topic file(s)

---

## Project

**Axis & Allies 1940 Global R&D / Technology Tree**: a modular R&D system for Axis & Allies 1940 (Global 1940 and the Halifax variant), with research mechanics, technology trees, paths, domains, Research Centres and facilities, resources, optional modules (Oil, Nuclear, Zombies), visualisation tooling and an eventual TripleA implementation.

---

## Source of truth

The **CSV files in `data/research/` are authoritative** for the current rules, design principles and technology definitions. The Tech List CSV drives all tooling.

Do not reconstruct rules or technology data from this handover or from AI memory when the CSV contains them. Do not copy detailed rules, costs, prerequisites or technology definitions into this file.

---

## Where the last session stopped (2026-12-24, Issue #9)

### Decisions recorded (owner, 2026-12-22 to 2026-12-24)

Recorded in `03-domain-design.md`, `01-research-system.md`, `05-facilities.md`; rules RULE-037, -044, -055, -063, -082, -358 to -361 in the Rules sheet.

- Domain definitions live in the Domains sheet. Energy keeps its nodes; its definition now includes applied physics.
- Research facilities split into `RCENTRE` (gatekeeper) and `RINSTITUTE` (RT generator).
- Occultism wholly in Programs (`R.4.GO` became `P.5.G1`). `P.9.NU` removed; its dependencies moved to `P.8.NU`.

### Work delivered (branch `claude/project-thread-6xesof`, awaiting review)

- Tooling reads the Domains sheet (`paths.domains`), with checks `domain_sheet`, `unknown_domain`, `unused_domain`, and descriptions in the Obsidian `Domains` note.
- Node height in rows is configurable per category (`[node_views.*].rows`), replacing the hardcoded RCENTRE height; `RINSTITUTE` is drawn as a double-bordered oval.
- Output is byte-identical to before apart from the RINSTITUTE nodes. 171 tests.

### Decisions recorded 2026-12-25 (owner), waiting for the ODS update

Recorded in `01-research-system.md`, `03-domain-design.md`, `05-facilities.md`.

- Three oil technologies move from Manufacturing to Energy.
- Research Institutes require two tier 4 technologies in their field (exceptions: University, Pythagoras, Atomic Conflict), and are one-offs.
- The Vril exchange (`P.5.G1`) becomes one-way: once per turn, 1 Vril to 3 IPC or 1 RT.
- Still open: the empty Research Centre gates and the possible `A.1.04` / `A.4.05` swap (`99-open-questions.md`).

### Known data issues (for the owner to fix in the ODS)

- The decisions of 2026-12-25 above are not in the CSVs yet.
- `DP-041`, `DP-059` and `DP-060` predate the `RCENTRE` / `RINSTITUTE` split.

---

## Working procedure for the next AI

Before making a substantive project change:

1. Read `docs/ai/README.md`.
2. Identify the relevant topic and read its file(s); for tooling these are `20-visualisation-code.md` and `21-graphviz-svg.md`.
3. Check the authoritative CSV data.
4. For code, read `src/README.md` and run `python -m unittest discover -s tests` before and after a change.
5. Distinguish established decisions, current design, proposals and open questions.
6. Make the requested change.
7. Update the relevant permanent topic file if the project state materially changed.
8. Update this `HANDOVER.md` if the change matters for the next session.

---

## Next intended work

No work is fixed; continue from the owner's latest request. Pending items, in no priority order:

- Issue #9: once the owner has updated the ODS and exported the CSVs, run `--check` and compare the data with the decisions of 2026-12-25.
- VIS-122 and VIS-123 (Obsidian export choices) are still open.
- Fill `99-open-questions.md` with the open design questions of the other topics; it currently only lists the tooling questions.
- Exploration items in `20-visualisation-code.md`: blueprint-style technology cards, an interactive website, a TripleA module, a JSON export of the canonical graph (VIS-090 to VIS-094). None of them is a requirement yet.

---

## Handover maintenance

Keep this file short. When information here becomes permanent project knowledge, move it to the appropriate topic file and remove the duplicate.

> **Permanent topic files remember the project.
> `HANDOVER.md` remembers where the last session left off.
> The authoritative CSVs define the current rules and technology data.**
