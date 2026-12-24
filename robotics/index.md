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

That scale is expensive: SONIC trained for a week on 128 GPUs. [SuperMimic][supermimic-2026] first learns to predict how the robot will move, then improves the policy inside those predictions. After 3 hours on one GPU it scores higher than SONIC. [MimicNow][mimicnow-2026] also uses the predictions to find the motions the policy still fails, and practises those: 15 minutes of training, and none of 129,514 motions fails. [∇PO][nablapo-2026] learns no predictor and takes the gradients from the simulator itself. On a set of 40 motions, it needs about 5 minutes to reach the score SuperMimic reports after 3 hours. All three train on one robot, the Unitree G1, and are scored on the motions they trained on.

A policy usually works only on the robot it was trained for. [CanonMimic][canonmimic-2026] first gives every robot's observations and actions the same physical meaning. In simulation, it then follows 94% of motions on 16 humanoids it never trained on.

## Motion data

These policies learn from recordings of people. [LAFAN1][lafan1-2020] is small, 4.6 hours from five people, and is often the first test. [AMASS][amass-2019] puts 15 older datasets into one format, more than 40 hours in all. [BONES-SEED][bones-seed-2026] has about 288 hours from 522 people, half of it mirrored copies, and comes already converted for the Unitree G1. It is free only for academic research and small companies.

Motion can also come from ordinary video: [GVHMR][gvhmr-2024] recovers how a person moved, including their path through the world. A common way to write the result down is [SMPL-X][smplx-2019], a model that turns a short list of numbers into a 3D body with hands and a face.

A robot has other proportions and joints than a person, so the motion has to be converted first, which is called retargeting. [GMR][gmr-2025] does this in real time on a CPU, for more than 15 humanoids. Its authors show that errors left at this step make the trained policy less robust, most of all on fast or long motions. [UMR][umr-2026] learns which points on the robot's surface match which points on the person's, so nobody has to specify the pairs by hand.

## Simulators

Training happens in simulation, with thousands of copies of the robot at once. [MuJoCo][mujoco-2012] is the physics engine behind much of this work. [mjlab][mjlab-2026] runs its GPU version and installs with one command; SuperMimic and CanonMimic train in it. [Isaac Lab][isaac-lab-2025] is NVIDIA's and also renders realistic images; SONIC trained in it. [NablaEngine][nablaengine-2026] keeps MuJoCo's physics and also computes how a small change in an action changes what follows. These are the gradients ∇PO learns from.

{% include refs.md %}
