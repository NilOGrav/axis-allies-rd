---
tech_id: "I.4.04"
aliases:
  - "I.4.04"
tags:
  - domain/intelligence
  - tier/4
  - module/core
  - type/upgrade
domain_code: "I"
tier: 4
domain: "Intelligence"
name: "Resistance Coordination"
type: "Upgrade"
module: "CORE"
category: "KEYSTONE"
path:
  - "INTEL"
  - "INFANTRY"
unit_id:
  - "Infantry"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "I.2.04"
      - "I.2.03"
  - group: 2
    mode: "required"
    alternatives:
      - "I.3.01"
    via: "dependency of the whole cluster Intelligence tier 4 (applies to every member)"
---

# I.4.04 Resistance Coordination

## Description

Spawn 1 partisan in occupied original territory (once per turn). Join fight as infantry as soon as territory is attacked.

## Dependencies

### Requirement group 1 — any one

- [[I.2.04 Camouflage]]
- [[I.2.03 Propaganda Effect on Mobilization]]

### Requirement group 2 — required

*dependency of the whole cluster Intelligence tier 4 (applies to every member)*

- [[I.3.01 Intelligence Directorate]]
