---
tech_id: "E.4.02"
aliases:
  - "E.4.02"
tags:
  - domain/energy
  - tier/4
  - module/core
  - type/base
domain_code: "E"
tier: 4
domain: "Energy"
name: "Rocket Propulsion Theory"
type: "Base"
module: "CORE"
category: "KEYSTONE"
path:
  - "NUCLEAR"
  - "ROCKET"
unit_id:
  - "Rocket Site"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "E.3.01"
  - group: 2
    mode: "required"
    alternatives:
      - "E.3.02"
---

# E.4.02 Rocket Propulsion Theory

## Description

You can now build Rocket sites, these are bases with the ability to launch rockets. During the Strategic Bombing Raids step of your Conduct Combat phase each turn, each of your operative rocket sites can make a single rocket attack against an enemy facility within 4 spaces of it. They hits on a 1-3 on a d6 roll. When it hits throw 1 d6 to determine the damage to that facility. Rockets may not be fired over neutral territories.

## Dependencies

### Requirement group 1 — required

- [[E.3.01 Energy & Physics Institute]]

### Requirement group 2 — required

- [[E.3.02 Advanced Metallurgy]]
