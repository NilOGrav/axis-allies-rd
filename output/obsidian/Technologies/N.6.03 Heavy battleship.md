---
tech_id: "N.6.03"
aliases:
  - "N.6.03"
tags:
  - domain/naval
  - tier/6
  - module/core
  - type/upgrade
domain_code: "N"
tier: 6
domain: "Naval"
name: "Heavy battleship"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "BATTLESHIP"
unit_id:
  - "Battleships"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "E.4.05"
  - group: 2
    mode: "required"
    alternatives:
      - "N.5.03"
  - group: 3
    mode: "required"
    alternatives:
      - "M.5.03"
---

# N.6.03 Heavy battleship

## Description

Battleships can take 3 hits, where 1 hits has no functional impact.

## Dependencies

### Requirement group 1 — required

- [[E.4.05 Heavy Armor Production]]

### Requirement group 2 — required

- [[N.5.03 Super battleships]]

### Requirement group 3 — required

- [[M.5.03 Improved Shipyards]]
