---
tech_id: "L.6.01"
aliases:
  - "L.6.01"
tags:
  - domain/land
  - tier/6
  - module/nuclear
  - type/upgrade
domain_code: "L"
tier: 6
domain: "Land"
name: "Nuclear bunkers"
type: "Upgrade"
module: "NUCLEAR"
category: ""
path:
  - "NUCLEAR"
unit_id:
  - "Bunkers"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "L.5.01"
      - "L.5.02"
---

# L.6.01 Nuclear bunkers

## Description

When a Bunker is present during the Dropping of the Bomb all infantry present will survive the nuclear apocalypse.

## Dependencies

### Requirement group 1 — any one

- [[L.5.01 Concrete bunkers]]
- [[L.5.02 Enforced bunkers]]
