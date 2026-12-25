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

That scale is costly: SONIC trained for a week on 128 GPUs. [SuperMimic][supermimic-2026] learns a world model of the robot and trains the policy, the network that controls the robot, inside its predictions. After 3 hours on one GPU it fails on 25 of 129,514 motions, and SONIC on 179. [MimicNow][mimicnow-2026] also uses its world model to find the motions the policy still fails, and practises those: after 15 minutes on one GPU, its authors report no failures. [∇PO][nablapo-2026] needs no world model to improve the policy: its simulator works out directly how a small change in an action changes what follows. On a small set of 40 motions, it takes about 5 minutes to reach the score SuperMimic reports for 3 hours on that same set. These scores all come from simulation, on one robot, the Unitree G1, and on the motions each policy trained on, so they do not show how well it follows a new one.

A policy usually works only on the robot it was trained for, partly because the same output can turn a joint a little on one robot and a lot on another. [CanonMimic][canonmimic-2026] makes these numbers mean the same thing on every robot, and trains on 15 existing humanoids and 285 generated variations of them. In simulation, it follows on average 94% of new motions on 16 humanoids it never trained on.

## Motion data

These policies learn from recordings of people. [LAFAN1][lafan1-2020] is small, 4.6 hours from five people, and many papers test on it; the 40 motions ∇PO was tested on come from it. [AMASS][amass-2019] puts many existing datasets into one format: 15 of them, more than 40 hours in all, when it came out in 2019, and more since. [BONES-SEED][bones-seed-2026] has about 288 hours from 522 people, with half the motions made by flipping the others left to right, and comes already converted for the Unitree G1; the 129,514 motions above are from it. It is free only for non-commercial academic research and for companies with less than $1 million in yearly revenue.

Motion can also come from ordinary video: [GVHMR][gvhmr-2024] recovers how a person moved, including their path through the world. A common format for the result is [SMPL-X][smplx-2019]: a short list of numbers for the person's shape and pose, from which it builds a 3D body with hands and a face.

A robot has other proportions and joints than a person, so the motion has to be converted first, which is called retargeting. [GMR][gmr-2025] does this in real time on a CPU, for more than 15 humanoids. Its authors show that errors left at this step, such as feet that slide along the ground, can make the trained policy fail more often, most of all on some fast or long motions. [UMR][umr-2026] learns which points on the robot's surface match which points on the person's, so nobody has to specify the pairs by hand.

## Simulators

Training happens in simulation, with thousands of copies of the robot at once. Much of the work above uses [MuJoCo][mujoco-2012], a physics engine: the program that computes how bodies move and collide. [mjlab][mjlab-2026] is a toolkit for training robots on MuJoCo's GPU version, and installs with one command; SuperMimic and CanonMimic train in it. [Isaac Lab][isaac-lab-2025] is NVIDIA's toolkit for the same job and also renders realistic images; SONIC trained in it. [NablaEngine][nablaengine-2026] follows MuJoCo's physics and also computes gradients: how much a small change in an action changes what follows. ∇PO uses them to improve its policy.

## Reward design

A reinforcement-learning policy learns from a reward function, and writing a good one takes trial and error. [BIRD][bird-2026], from Anthropic, puts published methods that let language models write and revise rewards into one codebase with matched budgets. Most of the methods perform about the same, most design choices do not reliably help, and a few simple ones combined beat the published methods, yet higher benchmark scores did not mean the robot behaved as intended ([notes](bird/)).

{% include refs.md %}
