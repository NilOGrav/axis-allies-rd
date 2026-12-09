---
tech_id: "N.1.03"
aliases:
  - "N.1.03"
tags:
  - domain/naval
  - tier/1
  - module/core
  - type/unit
domain_code: "N"
tier: 1
domain: "Naval"
name: "Sea mines"
type: "Unit"
module: "CORE"
category: ""
path:
  - "PRODUCTION"
  - "CARRIER"
  - "BATTLESHIP"
unit_id:
  - "Sea mines"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Naval tier 1 (applies to every member)"
---

# N.1.03 Sea mines

## Description

You can now produce Sea Mines. They cost 2 IPC. You can place Sea Mines in any Sea Zone adjacent to a territory with a Naval Base you own OR in a Sea Zone only containing friendly Naval Units of which at least one of them is yours. When enemy vessels enter the Sea Zone you may choose if and how many Sea Mines are detonated. For every Sea Mine roll a d6. A hit is scored for each result of 3 and less. The enemy may choose how to distribute the hits among the Fleet.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Naval tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]

## Remarks

Based on the rules of A&A North Africa.
