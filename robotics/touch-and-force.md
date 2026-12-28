---
layout: concept
areas: [robotics]
title: Touch and force
---

A camera does not show how hard a robot is pushing, and wiping or inserting fails when the push is too hard or too soft.

- [ACP][acp-2025] learns from demonstrations when the arm should be stiff and when it should give way. At flipping objects upright it succeeded 96% of the time, against 23% with one fixed softness.
- [UMI-FT][umi-ft-2026] puts a small force sensor on each finger of a handheld gripper, so people can record force without a robot. A policy trained on recordings from 15 places worked in a new one 20 times out of 20, against 4 for one trained only in the lab.
- [CR-DAgger][cr-dagger-2025] improves a policy that already works some of the time: it keeps running while a person nudges the robot, and a small added network learns the nudges. With 50 to 100 corrections, flipping books went from 40% to 100%.

Each policy was trained for a single task, so the results do not show how they handle a new one.

{% include refs.md %}
