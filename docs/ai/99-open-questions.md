# Open Questions

Last updated: 2026-12-09
Status: Draft (first version; only the visualisation tooling is listed so far)

## Purpose

Cross-topic **design questions whose answer has not been established**. This is not a general TODO list. When a question is decided, move the decision to the relevant topic file and remove or mark the question here.

Nothing in this file is a decision. Do not resolve an open question because a plausible answer exists.

---

## Visualisation tooling

The detailed wording, status and context are in `20-visualisation-code.md` (Open Questions, and Observations from the Data Checks). This table only gives visibility.

| ID | Question | Topic |
|---|---|---|
| VIS-100 | Should cluster dependencies stay as `X.*` rows in the data, or be replaced by an explicit notation in the dependency cells? | 20 |
| VIS-101 | Is a quantifier other than "any one" needed for a dependency on a cluster (for example "two of four")? | 20 |
| VIS-102 | Should hidden nodes keep the full footprint of their cluster box in `--dim none` views? (being tested) | 20 |
| VIS-103 | Should the representative node used for the simple view's cluster arrows follow a better rule than "first member"? | 20 |
| VIS-104 | Should data errors stop a normal run, instead of only being reported by `--check`? | 20 |
| VIS-105 | The exact module activation procedure (MOD-006) affects how module state would be represented in the tooling. | 20, 10 |
| VIS-122 | Are the Obsidian vault layout, the `--obsidian` flag name, the file name format, export-owned folders with removal of stale notes, and the extra frontmatter and index note acceptable? (chosen during implementation) | 20 |
| VIS-123 | Should Obsidian notes mention which module a group's alternatives belong to, or mark groups that become obsolete without a module (VIS-042)? | 20 |

## Data observations (Tech List v8.8, 2026-11-09)

These are findings from the data checks, for the designer to judge. They may have changed with later Tech List versions; check with `python src/tech_tree.py --check`.

| Observation | Topic |
|---|---|
| `N.2.05` has a tier-2 Tech_ID but is in tier 5. | 02 |
| The Energy, Intelligence and Manufacturing research centres have no tier gate, while the Air, Land and Naval centres are gated by their tier-2 cluster. | 05 |
| The rule "a research centre gates tier 4" is a cluster gate for Air, Land, Naval and Intelligence, and direct dependencies on some technologies for Energy and Manufacturing. | 05 |
| Ten technologies of tier 2 or higher have no prerequisite (`E.2.02`, `E.2.04`, `E.3.01`, `E.3.02`, `E.4.05`, `I.3.01`, `M.2.05`, `M.2.06`, `M.3.01`, `M.4.06`). Some may be intentional. | 02 |

## Domains and research facilities (Issue #9)

| ID | Question | Topic |
|---|---|---|
| RULE-360 | Is RT from a Research Institute (`RINSTITUTE`) bound to the facility's paths? If so, which field holds the bound paths (RULE-038 defines Path as analytical), and can bound RT carry over? | 01, 03 |
| RULE-082 | What happens to research eligibility when an `RCENTRE` is captured, and to RT generation when an `RINSTITUTE` is captured? | 05 |
| — | Per-node audit of every technology against the Domains sheet definitions (inclusion/exclusion criteria, tie-breaker for interdisciplinary technologies). | 03 |

## Other topics

Open questions of the research system, resources, facilities, modules and TripleA have not been collected here yet.
