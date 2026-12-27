---
layout: concept
areas: [robotics]
title: Vision-language-action models
---

Take a model that understands images and text, and train it further to output a robot's actions: this is a VLA. [OpenVLA][openvla-2024] is open source, with 7 billion parameters, trained on 970,000 demonstrations from real robots. [GR00T N1][groot-n1-2025] is for humanoid robots and has two parts: one takes in the scene and the instruction, the other produces motion in real time.

The hard part is working in a new place. [π0.5][pi05-2025] trains on data from several robots mixed with web data, and can tidy kitchens and bedrooms in homes it has never been in.

{% include refs.md %}
