---
tech_id: "N.4.04"
aliases:
  - "N.4.04"
tags:
  - domain/naval
  - tier/4
  - module/core
  - type/upgrade
domain_code: "N"
tier: 4
domain: "Naval"
name: "Armed transports"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "PRODUCTION"
unit_id:
  - "Transports"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "N.2.03"
      - "N.2.04"
  - group: 2
    mode: "required"
    alternatives:
      - "N.3.01"
    via: "dependency of the whole cluster Naval tier 4 (applies to every member)"
---

# N.4.04 Armed transports

## Description

Transports defend at 1.

## Dependencies

### Requirement group 1 — any one

- [[N.2.03 Torpedos]]
- [[N.2.04 Gatekeeper systems]]

### Requirement group 2 — required

*dependency of the whole cluster Naval tier 4 (applies to every member)*

- [[N.3.01 Naval Research Laboratory]]
