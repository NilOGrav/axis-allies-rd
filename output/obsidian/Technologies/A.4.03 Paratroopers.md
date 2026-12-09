---
tech_id: "A.4.03"
aliases:
  - "A.4.03"
tags:
  - domain/air
  - tier/4
  - module/core
  - type/upgrade
domain_code: "A"
tier: 4
domain: "Air"
name: "Paratroopers"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "TBOMBER"
  - "INFANTRY"
unit_id:
  - "Tactical Bombers"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "A.1.02"
  - group: 2
    mode: "required"
    alternatives:
      - "A.3.01"
    via: "dependency of the whole cluster Air tier 4 (applies to every member)"
---

# A.4.03 Paratroopers

## Description

Tactical Bombers gain transport: up to two infantry can be picked up and dropped off in friendly or hostile territory. If dropped in hostile territory the Infantry will join combat.

## Dependencies

### Requirement group 1 — required

- [[A.1.02 Air Transport Doctrine]]

### Requirement group 2 — required

*dependency of the whole cluster Air tier 4 (applies to every member)*

- [[A.3.01 Aviation Research Centre]]
