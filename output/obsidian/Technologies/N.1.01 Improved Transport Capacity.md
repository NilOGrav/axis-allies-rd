---
tech_id: "N.1.01"
aliases:
  - "N.1.01"
tags:
  - domain/naval
  - tier/1
  - module/core
  - type/upgrade
domain_code: "N"
tier: 1
domain: "Naval"
name: "Improved Transport Capacity"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "PRODUCTION"
  - "CARRIER"
  - "BATTLESHIP"
unit_id:
  - "Transports"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Naval tier 1 (applies to every member)"
---

# N.1.01 Improved Transport Capacity

## Description

Transport may carry two land units of ANY choice.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Naval tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
