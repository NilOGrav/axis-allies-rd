---
tech_id: "L.4.02"
aliases:
  - "L.4.02"
tags:
  - domain/land
  - tier/4
  - module/core
  - type/upgrade
domain_code: "L"
tier: 4
domain: "Land"
name: "Mechanized Warfare Doctrine"
type: "Upgrade"
module: "CORE"
category: "KEYSTONE"
path:
  - "TANK"
  - "INFANTRY"
unit_id:
  - "Tanks"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "L.2.01"
      - "L.2.02"
      - "L.2.05"
  - group: 2
    mode: "required"
    alternatives:
      - "L.3.01"
    via: "dependency of the whole cluster Land tier 4 (applies to every member)"
---

# L.4.02 Mechanized Warfare Doctrine

## Description

Mechanized Infantry and Infantry may move +1.

## Dependencies

### Requirement group 1 — any one

- [[L.2.01 Czech hedgehogs]]
- [[L.2.02 Improved Training]]
- [[L.2.05 Urban Warfare Training]]

### Requirement group 2 — required

*dependency of the whole cluster Land tier 4 (applies to every member)*

- [[L.3.01 Land Warfare Studies Centre]]
