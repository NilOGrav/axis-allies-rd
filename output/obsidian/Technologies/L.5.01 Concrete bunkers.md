---
tech_id: "L.5.01"
aliases:
  - "L.5.01"
tags:
  - domain/land
  - tier/5
  - module/core
  - type/upgrade
domain_code: "L"
tier: 5
domain: "Land"
name: "Concrete bunkers"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "NUCLEAR"
  - "BUNKER"
unit_id:
  - "Bunkers"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "L.4.01"
---

# L.5.01 Concrete bunkers

## Description

Every round attacker must sacrifice one land unit, when attacking territory containing a Bunker.

## Dependencies

### Requirement group 1 — required

- [[L.4.01 Bunkers]]
