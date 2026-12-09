---
tech_id: "M.4.02"
aliases:
  - "M.4.02"
tags:
  - domain/manufacturing
  - tier/4
  - module/core
  - type/bonus
domain_code: "M"
tier: 4
domain: "Manufacturing"
name: "Industrial Resource Relocation"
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
      - "M.3.01"
  - group: 2
    mode: "any one"
    alternatives:
      - "M.2.02"
      - "M.2.04"
---

# M.4.02 Industrial Resource Relocation

## Description

When repairing a damaged facility, you can remove 2 damage markers for the cost of 1 IPC.

## Dependencies

### Requirement group 1 — required

- [[M.3.01 Industrial & Logistics Bureau]]

### Requirement group 2 — any one

- [[M.2.02 Rail Coordination]]
- [[M.2.04 Civil Defense Planning]]
