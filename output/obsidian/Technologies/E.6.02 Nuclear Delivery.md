---
tech_id: "E.6.02"
aliases:
  - "E.6.02"
tags:
  - domain/energy
  - tier/6
  - module/nuclear
  - type/unit
domain_code: "E"
tier: 6
domain: "Energy"
name: "Nuclear Delivery"
type: "Unit"
module: "NUCLEAR"
category: ""
path:
  - "NUCLEAR"
unit_id:
  - "Nukes"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "E.5.02"
      - "E.5.03"
---

# E.6.02 Nuclear Delivery

## Description

You can now produce Nukes. Nukes are launched from Rocket Sites (or eligible equivalent). Nukes have Atomic Delivery. Nukes are destroyed upon arrival. Nukes cost 15 IPC.

## Flavour text

Nuclear warhead capability on rockets.

## Dependencies

### Requirement group 1 — any one

- [[E.5.02 Rocket Development Program]]
- [[E.5.03 Strategic Payload Integration]]
