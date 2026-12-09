---
tech_id: "L.2.06"
aliases:
  - "L.2.06"
tags:
  - domain/land
  - tier/2
  - module/core
  - type/base
domain_code: "L"
tier: 2
domain: "Land"
name: "Field hospital"
type: "Base"
module: "CORE"
category: ""
path:
  - "NUCLEAR"
  - "BUNKER"
unit_id:
  - "Hospital"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "L.1.02"
      - "L.1.03"
      - "L.1.04"
---

# L.2.06 Field hospital

## Description

You are now able to build a Field Hospital, which counts as a base. If during battle your infantry is destroyed, roll a d6: on a 1 the casualty returns to nearest field hospital and “respawn” there (but cannot participate in movement phase). If two Field hospitals are at the same distance: owner chooses.

## Dependencies

### Requirement group 1 — any one

- [[L.1.02 Barbed wire]]
- [[L.1.03 Entrenchment Doctrine]]
- [[L.1.04 Barracks]]
