---
tech_id: "N.1.02"
aliases:
  - "N.1.02"
tags:
  - domain/naval
  - tier/1
  - module/core
  - type/upgrade
domain_code: "N"
tier: 1
domain: "Naval"
name: "Extended Range Submarines"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "NUCLEAR"
  - "SUBS"
  - "PRODUCTION"
  - "CARRIER"
  - "BATTLESHIP"
unit_id:
  - "Submarines"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Naval tier 1 (applies to every member)"
---

# N.1.02 Extended Range Submarines

## Description

Submarines gain +1 movement.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Naval tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
