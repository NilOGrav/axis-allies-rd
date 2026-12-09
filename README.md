
# Total War, Total Innovation


## Axis & Allies: 1940 – Research & Development System

The Second World War was not only fought with armies and factories — it was fought with ideas. Within six years, the world went from biplanes to jet fighters, from carrier raids to ballistic rockets, from vacuum tubes to electronic computers, from cavalry screens to radar-directed fire control. The side that could turn a laboratory insight into a battlefield advantage fastest often decided the campaign before the first division ever made contact.

Axis & Allies 1940 Global already captures the industrial and strategic sweep of the war: production, logistics, sea lanes, the grinding arithmetic of empire. But it leaves one decisive dimension largely untouched — the race for new technology. In the real war, a single innovation could shift the balance of a front: proximity fuses over the Pacific, improved radar over Britain, convoy codes in the Atlantic, heavy bombers over Germany, atomic research in the desert.

**This R&D expansion adds that race to the game.** It introduces a research system in which players invest production into research capacity, pursue technology projects through a structured technology tree, and build the facilities needed to make those projects possible. Success is not guaranteed: research is an investment with uncertain returns, and an opponent’s breakthrough can invalidate a carefully built strategy. What you research — and when you choose to research rather than build — becomes a genuine strategic decision alongside unit purchases and territorial conquest.

The design aims for three things: historical grounding (technologies reflect real wartime programmes, their prerequisites and their limits), integration with existing play (research competes with production for the same scarce resources), and replayability (different research paths produce recognisably different armies and different wars).

This project adds a modular **Research & Development (R&D) system** to **Axis & Allies: 1940**. It is a civilization-style system where you research technologies in different areas/domains, which open up new technologies on turn. The technologies offer perks in different areas. The core research and technology system works on its own; optional modules such as Oil, Nuclear research and Zombies can be added for players who want to push the war into stranger and more desperate territory.

This is the development repository where all the materials for the game are gathered, including add-ons and the possibility to in- or exclude them (the modules can also be used **standalone** without the R&D system): 

- **CORE**: the technology tree including deleopment paths in different domains: 
  * *Air*            : everything to do with development of aircrafts and air combat;
  * *Land*           : land units and territory control;
  * *Naval*          : naval warfare and the domination of the seven seas;
  * *Manufacturing*  : logitics and industry boosters to develop the superior production line;
  * *Energy*         : using physics to create technological advancements over your opponents;
  * *Intelligence*   : all things spying, sabotage and other covert ops;
  * *Programs*       : specific research path to specialize in different topics, some of these are for named powers only;
  * *Research*       : institutions and technologies which will generate extra Research Tokens
- **NUCLEAR**: nuclear bomb and a means to drop it.
- **OIL**: Finding and refining oil to allow your logistics to function.
- **OCCULTISM**: Alternate history module to include the myths about Germany's occult research.
- ToDo - **ZOMBIES**: Alternate reality module to integrate **Axis & Allies & Zombies** (AAZ) into **Axis & Allies: 1940**.


## Gameplay

Players can invest in technologies that unlock new capabilities, units, facilities, resources, and strategic options, during their Purchase and Repair phase, for 1 Research Token. Technology will become effective during the Deployment phase. Contrary to the stock R&D mode there is far less luck involved, but still a bit: on a D6 roll 1 means failure, 2-5 means choosing a valid tech (when all dependencies are met) and 6 means choosing a valid tech for free (you may keep your Research Token). Research is deliberately separated from production and construction:

- **Research Tokens (RT)** represent individual research attempts. Each attempt costs 1 RT and targets an eligible technology.
- **Technology prerequisites** determine which technologies are available for research. Eligibility is checked at the start of the turn, preventing research from cascading through the tree in a single turn.
- **Research is uncertain but strategic:** players choose their research targets, with successful research advancing their technological capabilities while breakthroughs can preserve the invested RP for the following turn.
- **Technologies unlock capabilities rather than automatically providing physical assets.** Facilities and bases must generally be constructed or purchased separately.
- **Facilities are physical game pieces** placed on the map. They provide specialised capabilities and can be damaged, captured, and rendered inoperative according to their rules.
- **Air Bases and Naval Bases** are distinct from other facilities and provide operational capabilities such as extended unit range, scrambling, servicing, and repairs.
- **Resources** such as Oil, Aluminium, Steel, Heavy Water, Uranium, and Vril are separate from technologies and may form part of optional strategic-resource modules.
- The technology tree is designed with **multiple technological routes and national specialisation**, allowing players to pursue different strategic approaches rather than a single optimal progression.

The system is modular: the core R&D rules can be used with optional expansions such as strategic resources, additional facilities, and other technology modules. It is designed primarily for compatibility with **1940 Halifax** and **1940 Global**, but also works with **1940 Europe**, **1940 Pacific**. **1940 Halifax** being a houserule variant where there is only **one** UK economy and a **new** minor power named Commonwealth, consisting of ANZAC, South Africa and Canada.


## Game materials

The project should eventually create:

- [X] Sheet with sheets containing all the necessary data, including:
  * technologies and their dependencies;
  * units;
  * facilities;
  * resources;
  * resource territories;
  * domains;
  * design principles;
  * rules.
- [X] Visual Tech tree map (these are the svg-files)
- [ ] Rulebook
- [ ] Technology cards
- [X] Python script to generate different views of the tech tree;
- [ ] TripleA module
- [ ] Interactive website


## Licensing

This repository uses separate licenses for different kinds of material:

- **Original software** — MIT License (`LICENSE`)
- **Original research/design data and documentation** — CC BY 4.0 (`LICENSE-DATA`)
- **Third-party material** — remains subject to its own rights or license and is not automatically covered by the project licenses

See [`docs/licensing.md`](docs/licensing.md) for the detailed scope and [`NOTICE`](NOTICE) for attribution and third-party material information.

Axis & Allies and associated intellectual property are not claimed as original project material. This is an independent fan-created project and is not represented as official, endorsed, sponsored, or affiliated with the rights holders.

## Project structure

- `src/` — current Python source code
- `data/research/` — current research spreadsheets and CSV data
- `data/config/` — configuration data
- `graph/dot/` — Graphviz source files
- `graph/generated/` — generated graph output
- `assets/` — visual assets
- `docs/` — rules and project documentation
- `tests/` — automated tests
- `archive/` — historical versions of scripts and tech sheets
- `output/` — generated project output


## Tools

The project uses:

- Python
- Graphviz
- LibreOffice Calc
- neato
- SVG, CSV, DOT


## Development

The project uses AI to:
- Help develop the python visualization code.
- advise on the datamodel
- test the tech tree for errors
- setup of the github repository

The repository is maintained using Git and GitHub. The `main` branch contains the current working version. Historical development versions are preserved under `archive/`.

Since of v10.2 Github is handling the version history.


## Usage

`$ python3 src/tech_tree.py --help`
 
```
usage: tech_tree.py [-h] [--file CSV] [--config FILE] [--check] [--strict] [--view {full,module,domain,path,chain}]
                    [--filter VALUE] [--dim {grey,fade,none}] [--hide-domain NAME] [--notxt] [--nodot] [--nosvg]
                    [--nosimple] [--nogrd] [--obsidian]

Axis & Allies R&D Tech Tree Generator

options:
  -h, --help            show this help message and exit
  --file CSV            Tech List CSV to read. Default: paths.tech_list from the config file.
  --config FILE         TOML config file: domain order and colours, layout, styling and input/output paths. Default:
                        tech_tree.toml next to this script.
  --check               Only check the Tech List for mistakes and print a report; no files are written. Exit status 1
                        if there are errors.
  --strict              With --check: exit status 1 for warnings as well.
  --view {full,module,domain,path,chain}
                        View type: full (default), module, domain, path, or chain. Use --filter to specify the value.
  --filter VALUE        Value for --view: module name (NUCLEAR), domain name (Air), or node ID for chain view (P.9.NU).
  --dim {grey,fade,none}
                        How to display non-highlighted nodes: grey (flat grey), fade (washed-out domain colour), none
                        (remove entirely). Default: grey.
  --hide-domain NAME    Exclude all nodes of this domain from every output. May be given more than once.
  --notxt               Skip text file output.
  --nodot               Skip writing DOT files (both renderers).
  --nosvg               Skip SVG generation (both renderers).
  --nosimple            Skip the simple Graphviz dot renderer entirely.
  --nogrd               Skip the grid neato renderer entirely.
  --obsidian            Also export the Tech List as an Obsidian vault: one Markdown note per technology plus index
                        notes, in paths.obsidian_dir. Always the full tree: not affected by --view, --dim or --hide-
                        domain. Combine with --notxt --nodot --nosvg to write only the vault.
```

`$ python3 src/tech_tree.py --config src/tech_tree.toml `

This will generate a dot-file (in output/dot/.) from the csv-file, which is than converted to a svg-file (in output/svg/.) that contains the Tech tree.

Please check the ['README'](main/src/README.md) in the source code directory.

