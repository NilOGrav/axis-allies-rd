---
tech_id: "M.1.05"
aliases:
  - "M.1.05"
tags:
  - domain/manufacturing
  - tier/1
  - module/core
  - type/upgrade
domain_code: "M"
tier: 1
domain: "Manufacturing"
name: "Supply Chain Optimization"
type: "Upgrade"
module: "CORE"
category: "KEYSTONE"
path:
  - "NUCLEAR"
  - "CARRIER"
  - "FIGHTER"
  - "RAIL"
  - "PRODUCTION"
  - "BATTLESHIP"
  - "INFANTRY"
  - "ROCKET"
unit_id:
  - "Strategic Bombers"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Manufacturing tier 1 (applies to every member)"
---

# M.1.05 Supply Chain Optimization

## Description

Strategic Bombing damage reduced by 1.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Manufacturing tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
