---
tech_id: "M.6.01"
aliases:
  - "M.6.01"
tags:
  - domain/manufacturing
  - tier/6
  - module/core
  - type/upgrade
domain_code: "M"
tier: 6
domain: "Manufacturing"
name: "Express Railway"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "RAIL"
unit_id:
  - "Rails"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "M.5.01"
  - group: 2
    mode: "required"
    alternatives:
      - "L.5.04"
---

# M.6.01 Express Railway

## Description

Units may move over interconnected railways in friendly territory as if it is one move (also in the pre-combet move).

## Flavour text

Railway may be bought during P&R Phase

## Dependencies

### Requirement group 1 — required

- [[M.5.01 Armoured Trains]]

### Requirement group 2 — required

- [[L.5.04 Improved Artillery]]
