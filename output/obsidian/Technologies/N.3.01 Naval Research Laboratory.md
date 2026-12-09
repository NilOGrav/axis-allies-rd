---
tech_id: "N.3.01"
aliases:
  - "N.3.01"
tags:
  - domain/naval
  - tier/3
  - module/core
  - type/facility
domain_code: "N"
tier: 3
domain: "Naval"
name: "Naval Research Laboratory"
type: "Facility"
module: "CORE"
category: "RCENTRE"
path:
  - "NUCLEAR"
  - "SUBS"
  - "CARRIER"
  - "PRODUCTION"
  - "BATTLESHIP"
  - "BUNKER"
unit_id:
  - "Research Centre"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "N.2.01"
      - "N.2.02"
      - "N.2.03"
      - "N.2.04"
    via: "any member of Naval tier 2"
---

# N.3.01 Naval Research Laboratory

## Description

You now have developed the Naval Research Laboratory and may place it in one of your original territories. One time bonus: during the mobilization phase in which you build your Naval Research Centre you may also deploy one naval unit of your choice for free.

## Flavour text

Enables Research for Sea Units and Naval bases

## Dependencies

### Requirement group 1 — any one

*any member of Naval tier 2*

- [[N.2.01 Advanced Submarine Hulls]]
- [[N.2.02 Advanced ASW]]
- [[N.2.03 Torpedos]]
- [[N.2.04 Gatekeeper systems]]
