---
tech_id: "A.6.01"
aliases:
  - "A.6.01"
tags:
  - domain/air
  - tier/6
  - module/core
  - type/upgrade
domain_code: "A"
tier: 6
domain: "Air"
name: "Early Jet Fighters"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "FIGHTER"
unit_id:
  - "Fighters"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "A.5.01"
  - group: 2
    mode: "required"
    alternatives:
      - "M.5.02"
---

# A.6.01 Early Jet Fighters

## Description

Fighters defend at +1.

## Dependencies

### Requirement group 1 — required

- [[A.5.01 Jet Engine Theory]]

### Requirement group 2 — required

- [[M.5.02 Industrial Mobilization]]
