---
tech_id: "N.2.04"
aliases:
  - "N.2.04"
tags:
  - domain/naval
  - tier/2
  - module/core
  - type/upgrade
domain_code: "N"
tier: 2
domain: "Naval"
name: "Gatekeeper systems"
type: "Upgrade"
module: "CORE"
category: "KEYSTONE"
path:
  - "CARRIER"
  - "PRODUCTION"
  - "BATTLESHIP"
unit_id:
  - "Transports"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "N.1.01"
  - group: 2
    mode: "any one"
    alternatives:
      - "N.1.01"
      - "N.1.02"
      - "N.1.03"
      - "N.1.04"
      - "N.1.05"
    via: "any member of Naval tier 1; dependency of the whole cluster Naval tier 2 (applies to every member)"
---

# N.2.04 Gatekeeper systems

## Description

Transports and Capital ships now have AAA Guns similar to Industrial Complexes and other facilities.

## Dependencies

### Requirement group 1 — required

- [[N.1.01 Improved Transport Capacity]]

### Requirement group 2 — any one

*any member of Naval tier 1; dependency of the whole cluster Naval tier 2 (applies to every member)*

- [[N.1.01 Improved Transport Capacity]]
- [[N.1.02 Extended Range Submarines]]
- [[N.1.03 Sea mines]]
- [[N.1.04 Secret submarine harbour]]
- [[N.1.05 Jet Propulsion]]
