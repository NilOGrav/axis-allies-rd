---
tech_id: "N.4.02"
aliases:
  - "N.4.02"
tags:
  - domain/naval
  - tier/4
  - module/core
  - type/upgrade
domain_code: "N"
tier: 4
domain: "Naval"
name: "Surface Fleet doctrine"
type: "Upgrade"
module: "CORE"
category: "KEYSTONE"
path:
  - "CARRIER"
  - "BATTLESHIP"
unit_id:
  - "Transport"
  - "Destroyers"
  - "Cruisers"
  - "Aircraft Carrier"
  - "Battleship"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "N.2.02"
      - "N.2.03"
      - "N.2.04"
  - group: 2
    mode: "required"
    alternatives:
      - "N.3.01"
    via: "dependency of the whole cluster Naval tier 4 (applies to every member)"
---

# N.4.02 Surface Fleet doctrine

## Description

All surface ships may move +1 (Transport, Destroyer, Cruiser, Carrier, Battleship)

## Dependencies

### Requirement group 1 — any one

- [[N.2.02 Advanced ASW]]
- [[N.2.03 Torpedos]]
- [[N.2.04 Gatekeeper systems]]

### Requirement group 2 — required

*dependency of the whole cluster Naval tier 4 (applies to every member)*

- [[N.3.01 Naval Research Laboratory]]
