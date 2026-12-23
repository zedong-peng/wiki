---
layout: topic
area: robotics
title: Robotics
---

## Vision-language-action models

Take a model that understands images and text, and train it further to output a robot's actions: this is a VLA. [OpenVLA][openvla-2024] is open source, with 7 billion parameters, trained on 970,000 demonstrations from real robots. [GR00T N1][groot-n1-2025] is for humanoid robots and has two parts: one takes in the scene and the instruction, the other produces motion in real time.

The hard part is working in a new place. [π0.5][pi05-2025] trains on data from several robots mixed with web data, and can tidy kitchens and bedrooms in homes it has never been in.

## World models

A world model first learns to predict what will happen next, then decides how to move. [V-JEPA 2][vjepa2-2025] watched over a million hours of internet video, then less than 62 hours of robot video, and could make robot arms pick up and place objects in labs it had never seen. [DreamZero][dreamzero-2026] predicts video and actions together, and generalises to new tasks and places more than twice as well as the best VLAs of its time.

## Whole-body motion

A humanoid also has to control its whole body, usually by imitating people. [BeyondMimic][beyondmimic-2025] learned aerial cartwheels, spin-kicks and sprinting with a single setup, and can combine them for things it never practised. [SONIC][sonic-2025] relies on scale: 700 hours of motion capture and up to 42 million parameters. More data and compute give better motion, and it can follow movements it has not seen.

{% include refs.md %}
