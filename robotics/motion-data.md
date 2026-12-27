---
layout: concept
areas: [robotics]
title: Motion data
---

The policies in [Whole-body motion](../whole-body-motion/) learn from recordings of people. [LAFAN1][lafan1-2020] is small, 4.6 hours from five people, and many papers test on it; the 40 motions ∇PO was tested on come from it. [AMASS][amass-2019] puts many existing datasets into one format: 15 of them, more than 40 hours in all, when it came out in 2019, and more since. [BONES-SEED][bones-seed-2026] has about 288 hours from 522 people, with half the motions made by flipping the others left to right, and comes already converted for the Unitree G1; the 129,514 motions that SuperMimic and SONIC were tested on come from it. It is free only for non-commercial academic research and for companies with less than $1 million in yearly revenue.

Motion can also come from ordinary video: [GVHMR][gvhmr-2024] recovers how a person moved, including their path through the world. A common format for the result is [SMPL-X][smplx-2019]: a short list of numbers for the person's shape and pose, from which it builds a 3D body with hands and a face.

A robot has other proportions and joints than a person, so the motion has to be converted first, which is called retargeting. [GMR][gmr-2025] does this in real time on a CPU, for more than 15 humanoids. Its authors show that errors left at this step, such as feet that slide along the ground, can make the trained policy fail more often, most of all on some fast or long motions. [UMR][umr-2026] learns which points on the robot's surface match which points on the person's, so nobody has to specify the pairs by hand.

{% include refs.md %}
