---
tech_id: "A.4.02"
aliases:
  - "A.4.02"
tags:
  - domain/air
  - tier/4
  - module/core
  - type/upgrade
domain_code: "A"
tier: 4
domain: "Air"
name: "Advanced Fighter Development"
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
      - "A.2.02"
  - group: 2
    mode: "required"
    alternatives:
      - "E.3.02"
  - group: 3
    mode: "required"
    alternatives:
      - "A.3.01"
    via: "dependency of the whole cluster Air tier 4 (applies to every member)"
---

# A.4.02 Advanced Fighter Development

## Description

Fighters participating in an Escort or Interception now hit on a 1 or 2 instead of just a 1.
Optional OIL: if fighters are present in battle first battle costs no oil.

## Dependencies

### Requirement group 1 — required

- [[A.2.02 Improved scramble (ATC) – Upgraded]]

### Requirement group 2 — required

- [[E.3.02 Advanced Metallurgy]]

### Requirement group 3 — required

*dependency of the whole cluster Air tier 4 (applies to every member)*

- [[A.3.01 Aviation Research Centre]]
