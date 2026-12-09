---
tech_id: "E.1.03"
aliases:
  - "E.1.03"
tags:
  - domain/energy
  - tier/1
  - module/core
  - type/upgrade
domain_code: "E"
tier: 1
domain: "Energy"
name: "Improved AA Procedures"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "AAA"
unit_id:
  - "AAA"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Energy tier 1 (applies to every member)"
---

# E.1.03 Improved AA Procedures

## Description

Each AAA may fire at +1 additional target.

## Flavour text

Not stronger — just broader coverage.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Energy tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
