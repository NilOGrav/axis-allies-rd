# Topic: Domain Design

Last updated: 2026-12-24  
Status: Active

## Purpose

Define and maintain the domain structure used by the Axis & Allies Global 1940 R&D technology tree.

Domains provide the primary technological classification of nodes and also structure the visual technology tree. They must distinguish technological identity from cross-domain relationships such as paths, resources, facilities, and prerequisites.

The domains, their codes and their definitions are maintained in the **Domains sheet** (`data/research/... - Domains.csv`, exported from the ODS). The sheet is authoritative (RULE-037). Every technology was audited against these definitions on 2026-12-25 (Issue #9); see **Planned Domain Audit**.

## Current Domain Structure

The Domains sheet defines eight domains. Definitions in short; the full text is in the sheet. **Current.**

| Code | Domain | Definition (short) |
|---|---|---|
| A | Air | develop, improve or employ aircraft and other air systems, or the effectiveness of air warfare |
| L | Land | develop, improve or employ land-based units, weapons and systems, or the effectiveness of ground warfare |
| N | Naval | develop, improve or employ naval vessels, weapons and systems, or the effectiveness of naval warfare |
| P | Programs | large-scale, coordinated development programmes, rather than a conventional individual advance; may depend on several domains |
| R | Research | improve the ability to conduct, organise, coordinate or advance research |
| M | Manufacturing | produce, process, assemble, maintain or distribute physical goods and equipment; accommodates improvements that benefit several military domains |
| I | Intelligence | obtain, interpret, protect, disrupt or exploit information |
| E | Energy | energy sources, energy conversion and storage, or applied physics (propulsion, electromagnetics such as radar, materials) |

The exact domain code is part of the technology data model.

The domain is also used by the Graphviz technology-tree presentation to create domain/tier clusters. It is therefore both a model property and a visual classification.

## Current Domain Names

The current names are:

- `Air`
- `Land`
- `Naval`
- `Programs`
- `Research`
- `Manufacturing`
- `Intelligence`
- `Energy`

Do not use the older names:

- `Energy And Physics`
- `Logistics And Industry`
- `Resource`

as current domain names.

`Resource` remains an important data-model/category concept, but is no longer a current technological domain.

## Core Domain Principle

A technology should normally be assigned to the domain representing its **primary technological capability**, rather than every field it interacts with.

Cross-domain relationships should normally be represented through:

- dependencies;
- paths;
- resources;
- facilities;
- modules;
- other explicit relationships.

A technology participating in multiple technological paths does not therefore need multiple domains.

The domain answers:

> What is the primary technological identity of this technology?

It does not answer:

> What other systems does this technology interact with?

## Domain vs Path

A domain is the primary classification of a technology.

A path is an analytical/strategic technological route.

Paths may cross domains, and a technology may belong to multiple paths.

Path membership therefore does not redefine domain membership.

## Domain vs Historical Organization

Domains represent game-design technological/functional areas, not historical ministries, armed forces or research organizations.

The question for classification is:

> What technological capability does this node represent in the game?

not:

> Which historical organization developed it?

Historical inspiration is relevant, but does not determine domain membership by itself.

## Air / Land / Naval

Air, Land and Naval are the major military technology domains.

### Air

Primarily covers:

- aircraft;
- aviation;
- air combat;
- air power;
- aircraft performance and armament;
- related aviation systems.

### Land

Primarily covers:

- ground warfare;
- tanks;
- armoured vehicles;
- artillery;
- ground combat systems;
- related land-war capabilities.

Example: Landkreuzer P.7 remains associated with the Land/TANK route despite its unusual size and character.

### Naval

Primarily covers:

- surface warships;
- submarines;
- naval propulsion;
- naval weapons;
- carriers;
- naval warfare systems.

A nuclear submarine remains primarily Naval because its primary capability is a submarine platform, even though nuclear propulsion creates a relationship with Energy.

## Energy

The current domain name is **Energy**, replacing the older `Energy And Physics` terminology.

**Established (2026-12-24, Issue #9):** the Energy definition includes **applied physics** (propulsion, electromagnetics such as radar, materials), restoring the "Physics" part of the old domain. Radar, rockets and metallurgy therefore stay in Energy; the domain is not split up. AAA upgrades are covered through radar fire control. Rockets and nukes, which fit no other domain, are covered by "propulsion".

Energy covers physical-science and energy-related technological capabilities, particularly:

- nuclear physics;
- atomic energy;
- nuclear technology;
- advanced energy technologies;
- related physical-science breakthroughs.

It must not become a catch-all for everything involving nuclear weapons.

The distinction remains:

- nuclear/atomic technology → Energy;
- nuclear submarine → Naval;
- nuclear propulsion represented as part of a naval platform → primarily Naval;
- uranium/heavy water → Resource/category rather than Energy domain merely because they are used by nuclear technology.

**Established (2026-12-25, Issue #9; the ODS still has to be updated):** finding, extracting, protecting and storing oil is Energy; supplying fuel to units is Manufacturing. Three technologies therefore move to Energy: Oil Platform (`M.2.07` → `E.2.06`), Protected Oil Infrastructure (`M.2.06` → `E.4.06`) and Strategic Fuel Reserves (`M.4.06` → `E.4.07`).

## Manufacturing

The current domain name is **Manufacturing**, replacing the older `Logistics And Industry` terminology.

Manufacturing represents the industrial and logistical capability itself, including:

- industrial production;
- manufacturing;
- logistics;
- transportation;
- supporting industrial infrastructure;
- industrial processes.

A cross-domain industrial effect does not require the technology to be duplicated into Air, Land and Naval.

The purpose of Manufacturing is therefore broader than simply “technologies that improve unit production”. It represents the underlying production and industrial capability.

## Intelligence

Intelligence represents technological/organizational capabilities based around:

- intelligence gathering;
- reconnaissance;
- espionage;
- counter-intelligence;
- information advantages.

It is a distinct capability area rather than a subcategory of Air, Land or Naval.

## Programs

Programs represent large-scale, exceptional or otherwise non-standard development programmes rather than necessarily conventional technological disciplines.

Programs must **not become a generic miscellaneous category**.

If a node represents a normal technological capability that clearly belongs to another domain, it should normally use that domain instead.

**Established (2026-12-24, Issue #9):** the whole Germany Occultism programme belongs to Programs, recognisable by `Module` = `OCCULTISM`. The former `R.4.GO` (Reichsarbeitsgemeinschaft, Vril to IPC/RT conversion) is now `P.5.G1` in Programs. Occultism is **not** moved to Energy, although Vril is described as energy: most Occultism effects (map control, battle outcome, turn reset) are not energy capabilities. This does not require a generic `Specials` domain.

## Research

**Research** is an explicit domain: technologies and capabilities whose primary purpose is to improve the ability to conduct, organise, coordinate or advance research.

**Established (2026-12-24, Issue #9):** there are two kinds of research facility, distinct in name and in category:

- **Research Centre** (`RCENTRE`): the gatekeeper for further development in its domain (RULE-044, RULE-063). The six tier-3 centres stay in their subject domain (A.3.01, E.3.01, I.3.01, L.3.01, M.3.01, N.3.01); `R.0.01` Basic Research Facility, which gates tiers 1 and 2, is in Research.
- **Research Institute** (`RINSTITUTE`): an RT generator that speeds up research as the war continues (RULE-055, RULE-358, RULE-359). It is no research gate. The institutes sit in Research (R.3.01, R.4.01–R.4.03, R.5.01–R.5.03, R.6.01); the Occultism converter `P.5.G1` is in Programs.

A research facility's category is not a domain, and a facility's domain does not determine the domain of the technologies it gates or supports (RULE-361).

**Current design (RULE-360):** Research Institutes are placed through their dependencies at the end of demanding, committed paths; their RT may be spent on any eligible technology. See `01-research-system.md`.

## Resources

`Resource` is no longer treated as one of the current technology domains.

Resources remain a distinct conceptual/data-model layer.

Resources are strategic/material inputs that can be used by technologies across multiple domains.

Examples include:

- uranium;
- heavy water;
- oil;
- other strategic materials.

Resource requirements are distinct from:

- technology prerequisites;
- facility requirements.

The current data model also uses `RESOURCE` as a category for resource-related technology-tree nodes. This category must not be confused with the current domain list.

Thus:

```text
Domain = Energy
Category = RESOURCE
```

is conceptually possible where the data model requires both classifications, without making Resource a domain.

### Research facilities

See **Research** above for `RCENTRE` and `RINSTITUTE`. Neither is a domain (RULE-361).

## Current Classification Model

The current conceptual structure is:

```text
TECHNOLOGICAL DOMAINS
├── Air
├── Land
├── Naval
├── Programs
├── Research
├── Manufacturing
├── Intelligence
└── Energy

CROSS-CUTTING DATA-MODEL / GAME ELEMENTS
├── Resources
├── Facilities
├── Research Centres
├── Paths
└── Modules
```

The exact implementation representation of these concepts may differ from this conceptual structure.

The important distinction is that `Resource`, `Facility`, `RCENTRE`, `RINSTITUTE`, `Path`, and `Module` are not automatically additional technological domains.

## Current Decision: Do Not Add `Specials`

A `Specials` domain has **not** been added.

Reasons:

1. Awkward classification should not automatically produce a miscellaneous domain.
2. Programs already provides an appropriate home for genuine large-scale/special development programmes.
3. Research now exists as an explicit domain where research-oriented technologies require one.
4. Creating `Specials` risks turning it into a miscellaneous bucket for nodes that do not fit elsewhere.
5. A new domain should represent a coherent technological area, not merely solve a small number of awkward classifications.

This decision may be revisited if future design work produces a sufficiently coherent body of technology that cannot be represented by the existing domains.

## Current Problem

Some technology nodes may still not fit comfortably within the current domains.

This is recognized as a taxonomy/classification issue rather than evidence that the entire domain architecture is wrong.

Typical causes include:

- platform + enabling technology overlap;
- weapon + scientific basis overlap;
- industrial technology with military consequences;
- resource/technology overlap;
- programme versus conventional technology;
- research infrastructure versus research technology;
- genuinely interdisciplinary technologies.

The intended solution is **not** to automatically create a new domain for every cross-domain case.

## Planned Domain Audit

**Result (2026-12-25, Issue #9):** all 189 technologies were checked. Only the three oil technologies move (see **Energy**); the others keep their domain. The table below was not filled in.

A formal **Domain Definition & Boundary** review should eventually establish, for each current domain:

| Domain | Core definition | Includes | Excludes | Borderline cases |
|---|---|---|---|---|
| Air | TBD | TBD | TBD | TBD |
| Land | TBD | TBD | TBD | TBD |
| Naval | TBD | TBD | TBD | TBD |
| Intelligence | TBD | TBD | TBD | TBD |
| Energy | TBD | TBD | TBD | TBD |
| Manufacturing | TBD | TBD | TBD | TBD |
| Programs | TBD | TBD | TBD | TBD |
| Research | TBD | TBD | TBD | TBD |

Every problematic node should then be classified as one of:

1. correctly classified;
2. incorrectly classified;
3. affected by an unclear domain boundary;
4. requiring a new domain;
5. better represented as Resource, Facility, Program or another category;
6. legitimately cross-domain but requiring only one primary domain.

## Design Constraints

Do not:

- create a new domain merely because a technology interacts with multiple domains;
- use Programs as a generic miscellaneous category;
- treat Resources as an ordinary technological domain;
- treat `RESOURCE` as equivalent to the Resource domain from the old model;
- treat `RCENTRE` or `RINSTITUTE` as a domain;
- assume that a Research Centre's domain determines the domain of technologies it supports;
- redesign the domain taxonomy during routine technology-tree implementation;
- use obsolete domain names in new data or documentation.

## Open Questions

Resolved on 2026-12-24 (Issue #9): a one-sentence definition for every domain (the Domains sheet); the Research-domain versus research-facility boundary (`RCENTRE` / `RINSTITUTE`); the placement of Occultism (Programs); keeping Energy whole through a wider definition.

Still open:

- Exhaustive inclusion/exclusion criteria for every current domain.
- Formal tie-breaker for genuinely interdisciplinary technologies. **Proposed** (2026-12-25), in order: units of one environment → Air, Land or Naval; a facility → the domain of what it yields; several environments through production or supply → Manufacturing; information or influence → Intelligence; the end of a long route or a national programme → Programs. The applied physics in Energy is the exception to the first step.
- Whether any domain should be split or merged, or a new one is justified, after the audit.
- Whether any technologies should support multiple domain classifications.

## Important Terminology Rule

The current domain names are authoritative for new documentation and implementation:

```text
Air
Land
Naval
Programs
Research
Manufacturing
Intelligence
Energy
```

Do not reintroduce the obsolete names:

```text
Energy And Physics
Logistics And Industry
Resource
```

when referring to the current domain structure.

`Resource` remains valid as a resource/category concept; it is simply not one of the eight current domains.

## Implementation Status

The current Graphviz architecture uses domain+tier combinations as visual clusters.

The domain is stored in the authoritative technology-node record and is therefore part of the model rather than being generated solely during presentation.

**Implemented (2026-12-24):** the tooling reads the Domains sheet (`paths.domains`). `--check` reports a Tech List `Domain_code`/`Domain` pair that is not in the sheet (`unknown_domain`, error), a sheet domain without technologies (`unused_domain`, warning) and a malformed sheet (`domain_sheet`, error). The descriptions appear in the Obsidian `Domains` index note. `tech_tree.toml` keeps only the presentation: order and colour per domain name.

The current configured domain order is:

```text
Air
Land
Naval
Programs
Research
Manufacturing
Intelligence
Energy
```

## Next Action

The owner applies the accepted moves in the ODS. For a later audit:

Before changing domain membership, verify the actual current technology data.

The audit should first determine whether each problematic node represents:

- a genuine taxonomy gap;
- an incorrect classification;
- a cross-domain relationship that should instead be expressed through paths, prerequisites, resources or facilities;
- or a category distinction such as Resource, Facility or Research Centre.

## Recent Changes

- 2026-12-25 (Issue #9): per-node audit done; three oil technologies move from Manufacturing to Energy.
- 2026-12-24 (Issue #9): definitions taken from the Domains sheet; Energy definition widened to applied physics; `RCENTRE` / `RINSTITUTE` split; Occultism wholly in Programs (`R.4.GO` → `P.5.G1`); tooling reads the Domains sheet.
- Earlier: domain names changed to Energy, Manufacturing and Research; Resource removed as a domain.

## Source / Authority

The current domain names and visual domain configuration are defined by the project's technology-tree data/configuration.

The AI-memory document records the conceptual classification principles, current domain structure, unresolved boundaries, and implementation constraints.

Where this document conflicts with the current technology-tree data, the current project data takes precedence.
