---
tech_id: "M.1.03"
aliases:
  - "M.1.03"
tags:
  - domain/manufacturing
  - tier/1
  - module/core
  - type/bonus
domain_code: "M"
tier: 1
domain: "Manufacturing"
name: "Port Efficiency"
type: "Bonus"
module: "CORE"
category: ""
path:
  - "PRODUCTION"
unit_id: []
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Manufacturing tier 1 (applies to every member)"
---

# M.1.03 Port Efficiency

## Description

New naval units may move 1 sea zone after being placed during mobilization (non-combat only).

## Flavour text

Faster deployment tempo.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Manufacturing tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
