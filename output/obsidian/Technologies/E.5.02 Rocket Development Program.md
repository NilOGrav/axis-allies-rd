---
tech_id: "E.5.02"
aliases:
  - "E.5.02"
tags:
  - domain/energy
  - tier/5
  - module/core
  - type/unit
domain_code: "E"
tier: 5
domain: "Energy"
name: "Rocket Development Program"
type: "Unit"
module: "CORE"
category: "KEYSTONE"
path:
  - "NUCLEAR"
  - "ROCKET"
unit_id:
  - "Rockets"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "M.4.03"
  - group: 2
    mode: "required"
    alternatives:
      - "E.4.02"
---

# E.5.02 Rocket Development Program

## Description

Your air bases can now launch rockets.  Rockets have a range of +2.

## Dependencies

### Requirement group 1 — required

- [[M.4.03 Mass Production]]

### Requirement group 2 — required

- [[E.4.02 Rocket Propulsion Theory]]
