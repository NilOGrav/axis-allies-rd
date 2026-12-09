---
tech_id: "N.1.04"
aliases:
  - "N.1.04"
tags:
  - domain/naval
  - tier/1
  - module/core
  - type/base
domain_code: "N"
tier: 1
domain: "Naval"
name: "Secret submarine harbour"
type: "Base"
module: "CORE"
category: ""
path:
  - "SUBS"
  - "PRODUCTION"
  - "CARRIER"
  - "BATTLESHIP"
unit_id:
  - "Submarine base"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Naval tier 1 (applies to every member)"
---

# N.1.04 Secret submarine harbour

## Description

You may now build Secret Submarine Harbours in neutral and enemy territories. To do so pay 10 IPC while at least one of your naval units is present in the seazone during mobilization phase. If territory is or becomes occupied by one of your enemies, they roll one d6 every turn on a 1 remove the base. This base cannot be the target of bombardements.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Naval tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
