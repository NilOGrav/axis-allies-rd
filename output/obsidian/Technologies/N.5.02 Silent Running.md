---
tech_id: "N.5.02"
aliases:
  - "N.5.02"
tags:
  - domain/naval
  - tier/5
  - module/core
  - type/upgrade
domain_code: "N"
tier: 5
domain: "Naval"
name: "Silent Running"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "SUBS"
unit_id:
  - "Submarines"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "N.4.01"
  - group: 2
    mode: "required"
    alternatives:
      - "E.4.01"
---

# N.5.02 Silent Running

## Description

In your first sea battle of your turn your submarines may ignore the effects of an enemy destroyer.

## Flavour text

Limited stealth by nuclear propulsion.

## Dependencies

### Requirement group 1 — required

- [[N.4.01 Submarine Fleet Coordination]]

### Requirement group 2 — required

- [[E.4.01 Reactor Engineering]]
