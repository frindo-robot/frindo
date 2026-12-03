# ROS 2 robot for less: Raspberry Pi Zero 2 W

Get Frindo running ROS 2 on a Raspberry Pi Zero 2 W instead of a Raspberry Pi 5. The Zero 2 W
costs a fraction as much, and it runs the same software: Ubuntu, ROS 2 Jazzy and the same driver for
Motion Core MC1. You drive the robot from your computer's keyboard, then from a game controller,
and then add a camera and watch what the robot sees.

It is a real ROS 2 robot, and everything you learn carries straight over to a bigger one. But the
Zero 2 W is a small computer, and it can't do everything a Pi 5 can. Read what it can't do before
you buy.

[![Frindo with a Raspberry Pi Zero 2 W and ZeroCam on its top deck](../../guide-images/thumbs/41.jpg)](../../guide-images/41.jpg) [![Close-up of the Pi Zero 2 W and ZeroCam on the deck](../../guide-images/thumbs/42.jpg)](../../guide-images/42.jpg)

## What the Zero 2 W can and can't do

Everything in this section was measured on a Frindo running all three parts of this project.

| | Pi Zero 2 W | Pi 5 ([ROS 2 robot](../ros2/README.md)) |
|---|---|---|
| Drive from a keyboard | ✅ | ✅ |
| Drive from a game controller | ✅ | ✅ |
| Live camera view | ✅ 15 frames a second, with a cheaper, lower-resolution camera | ✅ 15 frames a second |
| Mapping and navigation (SLAM, Nav2) | ❌ Not enough memory to run them on the robot | ✅ With 8 GB |
| Memory | 512 MB, of which about 410 MB is left for programs | 4 GB or 8 GB |
| Wi-Fi | 2.4 GHz only | 2.4 GHz and 5 GHz |
| Time to install the software | About 2 hours, mostly left running by itself | About an hour |

**Memory is what limits it.** With everything in this project running at once (the driver, the
game controller, the camera and the connection to Foxglove), the Zero 2 W still has about 140 MB of
memory to spare, and drove as smoothly as a Pi 5 through an hour-long test. But there is not room
for much more. It also needs some extra memory set up: a **swap file** on the microSD card for the
installs, and **zram**, which squeezes memory to make room and keeps the robot responsive while it
runs. Part 1 shows you how to set up both.

**When to choose the Pi 5 instead:** if you want to go on to mapping and navigation, or run your own
programs on the robot alongside the driver. Everything except the Pi, the camera, their mounts and
two cables carries straight over, so you can start here and move up later.

## The parts

| Part | You add | You end up with |
|---|---|---|
| [Part 1: drive it from a keyboard](part-1-teleop.md) | A Raspberry Pi Zero 2 W | A ROS 2 robot you drive from your computer's keyboard |
| [Part 2: add a game controller](part-2-game-controller.md) | A PlayStation DualSense controller | Smooth, proportional driving, with a safety button you hold to drive |
| [Part 3: add a camera](part-3-camera.md) | A ZeroCam | A live view from the robot on your computer |

Each part has its own parts list, so you only buy what you need for the part you are on.

## Before you start

- **Build the chassis first.** Follow the [chassis build guide](../../BUILD.md) to the end of
  step 14, so MC1 is configured and saved.
- **You don't need to know ROS 2 or Linux.** Every command is given in full. You type them into a
  terminal on your computer, which is connected to the Raspberry Pi over Wi-Fi. Copy them exactly:
  Linux cares about capitals and spaces.
- **You need a 2.4 GHz Wi-Fi network** that both your computer and the robot can join. Most home
  routers provide one alongside 5 GHz, often under the same name.

## The software

| Piece | What it does |
|---|---|
| [Ubuntu Server 24.04](https://ubuntu.com/download/raspberry-pi) | The operating system on the Raspberry Pi |
| [ROS 2 Jazzy](https://docs.ros.org/en/jazzy/) | The robotics framework. Jazzy is the version made for Ubuntu 24.04 |
| [`orcp-ros2`](https://github.com/orcp-protocol/orcp-ros2) | The driver that connects ROS 2 to MC1. It is open source under the MIT licence |
| [`orcp`](https://github.com/orcp-protocol/orcp-python) | The Python library the driver uses to talk to MC1 |
| [Files for the ROS 2 projects](../ros2/files) | Shared with the Pi 5 project: helper scripts, and the game controller launch file and settings |

All of it is free.
