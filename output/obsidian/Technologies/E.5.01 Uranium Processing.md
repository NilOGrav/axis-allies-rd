---
tech_id: "E.5.01"
aliases:
  - "E.5.01"
tags:
  - domain/energy
  - tier/5
  - module/nuclear
  - type/facility
domain_code: "E"
tier: 5
domain: "Energy"
name: "Uranium Processing"
type: "Facility"
module: "NUCLEAR"
category: "KEYSTONE"
path:
  - "NUCLEAR"
  - "TANK"
unit_id:
  - "Nuclear Reactor"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "E.4.01"
---

# E.5.01 Uranium Processing

## Description

You are now able to build Nuclear Reactors. A Nuclear Power Plant in the same territory produces +2 IPC per turn.

## Dependencies

### Requirement group 1 — required

- [[E.4.01 Reactor Engineering]]
