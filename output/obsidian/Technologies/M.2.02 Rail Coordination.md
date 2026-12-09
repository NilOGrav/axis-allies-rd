---
tech_id: "M.2.02"
aliases:
  - "M.2.02"
tags:
  - domain/manufacturing
  - tier/2
  - module/core
  - type/base
domain_code: "M"
tier: 2
domain: "Manufacturing"
name: "Rail Coordination"
type: "Base"
module: "CORE"
category: "KEYSTONE"
path:
  - "RAIL"
  - "PRODUCTION"
unit_id:
  - "Rails"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "M.1.04"
      - "M.1.05"
---

# M.2.02 Rail Coordination

## Description

You are now able to build Railways: during you mobilization phase you can deploy land units in all rail-connected territories of any Industrial Complex (respecting their max placement rules). One Railway section costs 2 IPC and counts as base.

## Flavour text

Mobility bump.

## Dependencies

### Requirement group 1 — any one

- [[M.1.04 Lendlease]]
- [[M.1.05 Supply Chain Optimization]]
