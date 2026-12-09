---
tech_id: "M.1.04"
aliases:
  - "M.1.04"
tags:
  - domain/manufacturing
  - tier/1
  - module/core
  - type/bonus
domain_code: "M"
tier: 1
domain: "Manufacturing"
name: "Lendlease"
type: "Bonus"
module: "CORE"
category: ""
path:
  - "RAIL"
  - "PRODUCTION"
unit_id: []
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Manufacturing tier 1 (applies to every member)"
---

# M.1.04 Lendlease

## Description

You can buy troops for allies during your own P&R phase (units will be your units in command of chosen ally). Units will be placed in eligible mobilization places of the receiving power.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Manufacturing tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
