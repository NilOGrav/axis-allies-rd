# AI Handover

Last updated: 2026-12-09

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

## Where the last session stopped (2026-12-08 / 2026-12-09)

### Repository state

- The repository HEAD seen by the last session was `b1b0cdb` ("Tech list ready", 2026-12-05): the tooling in `src/` and 97 tests, all passing, **without** the Obsidian export.
- The owner applied the delivered changes to a local repository and tested the Obsidian export: it works. The local changes (code, tests, `src/README.md`, the updated `docs/ai/20-visualisation-code.md`, `docs/ai/README.md`, the new `docs/ai/99-open-questions.md`) were **not yet pushed** when this handover was written.
- If `src/rdtree/export_obsidian.py` is absent from the remote repository, the push has not happened yet. Check before assuming it exists.

### Work delivered in the last session (Current design, implemented and tested, awaiting the owner's review)

**Obsidian vault export**, switched on with `python src/tech_tree.py --obsidian`:

- New `src/rdtree/export_obsidian.py`; new `data.requirement_groups(graph)`, which states what each technology requires as AND groups of OR alternatives, derived from the canonical graph; new config keys `paths.obsidian_dir` and the `[obsidian]` section (`entities_folder`, `index_folder`) in `tech_tree.toml` and `tests/fixtures/test.toml`; new `tests/test_obsidian.py`; updated `src/README.md`.
- Result on the Tech List of 2026-12-05: 175 notes (every row except the 30 cluster rows) plus 5 index notes and a vault README.
- Dependencies in a note: each DepGroup is a requirement group (AND); `|` inside a group is "any one" (OR); a dependency on a cluster is an "any one" group of its real members; a dependency of a cluster is repeated in every member. Links point to prerequisites only.
- Verification: 148 tests pass (97 existing, 51 new); 8 CLI scenarios produce byte-identical files before and after the change; on the real data the prerequisite links equal the pairs expanded from the graph edges; 12 deliberately introduced bugs were all caught.
- The owner ran the export and reports that it works. The AI session itself only checked the structure (links, YAML parsed with PyYAML, which is optional) and never opened the vault in Obsidian. The owner's review of the design points below is still outstanding.

Permanent knowledge of this work lives in `docs/ai/20-visualisation-code.md` (VIS-110 to VIS-123) and `src/README.md`.

### Established vs. chosen during implementation

- **Established (stated in the task):** a separate module with its own flag; the canonical graph is reused and no second database exists; no Obsidian formatting in the graph; no Graphviz or external Python dependency; `--check` writes no vault; cluster rows get no note or link; AND between groups, OR inside a group, a cluster dependency is an OR over its members.
- **Current design, chosen without the owner's explicit decision (VIS-122, Open):** the `--obsidian` flag name; the vault layout (`Technologies/`, `Index/`, `README.md`); the file name `<Tech_ID> <name>.md` with a colon turned into " -"; links to prerequisites only; the export owning its two folders and removing stale `.md` files there; the extras `aliases`, `tags`, structured `dependencies` entries and a `Tiers` index note; a duplicate Tech_ID giving a warning with the later row winning.
- **Open:** VIS-123 (should notes show module-dependent or obsolete groups, VIS-042?). The older open items VIS-100 to VIS-105 remain open.

### Documentation clean-up (done by the owner)

The inconsistencies found in `docs/ai/` (references to a missing `99-open-questions.md`, topic-table names that differ from the real file names, a stale file structure in the old handover) were fixed in `docs/ai/README.md`. `docs/ai/99-open-questions.md` now exists as a first draft; the Open Questions table of `20-visualisation-code.md` remains the detailed source for the tooling questions.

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

- The owner tests the Obsidian export, then decides on VIS-122 and VIS-123; the code is then merged and pushed.
- Fill `99-open-questions.md` with the open design questions of the other topics; it currently only lists the tooling questions.
- Exploration items in `20-visualisation-code.md`: blueprint-style technology cards, an interactive website, a TripleA module, a JSON export of the canonical graph (VIS-090 to VIS-094). None of them is a requirement yet.

---

## Handover maintenance

Keep this file short. When information here becomes permanent project knowledge, move it to the appropriate topic file and remove the duplicate.

> **Permanent topic files remember the project.
> `HANDOVER.md` remembers where the last session left off.
> The authoritative CSVs define the current rules and technology data.**
