---
tech_id: "L.5.04"
aliases:
  - "L.5.04"
tags:
  - domain/land
  - tier/5
  - module/core
  - type/upgrade
domain_code: "L"
tier: 5
domain: "Land"
name: "Improved Artillery"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "RAIL"
  - "INFANTRY"
unit_id:
  - "Artillery"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "M.4.03"
  - group: 2
    mode: "required"
    alternatives:
      - "L.4.03"
---

# L.5.04 Improved Artillery

## Description

Artillery may support 2 Mechanized infantry as Combined Arms.

## Dependencies

### Requirement group 1 — required

- [[M.4.03 Mass Production]]

### Requirement group 2 — required

- [[L.4.03 Advanced Artillery]]
