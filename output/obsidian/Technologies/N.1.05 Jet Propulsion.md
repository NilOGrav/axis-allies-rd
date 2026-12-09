---
tech_id: "N.1.05"
aliases:
  - "N.1.05"
tags:
  - domain/naval
  - tier/1
  - module/core
  - type/upgrade
domain_code: "N"
tier: 1
domain: "Naval"
name: "Jet Propulsion"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "PRODUCTION"
  - "CARRIER"
  - "BATTLESHIP"
unit_id:
  - "Cruisers"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Naval tier 1 (applies to every member)"
---

# N.1.05 Jet Propulsion

## Description

Cruisers may move +2.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Naval tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
