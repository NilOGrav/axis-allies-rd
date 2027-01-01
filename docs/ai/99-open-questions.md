# Open Questions

Last updated: 2027-01-01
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

## Data observations (Tech List v9.6, 2027-01-01)

These are findings from the data checks, for the designer to judge. They may have changed with later Tech List versions; check with `python src/tech_tree.py --check`.

| Observation | Topic |
|---|---|
| Three technologies of tier 3 or higher have no prerequisite (`E.3.02`, `M.5.06`, `N.6.06`). Some may be intentional. | 02 |

## Domains, facilities and objects

| ID | Question | Topic |
|---|---|---|
| — | Does `FAC-RADAR` stay a facility, or is radar only the AAA upgrade of `E.1.01`? | 05 |
| — | Which technology, if any, unlocks the Uranium Mine? | 05 |
| — | Should the number of land mines and sea mines that can be placed per turn be limited? | 05 |
| — | A tie-breaker for interdisciplinary technologies (proposed in 03, not decided). | 03 |

## Other topics

Open questions of the research system, resources, facilities, modules and TripleA have not been collected here yet.
