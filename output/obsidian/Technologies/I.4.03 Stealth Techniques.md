---
tech_id: "I.4.03"
aliases:
  - "I.4.03"
tags:
  - domain/intelligence
  - tier/4
  - module/core
  - type/unit
domain_code: "I"
tier: 4
domain: "Intelligence"
name: "Stealth Techniques"
type: "Unit"
module: "CORE"
category: ""
path:
  - "INTEL"
  - "INFANTRY"
unit_id:
  - "Radar"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "E.2.03"
      - "I.2.04"
  - group: 2
    mode: "required"
    alternatives:
      - "I.3.01"
    via: "dependency of the whole cluster Intelligence tier 4 (applies to every member)"
---

# I.4.03 Stealth Techniques

## Description

Disables Enemy Radar capabilities this round for 1 enemy power at cost of 2 IPC. Declare during your own mobilization phase. Effect ends during your next mobilization phase.

## Dependencies

### Requirement group 1 — any one

- [[E.2.03 Radar Wave Theory]]
- [[I.2.04 Camouflage]]

### Requirement group 2 — required

*dependency of the whole cluster Intelligence tier 4 (applies to every member)*

- [[I.3.01 Intelligence Directorate]]

## Remarks

(**) by on of your enemies
