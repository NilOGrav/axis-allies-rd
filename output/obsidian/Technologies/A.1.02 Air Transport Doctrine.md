---
tech_id: "A.1.02"
aliases:
  - "A.1.02"
tags:
  - domain/air
  - tier/1
  - module/core
  - type/upgrade
domain_code: "A"
tier: 1
domain: "Air"
name: "Air Transport Doctrine"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "INFANTRY"
unit_id:
  - "Tactical Bombers"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Air tier 1 (applies to every member)"
---

# A.1.02 Air Transport Doctrine

## Description

Tactical Bombers gain transport: they may airlift 1 infantry unit and drop it in friendly territory (movement rules apply).

## Flavour text

Operational reach.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Air tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
