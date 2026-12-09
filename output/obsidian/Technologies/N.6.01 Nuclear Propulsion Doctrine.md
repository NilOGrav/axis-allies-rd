---
tech_id: "N.6.01"
aliases:
  - "N.6.01"
tags:
  - domain/naval
  - tier/6
  - module/core
  - type/upgrade
domain_code: "N"
tier: 6
domain: "Naval"
name: "Nuclear Propulsion Doctrine"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "SUBS"
unit_id:
  - "Submarines"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "N.5.02"
      - "N.5.01"
  - group: 2
    mode: "required"
    alternatives:
      - "E.4.01"
---

# N.6.01 Nuclear Propulsion Doctrine

## Description

Submarines may move +2.

## Flavour text

Strategic mobility.

## Dependencies

### Requirement group 1 — any one

- [[N.5.02 Silent Running]]
- [[N.5.01 Mobile submarines]]

### Requirement group 2 — required

- [[E.4.01 Reactor Engineering]]
