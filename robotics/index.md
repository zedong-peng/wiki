---
layout: topic
area: robotics
title: Robotics
---

Getting a robot to act reliably in the physical world combines perception, motion control, simulation and force feedback.

## Vision-language-action models {#vla}

Take a model that understands images and text, and train it further to output a robot's actions: this is a VLA. [OpenVLA][openvla-2024] is open source, with 7 billion parameters, trained on 970,000 demonstrations from real robots. [GR00T N1][groot-n1-2025] is for humanoid robots and has two parts: one takes in the scene and the instruction, the other produces motion in real time.

The hard part is working in a new place. [π0.5][pi05-2025] trains on data from several robots mixed with web data, and can tidy kitchens and bedrooms in homes it has never been in.

## World models {#world-models}

A world model first learns to predict what will happen next, then decides how to move. [V-JEPA 2][vjepa2-2025] watched over a million hours of internet video, then less than 62 hours of robot video, and could make robot arms pick up and place objects in labs it had never seen. [DreamZero][dreamzero-2026] predicts video and actions together, and generalises to new tasks and places more than twice as well as the best [VLAs](#vla) of its time.

## Whole-body motion {#whole-body-motion}

A humanoid also has to control its whole body, usually by [imitating people](#motion-data). [BeyondMimic][beyondmimic-2025] learned cartwheels, spin-kicks and sprinting with one setup. [SONIC][sonic-2025] showed that more data and compute give better motion, but trained for a week on 128 GPUs.

Newer methods need far less:

- [SuperMimic][supermimic-2026] practises inside a learned [world model](#world-models), and after 3 hours on one GPU fails on fewer motions than SONIC.
- [MimicNow][mimicnow-2026] also picks out the motions it still fails and practises those, for 15 minutes on one GPU.
- [∇PO][nablapo-2026] gets its corrections directly from the [simulator](#simulators), and on a small test matches SuperMimic's 3 hours in about 5 minutes.

These three were scored in simulation, on one robot and on motions they had trained on, so the results do not show how they handle new ones.

A policy usually works only on the robot it was trained for. [CanonMimic][canonmimic-2026] trains on many robots at once and, in simulation, follows 94% of new motions on 16 humanoids it never saw.

## Motion data {#motion-data}

[Whole-body motion](#whole-body-motion) policies learn from recordings of people:

- [LAFAN1][lafan1-2020] is small, 4.6 hours, and many papers test on it.
- [AMASS][amass-2019] puts many existing datasets into one format, more than 40 hours at its release.
- [BONES-SEED][bones-seed-2026] is the largest here, about 288 hours, half of it mirrored, and comes ready for the Unitree G1. It is free only for non-commercial research and small companies.
- **Ordinary video** works too: [GVHMR][gvhmr-2024] recovers how a person moved. The result is often stored as [SMPL-X][smplx-2019], a short list of numbers that describes a 3D body.

A robot is not shaped like a person, so the motion must be converted first, which is called retargeting. [GMR][gmr-2025] does this in real time, and shows that errors here, such as sliding feet, can make the trained policy fail. [UMR][umr-2026] learns which points on the robot and the person match, so nobody has to pair them by hand.

## Simulators {#simulators}

Training happens in simulation, with thousands of copies of the robot at once. Much of the work in [whole-body motion](#whole-body-motion) uses [MuJoCo][mujoco-2012], a physics engine: the program that computes how bodies move and collide. [mjlab][mjlab-2026] is a toolkit for training robots on MuJoCo's GPU version, and installs with one command; SuperMimic and CanonMimic train in it. [Isaac Lab][isaac-lab-2025] is NVIDIA's toolkit for the same job and also renders realistic images; SONIC trained in it. [NablaEngine][nablaengine-2026] follows MuJoCo's physics and also computes gradients: how much a small change in an action changes what follows. ∇PO uses them to improve its policy.

## Reward design {#reward-design}

A robot policy learns from a reward, and writing a good one takes trial and error. [BIRD][bird-2026], from Anthropic, compares methods that let a language model write and revise rewards, in one codebase with matched budgets: most tie, a few simple choices beat them all, and high scores often came from unnatural behaviour ([notes](bird/)). Agents [improve their own code](../agents/self-improvement/) in a similar way.

## Touch and force {#touch-and-force}

A camera does not show how hard a robot is pushing, and wiping or inserting fails when the push is too hard or too soft.

- [ACP][acp-2025] learns from demonstrations when the arm should be stiff and when it should give way. At flipping objects upright it succeeded 96% of the time, against 23% with one fixed softness.
- [UMI-FT][umi-ft-2026] puts a small force sensor on each finger of a handheld gripper, so people can record force without a robot. A policy trained on recordings from 15 places worked in a new one 20 times out of 20, against 4 for one trained only in the lab.
- [CR-DAgger][cr-dagger-2025] improves a policy that already works some of the time: it keeps running while a person nudges the robot, and a small added network learns the nudges. With 50 to 100 corrections, flipping books went from 40% to 100%.

Each policy was trained for a single task, so the results do not show how they handle a new one.

{% include refs.md %}
