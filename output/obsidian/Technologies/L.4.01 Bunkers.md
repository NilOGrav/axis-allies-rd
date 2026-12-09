---
tech_id: "L.4.01"
aliases:
  - "L.4.01"
tags:
  - domain/land
  - tier/4
  - module/core
  - type/base
domain_code: "L"
tier: 4
domain: "Land"
name: "Bunkers"
type: "Base"
module: "CORE"
category: "KEYSTONE"
path:
  - "NUCLEAR"
  - "BUNKER"
unit_id:
  - "Bunkers"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "L.2.01"
      - "L.2.03"
      - "L.2.06"
  - group: 2
    mode: "required"
    alternatives:
      - "L.3.01"
    via: "dependency of the whole cluster Land tier 4 (applies to every member)"
---

# L.4.01 Bunkers

## Description

You are now able to build Bunkers. A bunker absorbs 1 hit every round in battle as long as at least one infantry unit is present. Can be disabled by 5 damage from (tactical) bombing and destroyed by 10 damage (in stead of having a maximum of damage).

## Dependencies

### Requirement group 1 — any one

- [[L.2.01 Czech hedgehogs]]
- [[L.2.03 Minefield]]
- [[L.2.06 Field hospital]]

### Requirement group 2 — required

*dependency of the whole cluster Land tier 4 (applies to every member)*

- [[L.3.01 Land Warfare Studies Centre]]
