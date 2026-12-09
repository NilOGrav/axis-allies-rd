---
tech_id: "L.2.03"
aliases:
  - "L.2.03"
tags:
  - domain/land
  - tier/2
  - module/core
  - type/unit
domain_code: "L"
tier: 2
domain: "Land"
name: "Minefield"
type: "Unit"
module: "CORE"
category: "KEYSTONE"
path:
  - "NUCLEAR"
  - "BUNKER"
  - "TANK"
  - "INFANTRY"
unit_id:
  - "Land mines"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "L.1.02"
      - "L.1.03"
      - "L.1.05"
---

# L.2.03 Minefield

## Description

You can now produce Land Mines. They cost 1 IPC. A Land Mine must be deployed along the border of a territory, facing only one adjacent territory (it protects the entire border between the two territories, even if it’s not a straight line).

## Dependencies

### Requirement group 1 — any one

- [[L.1.02 Barbed wire]]
- [[L.1.03 Entrenchment Doctrine]]
- [[L.1.05 Mechanized Logistics]]

## Remarks

Based on the rules of A&A North Africa, except that a hit of a Land Mine destrys both the Land Mine itself and places a hit on a unit of the attacking army.
