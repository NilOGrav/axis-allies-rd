---
tech_id: "E.1.01"
aliases:
  - "E.1.01"
tags:
  - domain/energy
  - tier/1
  - module/core
  - type/upgrade
domain_code: "E"
tier: 1
domain: "Energy"
name: "Early Radar"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "INFANTRY"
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

# E.1.01 Early Radar

## Description

AAA (both from facilities and units) hit on 1–2 instead of 1.

## Flavour text

Small air deterrent

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Energy tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
