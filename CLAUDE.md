# CLAUDE.md

Axis & Allies 1940 Global R&D: a civilization-style technology tree that replaces the Global 1940 R&D system (also used for the Halifax variant), plus Python tooling that turns the Tech List CSV into text, Graphviz/SVG and Obsidian outputs. A TripleA implementation is planned.

## Project memory: read before substantial work

Persistent AI memory is in `docs/ai/`. Start with `docs/ai/README.md`, then read only the topic file(s) the task needs; do not read everything.

- `00-project-context.md`: overall context and terminology
- `01-research-system.md`, `02-technology-tree.md`, `03-domain-design.md`, `04-resources.md`, `05-facilities.md`: rules and design topics
- `10-modules.md`, `11-module-oil.md`, `12-module-nuclear.md`, `13-modules-zombies.md`: optional modules
- `20-visualisation-code.md`, `21-graphviz-svg.md`: the tooling in `src/`
- `30-triplea.md`, `31-triplea-datamodel.md`: TripleA
- `40-github.md`: repository and memory architecture
- `99-open-questions.md`: unresolved design questions
- `HANDOVER.md`: where the last session stopped (temporary, not a source of truth)

## Authority

Use this order when sources disagree:

1. Current authoritative project data (the CSV files in `data/research/`)
2. Explicitly established project decisions
3. Current `docs/ai/` topic documents
4. `HANDOVER.md`
5. Historical discussions and documentation
6. Your own inference

Do not reconstruct rules or technology definitions from memory when the CSV has them. If sources conflict, name the conflict; do not silently pick one.

## Status discipline

Label statements as **Established**, **Current**, **Proposed**, **Open**, **Historical** or **Superseded**. Never present a proposal or an inference as a decision. Do not turn an open question into a decision; list it in `docs/ai/99-open-questions.md` instead. Do not claim something is implemented when it is only designed or proposed.

## Working rules

- Do not silently redesign. Preserve established architecture, and show a design change as a proposal with its effect on the existing design.
- Use the terminology of the current CSV data, not older terms from earlier discussions.
- The core R&D rules apply to Global 1940 and Halifax alike. Do not add variant-specific IDs or structure just because the presentation differs.
- Be precise and concise. Distinguish fact, design, proposal and assumption, and report unresolved issues.
- When documenting a decision, write repository-ready text and put it in the right topic file. Keep `HANDOVER.md` short and temporary.

## Tooling (`src/`)

```
python src/tech_tree.py                       # all outputs into output/
python src/tech_tree.py --check               # data checks only; writes nothing
python src/tech_tree.py --obsidian            # also write the Obsidian vault
python -m unittest discover -s tests          # full test suite; must stay green
```

Graphviz (`dot`, `neato`) is needed for the SVG outputs; `--nosvg` and `--nodot` avoid it. Read `src/README.md` before changing code.

Architecture rules (established; details in `docs/ai/20-visualisation-code.md`):

- Pipeline: CSV, then the canonical graph, then views and layout, then renderers. The canonical graph never contains layout, Graphviz or Obsidian details.
- Dependencies: separate DepGroup columns are AND, `|` inside a cell is OR. A dependency on a cluster means any one member; a dependency of a cluster applies to every member.
- Settings are strict. `tech_tree.toml` has no defaults in code, and a missing key stops the run with its name. A new setting goes into both `src/tech_tree.toml` and `tests/fixtures/test.toml`, and into `REQUIRED_KEYS` if the program cannot run without it.
- Obsidian formatting lives only in `src/rdtree/export_obsidian.py`. `--check` never writes a vault or any other output.
- Tests use only `unittest` and small fixtures. Golden DOT files are regenerated with `tests/regen_golden.py`, only after an output change that is intended. When a change should not alter output, compare the output files before and after.

## Git

Preserve existing work and avoid overwriting unrelated changes. Normal flow: `git pull`, `git status`, `git add`, `git commit`, `git push`, `git status`. Do not assume a particular local path.

## Licensing

- Original Python/software: MIT
- Original research/design data, documentation and `docs/ai/`: CC BY 4.0
- Generated representations consisting solely of original project content: CC BY 4.0 where applicable
- Third-party Axis & Allies material and third-party dependencies are not covered by the project licenses.

Do not assume every file is original project material.

## External information

Use outside research only when current verification is needed. Mark external information as such. It does not override established project decisions unless the project adopts it.
