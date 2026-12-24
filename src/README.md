# R&D tech tree tools

Generates views of the Axis & Allies 1940 Global R&D technology tree from
the Tech List CSV: a text listing, a Graphviz overview ("simple" view) and
a fixed-grid view ("grid" view) with filters for modules, domains, paths
and prerequisite chains.

The CSV defines the tree. `tech_tree.toml` defines how it looks. The
program has no built-in defaults: everything about presentation and file
locations is in the config file.

## Requirements

- Python 3.11 or newer (the config file is read with `tomllib`)
- Graphviz with `dot` and `neato` on the PATH
- No Python packages to install

## Quick start

From anywhere:

```
python src/tech_tree.py
```

reads the Tech List named in `tech_tree.toml` and writes everything to
`output/` in the repository root. More examples:

```
python src/tech_tree.py --file other_list.csv
python src/tech_tree.py --view domain --filter Energy --dim fade
python src/tech_tree.py --view module --filter NUCLEAR --dim none
python src/tech_tree.py --view chain  --filter P.8.NU
python src/tech_tree.py --view path   --filter FIGHTER --dim grey
python src/tech_tree.py --hide-domain Programs --nosimple
python src/tech_tree.py --obsidian                      # also write the Obsidian vault
python src/tech_tree.py --obsidian --notxt --nodot --nosvg   # only the vault
```

## Command line options

| Option | Meaning |
|---|---|
| `--file CSV` | Tech List to read for this run. Default: `paths.tech_list` in the config. Relative to the current directory. |
| `--config FILE` | Config file. Default: `tech_tree.toml` next to `tech_tree.py`. |
| `--check` | Only check the Tech List for mistakes and print a report; nothing is written. Exit status 1 if there are errors. See "Checking the data". |
| `--strict` | With `--check`: warnings also give exit status 1. |
| `--view {full,module,domain,path,chain}` | Which nodes to highlight in the grid view. Default `full`. |
| `--filter VALUE` | The module name, domain name, path name, or node id (for `chain`) to highlight. |
| `--dim {grey,fade,none}` | What happens to everything else: flat grey, faded domain colour, or removed. Default `grey`. |
| `--hide-domain NAME` | Leave a domain out of every output. May be repeated. |
| `--notxt` / `--nosimple` / `--nogrd` | Skip the text file / simple view / grid view. |
| `--obsidian` | Also export the Tech List as an Obsidian vault (see "Obsidian vault"). Always the full tree: `--view`, `--dim` and `--hide-domain` do not affect it. `--check` never writes anything, with or without `--obsidian`. |
| `--nodot` | Do not keep DOT files (Graphviz still gets a temporary one). |
| `--nosvg` | Stop after writing DOT files. With both `--nodot` and `--nosvg`, nothing is written. |

The simple view always shows the full tree; `--view`, `--filter` and
`--dim` only affect the grid view. A filtered grid view gets a suffix in
its file name, e.g. `tech_tree_grid_chain_p_9_nu.svg`; the simple view
files never do.

## Output

| File | Content |
|---|---|
| `txt_dir/tech_tree.txt` | The resolved layout as text (also printed). |
| `dot_dir/tech_tree_simple.dot`, `svg_dir/tech_tree_simple.svg` | Graphviz overview with clusters as boxes. |
| `dot_dir/tech_tree_grid[_view_value].dot`, `svg_dir/tech_tree_grid[_view_value].svg` | The grid view. |

The directories come from the config and are created when missing. You
probably want `output/` in `.gitignore`.

With `--obsidian` the vault is written to `paths.obsidian_dir` as well
(next section).

## Obsidian vault

`python src/tech_tree.py --obsidian` writes one Markdown note per
technology, ready to open as an Obsidian vault. It uses the same
canonical graph as every other output (no second reading of the CSV
dependencies) and needs neither Graphviz nor extra Python packages.

```
output/obsidian/
  README.md                       what the notes mean
  Technologies/                   one note per Tech List row, except cluster rows
    A.2.01 Defensive Turrets.md
  Index/                          generated overviews
    All Technologies.md  Domains.md  Tiers.md  Modules.md  Paths.md
```

The vault location is `paths.obsidian_dir`; the two folder names are
`[obsidian] entities_folder` and `index_folder`. Both folders belong to
the export: a `.md` file in them that the run did not write is removed.
Nothing else in the vault (such as `.obsidian/`) is touched, and a
second run with unchanged data rewrites no file.

**A note** has YAML frontmatter (`tech_id`, `aliases`, `tags`,
`domain_code`, `tier`, `domain`, `name`, `type`, `module`, `category`,
`path` and `unit_id` as lists, `dependencies`) and the sections
Description, Flavour text, Dependencies and Remarks; empty sections are
left out. File names are `<Tech_ID> <name>.md` (a colon becomes " -",
characters that are not allowed in file names or that have a meaning in
links are replaced by a space, names are cut at 200 bytes without ever
cutting the ID), so links stay valid when a description changes.

**How dependencies are written.** Links point from a technology to what
it *requires*; there are no "required by" links (use Obsidian's
backlinks pane).

| In the Tech List | In the note |
|---|---|
| Each `DepGroup` column | One *requirement group*; all groups are required (AND). |
| `A\|B` inside a column | One group *any one* with `A` and `B` as alternatives (OR). |
| `(A.1.01\|A.1.02)` and `E.2.01` | Group 1 — any one: A.1.01, A.1.02; group 2 — required: E.2.01. |
| A dependency on a cluster row (`X.A.01`) | One *any one* group listing the real members, with an italic line naming the cluster. No note or link exists for the cluster row itself. |
| A dependency *of* a cluster row (it gates every member) | The same group in every member's note, after the member's own groups, marked as a dependency of the whole cluster. |

The frontmatter repeats this as data: each entry of `dependencies` has
`group`, `mode` (`"any one"` or `"required"`), `alternatives` and, for
cluster-derived groups, `via`.

Obsidian's graph view draws every link alike, so it cannot show AND
versus OR, and the index notes link to every technology and so act as
hubs. Exclude the `Index` folder in the graph filter to see only the
technologies.

## Configuration: `tech_tree.toml`

Every setting is required; a missing one is reported by name at start-up.

| Section | What it controls |
|---|---|
| `[paths]` | `root` (relative to the config file), then `tech_list`, `domains` (the Domains sheet), `txt_dir`, `svg_dir`, `dot_dir`, `obsidian_dir` (relative to `root`). |
| `[obsidian]` | `entities_folder` and `index_folder`: plain folder names inside the vault, different from each other. |
| `[layout]` | `row_offset` (free rows between clusters), `late_tiers_from` (tiers from here on are centred on their domain). |
| `[[domains]]` | One entry per domain: `name` and `color`. **The order of the entries is the vertical order of the domain bands.** |
| `[colors]` | Default colour for unknown domains, how much darker cluster boxes are than nodes, colours cycled through for OR groups. |
| `[dim.grey]`, `[dim.fade]` | How non-highlighted nodes, edges and cluster boxes look in a filtered view. |
| `[dot_view]` | Graphviz graph and node attributes. Width, height, `nodesep` and `ranksep` also set the grid spacing. |
| `[edge_views.*]` | `AND` (solid), `OR` (dashed, coloured per group), `ANY` (edge leaving a whole cluster). |
| `[node_views.*]` | Node style per `Category`; `DEFAULT` is used for any category without its own entry. Each drawn style has `rows`: the node's height in grid rows (whole number, 1 = normal). A node of X rows is `X * height + (X - 1) * nodesep` high, so it lines up with X stacked normal nodes. The other keys go to Graphviz as they are. |
| `[cluster_view]` | Style, colour, margin of the cluster boxes. |
| `[postprocess]` | Which tiers are drawn as full domain bands (`band_tiers_from` / `band_tiers_to`) and the box corner radius. |
| `[check]` | The level of every data check: `"error"`, `"warning"` or `"off"`. |

The data decides which domains exist: the Domains sheet lists the valid
ones, the Tech List says which technologies belong to them. The config
only gives order and colour. A domain in the CSV but not in the config is
placed at the bottom with the default colour; a configured domain that is
not in the CSV is ignored. Both give a warning.

## The Domains sheet

`paths.domains`, comma-separated like the Tech List, with the columns
`Domain_code`, `Domain` and `Description`: one row per domain. It is the
list of valid domains. `--check` reports a Tech List row whose
`Domain_code` and `Domain` pair is not in the sheet (`unknown_domain`), a
sheet domain that no technology uses (`unused_domain`), and an empty field
or a duplicate code or name in the sheet (`domain_sheet`). A normal run
only warns about a domain without a description. The descriptions are
shown in the Obsidian `Domains` index note. `--file` replaces only the
Tech List, not the Domains sheet.

## The Tech List CSV

Comma-separated, UTF-8 (a byte-order mark is accepted), text cells quoted
where they contain commas. Required columns: `Tech_ID`, `Name`,
`Domain_code`, `Domain`, `Tier`, `Module`, `Category`, `Path`,
`DepGroup1` to `DepGroup4`. Other columns are ignored by these tools.
Completely empty rows are skipped.

**Dependencies.** Each `DepGroup` cell is one group. Groups are combined
with AND. Inside a group, `|` separates alternatives (OR):

```
DepGroup1: A.1.01|A.1.02      DepGroup2: E.2.01      ->  (A.1.01 OR A.1.02) AND E.2.01
```

**Clusters.** A cluster is all technologies of one domain in one tier. A
row with `Category` = `CLUSTER` (id `X.<code>.<tier>`) stands for that
cluster in a dependency:

- A technology that depends on a cluster needs **any one** of its members
  (the same as an OR over all of them). The grid view draws this as a
  dashed arrow leaving the cluster's box.
- A cluster that depends on something means **every** member needs it. The
  grid view draws one solid arrow into the cluster's box instead of one per
  member.

**Categories** with their own style: `KEYSTONE`, `RCENTRE` (Research
Centre, the gatekeeper; two grid rows), `RINSTITUTE` (Research Institute,
the RT generator; an oval with a double border, one row), `RESOURCE`,
`CLUSTER` (never drawn). Any other value uses `DEFAULT`. The number of
rows comes from `rows` in `[node_views.*]`.

**Path** is a comma-separated list; a technology can be on several paths.

**Optional modules.** `Module` is `CORE` or an optional module (NUCLEAR,
OIL, ...). Playing without a module removes its technologies. A technology
that stays and depended on them is not blocked: a dependency group made
only of removed technologies becomes obsolete (it is dropped), and a group
with some alternatives left needs one of those. `--check` tries every
combination of switched-off modules.

## Checking the data

```
python src/tech_tree.py --check            # exit status 1 on errors
python src/tech_tree.py --check --strict   # ... and on warnings
python src/tech_tree.py --check --file other_list.csv
```

The checks work on the CSV rows themselves, before any graph is built, so
they also report the mistakes that would make building the graph fail.
Dependencies are read with the same meaning as in the views: a technology
that depends on a cluster needs any one of its members, a gate listed on a
cluster row applies to every member.

**How to judge the levels.** Rate a finding by its consequence for the
rules, not by how unusual it looks:

- **error**: the tree as written is broken or breaks a design rule. A
  technology can never become eligible, the data cannot be read
  unambiguously, or core R&D needs an optional module.
- **warning**: probably unintended, but the rules still work.
- **off**: observations that are normal in this tree.

The level of each check is set in `[check]` in `tech_tree.toml`; the
defaults below are a starting point.

| Check | Default | Finds |
|---|---|---|
| `duplicate_id` | error | The same `Tech_ID` twice. The later row silently replaces the earlier one. |
| `missing_field` | error | Empty `Tech_ID`, `Domain`, `Domain_code` or `Tier`, or a `Tier` that is not a whole number. |
| `unknown_reference` | error | A dependency naming something that does not exist, or a cluster row without technologies. |
| `unresearchable` | error | A technology that can never become eligible: a cycle, or a prerequisite that cannot be met. Computed with AND, OR and cluster meaning. |
| `module_combination_blocked` | error | A technology that cannot be researched when some optional modules are switched off (every combination is tried). See "Optional modules" below. |
| `module_loses_prerequisites` | warning | A technology whose every dependency group becomes obsolete when modules are switched off, so it is left without any prerequisite. |
| `redundant_dependency` | warning | A dependency group already implied by another group of the same technology (for example `(A\|B\|C)` next to `A`), or the same entry twice. A cluster-wide gate is never reported. |
| `tier_higher` | warning | A prerequisite that is only available from a later tier. |
| `tier_same` | warning | A prerequisite that is only available from the same tier. |
| `no_prerequisites` | warning | A tier 2 or higher technology without any prerequisite (its own or from a cluster gate). |
| `unknown_category` | warning | A `Category` with no entry in `[node_views]`; it would be drawn with `DEFAULT` (e.g. `RCENTER` for `RCENTRE`). |
| `id_mismatch` | warning | A `Tech_ID` that disagrees with `Domain_code` or `Tier`, or one `Domain_code` used by several domains. |
| `domain_config` | warning | Domains in the CSV and in `[[domains]]` that do not match. |
| `domain_sheet` | error | An empty field, or the same `Domain_code` or `Domain` twice, in the Domains sheet. |
| `unknown_domain` | error | A Tech List row whose `Domain_code` is not in the Domains sheet, or whose `Domain` differs from the sheet's name for that code. |
| `unused_domain` | warning | A domain in the Domains sheet that no technology uses. |
| `missing_name` / `missing_description` | warning | Empty `Name` / `Description`. |
| `unused_cluster_row` | off | A cluster row that nothing depends on and that has no dependencies itself. These are placeholders for future tiers. |

## Reading the grid view

- Columns are tiers, left to right. Rows are grouped in one band per
  domain, in the configured order.
- Each cluster has a background box. Boxes in tiers `band_tiers_from` to
  `band_tiers_to` are as tall as the largest cluster of their domain, so
  the bands line up. Other tiers (the starting tier and the programme
  tiers) wrap their own nodes; large programme clusters are centred on
  their domain.
- Solid arrow between nodes: AND. Dashed coloured arrows: one OR group.
  Dashed black arrow leaving a box: any one technology in that cluster.
  Solid arrow entering a box: every technology in that cluster needs it.
- In a filtered view, clusters with nothing highlighted are dimmed like
  their nodes. With `--dim none` removed nodes keep their place in the
  grid, so all views stay comparable.

## Architecture

```
tech_tree.toml                              Tech List (CSV)
HOW it is shown                             WHAT exists
settings.py                                 data.load_data()
     |                                           |
     |                                           v
     |                                     build_graph()
     |                                           |
     |                                           v
     |              +------------------------------------------------+
     |              |                CANONICAL GRAPH                 |
     |              |                                                |
     |              |  What technologies exist, how are they         |
     |              |  related? A dependency endpoint is a node or   |
     |              |  a whole cluster (= any one of its members).   |
     |              +-----------------------+------------------------+
     |                                      |
     |                       +--------------+--------------+
     |                       v                             v
     +---- styling ---->  apply_view()            resolve_layout()
     |                                                     |
     |                                                     v
     |              +------------------------------------------------+
     +--- layout -->|                  VIRTUAL GRID                  |
     |              |                                                |
     |              |  Where should each technology be?              |
     |              |  column (tier) / row                           |
     |              |                                                |
     |              |      *** KNOWS NOTHING ABOUT GRAPHVIZ ***      |
     |              +-----------------------+------------------------+
     |                                      |
     |                          ============+============
     |                          RENDERER ENTRY POINTS
     |                          ============+============
     |                                      |
     |   render_text()
     |       terminal + txt_dir/tech_tree.txt
     |
     |   render_simple_svg()                    always the full tree
     |       Graphviz dot lays the tree out, clusters are subgraphs
     |       -> dot_dir + svg_dir
     |
     |   render_grid_svg()                      honours --view / --dim
     |       view filter (highlight, dim or hide)
     |       build_cluster_boxes()   one box per domain/tier cluster
     |       build_neato_model()     nodes pinned to the grid; an edge
     |                               into / out of a cluster attaches
     |                               to its box edge
     |       neato -n                positions fixed, edges routed
     |       SVG post-processing     boxes behind the nodes, canvas
     |                               widened to keep the padding
     |       -> dot_dir + svg_dir
     |
     |   export_vault()                         only with --obsidian
     |       reads the canonical graph before any view or layout;
     |       always the full tree; one Markdown note per technology
     |       -> paths.obsidian_dir
     |
     +--- paths (txt_dir, dot_dir, svg_dir, obsidian_dir, tech_list, domains) <--- config
```

The canonical graph never contains layout or Graphviz details; renderers
translate it. Edges keep their endpoints as sets of real technologies
(`members`), so analyses such as the chain view work on the meaning of a
dependency, not on how it is drawn.

## Using it as a library

Importing the package does nothing; call `settings.load` first.

```python
import sys; sys.path.insert(0, "src")
from rdtree import settings, data, views, layout

settings.load("src/tech_tree.toml")
graph = data.build_graph(data.load_data(settings.paths["tech_list"]))
graph = views.apply_view(graph)
placed = layout.resolve_layout(graph, settings.layout)["nodes"]
# graph["nodes"], graph["edges"], graph["domains"] ... placed[id] -> column/row
```

Settings are loaded into module attributes, so one process uses one
config at a time.

## Tests

```
python -m unittest discover -s tests          # from the repository root
python -m unittest tests.test_check -v        # one module
```

Only the standard library is needed (pytest runs them too). The tests use
a small fixture tree (`tests/fixtures/mini.csv`, with its Domains sheet
`tests/fixtures/domains.csv`) and a **frozen copy** of
the config (`tests/fixtures/test.toml`), so tuning the real config does not
break tests of the code. The real config is only tested for being valid.

| Module | Covers |
|---|---|
| `test_settings` | Strict config: every missing or invalid setting is reported by name; path resolution. |
| `test_data` | CSV and Domains sheet loading and its hints; cluster endpoints and their members; the chain view. |
| `test_layout` | Every technology placed once, bands, research centres, node heights from `rows`, centred programme tiers. |
| `test_check` | Every data check, including the cases that must *not* be reported. |
| `test_render` | Golden DOT files (exact); cluster boxes, arrow anchors, dimming and canvas in the finished SVG. Needs Graphviz, skipped without. |
| `test_obsidian` | The vault export: AND / OR / cluster representation, note content, file names and links (no dangling links), YAML (also parsed with PyYAML when installed, else skipped), index notes, idempotence and stale files, the real Tech List (link pairs equal the graph), settings and `--obsidian` on the command line. |
| `test_cli` | `main()` end to end: output folders and suffixes, `--file`, `--nodot`/`--nosvg`, `--hide-domain`, `--check`. |

Two tests also look at the real Tech List when it is present: the layout
invariants, and "no duplicate ids, missing fields, unknown references or
unresearchable technologies". Design questions such as module independence
are for you to judge, so they are not tests.

The DOT files are written by this program, not by Graphviz, so the golden
files in `tests/golden/` do not depend on your Graphviz version. After a
deliberate change to what the renderers write, run
`python tests/regen_golden.py` and review the diff.

## Where to add things

| To add | Where |
|---|---|
| Anything that is specific to Obsidian (link syntax, frontmatter, file names) | `export_obsidian.py` only. What a technology requires comes from `data.requirement_groups`, which is independent of any output format. |
| A new output (JSON export, cards, web data) | A new `render_*.py` module that takes `graph` and the resolved layout, plus a call in `tech_tree.py`. |
| A new view type | `get_highlighted_nodes` in `views.py` and the `--view` choices in `tech_tree.py`. |
| A new setting | `tech_tree.toml`, and `REQUIRED_KEYS` in `settings.py` if the program cannot run without it. Also add it to `tests/fixtures/test.toml`. |
| A new data check | A check id in `CHECK_IDS` (`settings.py`), its level in `[check]` in both toml files, the logic in `check.py`, and a test in `test_check.py`. |
