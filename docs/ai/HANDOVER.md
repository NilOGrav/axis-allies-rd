# AI Handover

Last updated: 2027-01-01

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

## Where the last session stopped (2026-12-31, Issue #9)

### Decisions recorded (owner, 2026-12-22 to 2026-12-24)

Recorded in `03-domain-design.md`, `01-research-system.md`, `05-facilities.md`; rules RULE-037, -044, -055, -063, -082, -358 to -361 in the Rules sheet.

- Domain definitions live in the Domains sheet. Energy keeps its nodes; its definition now includes applied physics.
- Research facilities split into `RCENTRE` (gatekeeper) and `RINSTITUTE` (RT generator).
- Occultism wholly in Programs (`R.4.GO` became `P.5.G1`). `P.9.NU` removed; its dependencies moved to `P.8.NU`.

### Work delivered (branch `claude/project-thread-6xesof`, awaiting review)

- Tooling reads the Domains sheet (`paths.domains`), with checks `domain_sheet`, `unknown_domain`, `unused_domain`, and descriptions in the Obsidian `Domains` note.
- Node height in rows is configurable per category (`[node_views.*].rows`), replacing the hardcoded RCENTRE height; `RINSTITUTE` is drawn as a double-bordered oval.
- Output is byte-identical to before apart from the RINSTITUTE nodes. 171 tests.

### Decisions of 2026-12-25 to 2026-12-30 (owner), in the CSVs since 2026-12-31 (ODS v9.4)

Recorded in `01-research-system.md`, `03-domain-design.md`, `05-facilities.md`.

- Three oil technologies moved from Manufacturing to Energy.
- Research Institutes require two tier 4 technologies in their field (exceptions: University, Pythagoras, Atomic Conflict).
- Research Centres and Institutes are unique research facilities: 1 RT + 2 RT, capital only, no captor benefit (RULE-362 to RULE-368, RULE-082).
- Halifax deviation: Sydney is the Commonwealth's capital (RULE-310, RULE-311).
- All Research Centre gates are filled, and the swapped IDs `A.1.04` and `A.4.05` are corrected.

### Objects sheet (owner decisions 2026-12-31 and 2027-01-01, in the CSVs since ODS v9.6)

- The Objects sheet is complete: base game descriptions added, conflicts with the Tech List resolved.
- Facility damage rule: RULE-062 and RULE-075 (see `05-facilities.md`).
- The Tech List no longer has a `Unit_ID` column. The Technology Effects sheet will link technologies to objects by object ID; the old column is in git (ODS v9.4).
- Rule wording stays as close as possible to the original games; `NOTICE` names the source games.

### Known data issues (for the owner to fix in the ODS)

- `L.2.04`: "very unit" should be "every unit".
- `DP-022` and `DP-023` describe RT as used for research attempts only (see RULE-001).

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

- Issue #9: the domain audit and the institute placement are done; the issue can be closed when the owner agrees.
- Next steps named by the owner: capabilities with variables (an intensive review), then the technology effects list; publish the tree for feedback.
- VIS-122 and VIS-123 (Obsidian export choices) are still open.
- Fill `99-open-questions.md` with the open design questions of the other topics; it currently only lists the tooling questions.
- Exploration items in `20-visualisation-code.md`: blueprint-style technology cards, an interactive website, a TripleA module, a JSON export of the canonical graph (VIS-090 to VIS-094). None of them is a requirement yet.

---

## Handover maintenance

Keep this file short. When information here becomes permanent project knowledge, move it to the appropriate topic file and remove the duplicate.

> **Permanent topic files remember the project.
> `HANDOVER.md` remembers where the last session left off.
> The authoritative CSVs define the current rules and technology data.**
