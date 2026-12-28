---
layout: concept
areas: [robotics]
title: Whole-body motion
---

A humanoid also has to control its whole body, usually by [imitating people](../motion-data/). [BeyondMimic][beyondmimic-2025] learned cartwheels, spin-kicks and sprinting with one setup. [SONIC][sonic-2025] showed that more data and compute give better motion, but trained for a week on 128 GPUs.

Newer methods need far less:

- [SuperMimic][supermimic-2026] practises inside a learned [world model](../world-models/), and after 3 hours on one GPU fails on fewer motions than SONIC.
- [MimicNow][mimicnow-2026] also picks out the motions it still fails and practises those, for 15 minutes on one GPU.
- [∇PO][nablapo-2026] gets its corrections directly from the [simulator](../simulators/), and on a small test matches SuperMimic's 3 hours in about 5 minutes.

These three were scored in simulation, on one robot and on motions they had trained on, so the results do not show how they handle new ones.

A policy usually works only on the robot it was trained for. [CanonMimic][canonmimic-2026] trains on many robots at once and, in simulation, follows 94% of new motions on 16 humanoids it never saw.

{% include refs.md %}
