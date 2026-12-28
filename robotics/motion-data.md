---
layout: concept
areas: [robotics]
title: Motion data
---

[Whole-body motion](../whole-body-motion/) policies learn from recordings of people:

- [LAFAN1][lafan1-2020] is small, 4.6 hours, and many papers test on it.
- [AMASS][amass-2019] puts many existing datasets into one format, more than 40 hours at its release.
- [BONES-SEED][bones-seed-2026] is the largest here, about 288 hours, half of it mirrored, and comes ready for the Unitree G1. It is free only for non-commercial research and small companies.
- **Ordinary video** works too: [GVHMR][gvhmr-2024] recovers how a person moved. The result is often stored as [SMPL-X][smplx-2019], a short list of numbers that describes a 3D body.

A robot is not shaped like a person, so the motion must be converted first, which is called retargeting. [GMR][gmr-2025] does this in real time, and shows that errors here, such as sliding feet, can make the trained policy fail. [UMR][umr-2026] learns which points on the robot and the person match, so nobody has to pair them by hand.

{% include refs.md %}
