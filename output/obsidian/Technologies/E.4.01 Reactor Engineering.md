---
tech_id: "E.4.01"
aliases:
  - "E.4.01"
tags:
  - domain/energy
  - tier/4
  - module/core
  - type/upgrade
domain_code: "E"
tier: 4
domain: "Energy"
name: "Reactor Engineering"
type: "Upgrade"
module: "CORE"
category: "KEYSTONE"
path:
  - "NUCLEAR"
  - "TANK"
unit_id: []
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "E.3.01"
  - group: 2
    mode: "required"
    alternatives:
      - "E.2.02"
---

# E.4.01 Reactor Engineering

## Description

Tanks move +1.

## Flavour text

Required for Atomic Program & Nuclear Subs.

## Dependencies

### Requirement group 1 — required

- [[E.3.01 Energy & Physics Institute]]

### Requirement group 2 — required

- [[E.2.02 Reactor Theory]]

## Remarks

Nuclear Power Plant?
