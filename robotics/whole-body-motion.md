---
layout: concept
areas: [robotics]
title: Whole-body motion
---

A humanoid also has to control its whole body, usually by [imitating people](../motion-data/). [BeyondMimic][beyondmimic-2025] learned aerial cartwheels, spin-kicks and sprinting with a single setup, and can combine them for things it never practised. [SONIC][sonic-2025] relies on scale: 700 hours of motion capture and up to 42 million parameters. More data and compute give better motion, and it can follow movements it has not seen.

That scale is costly: SONIC trained for a week on 128 GPUs. [SuperMimic][supermimic-2026] learns a [world model](../world-models/) of the robot and trains the policy, the network that controls the robot, inside its predictions. After 3 hours on one GPU it fails on 25 of 129,514 motions, and SONIC on 179. [MimicNow][mimicnow-2026] also uses its world model to find the motions the policy still fails, and practises those: after 15 minutes on one GPU, its authors report no failures. [∇PO][nablapo-2026] needs no world model to improve the policy: its [simulator](../simulators/) works out directly how a small change in an action changes what follows. On a small set of 40 motions, it takes about 5 minutes to reach the score SuperMimic reports for 3 hours on that same set. These scores all come from simulation, on one robot, the Unitree G1, and on the motions each policy trained on, so they do not show how well it follows a new one.

A policy usually works only on the robot it was trained for, partly because the same output can turn a joint a little on one robot and a lot on another. [CanonMimic][canonmimic-2026] makes these numbers mean the same thing on every robot, and trains on 15 existing humanoids and 285 generated variations of them. In simulation, it follows on average 94% of new motions on 16 humanoids it never trained on.

{% include refs.md %}
