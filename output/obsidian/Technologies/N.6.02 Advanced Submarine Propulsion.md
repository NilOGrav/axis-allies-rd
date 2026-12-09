---
tech_id: "N.6.02"
aliases:
  - "N.6.02"
tags:
  - domain/naval
  - tier/6
  - module/nuclear
  - type/unit
domain_code: "N"
tier: 6
domain: "Naval"
name: "Advanced Submarine Propulsion"
type: "Unit"
module: "NUCLEAR"
category: ""
path:
  - "NUCLEAR"
unit_id:
  - "Ballistic Missile Submarine"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "N.5.01"
  - group: 2
    mode: "required"
    alternatives:
      - "E.5.03"
---

# N.6.02 Advanced Submarine Propulsion

## Description

Your Ballistic Missile Submarines can now deliver the Atomic Bomb and launch it from an adjacent seazone onto a territory.

## Dependencies

### Requirement group 1 — required

- [[N.5.01 Mobile submarines]]

### Requirement group 2 — required

- [[E.5.03 Strategic Payload Integration]]
