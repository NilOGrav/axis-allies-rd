---
tech_id: "I.4.01"
aliases:
  - "I.4.01"
tags:
  - domain/intelligence
  - tier/4
  - module/core
  - type/bonus
domain_code: "I"
tier: 4
domain: "Intelligence"
name: "Espionage Networks"
type: "Bonus"
module: "CORE"
category: "KEYSTONE"
path:
  - "INTEL"
unit_id: []
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "I.2.02"
      - "I.2.04"
  - group: 2
    mode: "required"
    alternatives:
      - "I.3.01"
    via: "dependency of the whole cluster Intelligence tier 4 (applies to every member)"
---

# I.4.01 Espionage Networks

## Description

Sabotage an Industrial Complex: Once per turn roll a d6 and on 1–2 roll a d6 for damage.

## Dependencies

### Requirement group 1 — any one

- [[I.2.02 Cryptographic Systems]]
- [[I.2.04 Camouflage]]

### Requirement group 2 — required

*dependency of the whole cluster Intelligence tier 4 (applies to every member)*

- [[I.3.01 Intelligence Directorate]]
