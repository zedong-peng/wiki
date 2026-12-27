---
layout: concept
areas: [robotics]
title: Simulators
---

Training happens in simulation, with thousands of copies of the robot at once. Much of the work in [Whole-body motion](../whole-body-motion/) uses [MuJoCo][mujoco-2012], a physics engine: the program that computes how bodies move and collide. [mjlab][mjlab-2026] is a toolkit for training robots on MuJoCo's GPU version, and installs with one command; SuperMimic and CanonMimic train in it. [Isaac Lab][isaac-lab-2025] is NVIDIA's toolkit for the same job and also renders realistic images; SONIC trained in it. [NablaEngine][nablaengine-2026] follows MuJoCo's physics and also computes gradients: how much a small change in an action changes what follows. ∇PO uses them to improve its policy.

{% include refs.md %}
