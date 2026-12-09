---
tech_id: "E.1.04"
aliases:
  - "E.1.04"
tags:
  - domain/energy
  - tier/1
  - module/oil
  - type/bonus
domain_code: "E"
tier: 1
domain: "Energy"
name: "Basic Drilling"
type: "Bonus"
module: "OIL"
category: ""
path:
  - "OIL"
unit_id: []
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Energy tier 1 (applies to every member)"
---

# E.1.04 Basic Drilling

## Description

Oil Derricks cost -1.

## Flavour text

Encourages expansion gameplay

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Energy tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
