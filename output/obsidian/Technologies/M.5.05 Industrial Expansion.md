---
tech_id: "M.5.05"
aliases:
  - "M.5.05"
tags:
  - domain/manufacturing
  - tier/5
  - module/core
  - type/bonus
domain_code: "M"
tier: 5
domain: "Manufacturing"
name: "Industrial Expansion"
type: "Bonus"
module: "CORE"
category: "KEYSTONE"
path:
  - "CARRIER"
  - "PRODUCTION"
unit_id: []
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "M.4.04"
---

# M.5.05 Industrial Expansion

## Description

Capitol territories now have room for 5 facilities in stead of 4. Normal territories now have room for 1 additional facility (total = [IPC-value + 1] facilities), the maximum amount of facilities stays 3.

## Dependencies

### Requirement group 1 — required

- [[M.4.04 War Economy Planning]]

## Remarks

Establish R&D rule for maximum facilities: Base rule for core: Maximum of facilities in a territory is equal to the number of IPC that territory has, whit a maximum of 3 for normal territories and a maximum of 4 for Capital territories.
