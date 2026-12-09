---
tech_id: "N.5.03"
aliases:
  - "N.5.03"
tags:
  - domain/naval
  - tier/5
  - module/core
  - type/upgrade
domain_code: "N"
tier: 5
domain: "Naval"
name: "Super battleships"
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
      - "N.4.02"
  - group: 2
    mode: "required"
    alternatives:
      - "E.4.01"
---

# N.5.03 Super battleships

## Description

Battleships may attack with two dice.

## Dependencies

### Requirement group 1 — required

- [[N.4.02 Surface Fleet doctrine]]

### Requirement group 2 — required

- [[E.4.01 Reactor Engineering]]
