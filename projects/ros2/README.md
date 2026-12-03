# ROS 2 robot

Turn the Frindo chassis into a robot that runs [ROS 2](https://docs.ros.org/en/jazzy/), the
software framework most robotics courses and research labs use. A Raspberry Pi 5 on the deck runs
ROS 2 and talks to Motion Core MC1 over USB. MC1 does the motor control and works out where the
robot has gone, and ROS 2 sees a standard robot: speed commands in, position out.

The project comes in three parts. Each part adds one thing and ends with something that works, so
you can stop after any of them.

| Part | You add | You end up with |
|---|---|---|
| [Part 1: drive it from a keyboard](part-1-teleop.md) | A Raspberry Pi 5 | A ROS 2 robot you drive from your computer's keyboard |
| [Part 2: add a game controller](part-2-game-controller.md) | A PlayStation DualSense controller | Smooth, proportional driving, with a safety button you hold to drive |
| [Part 3: add a camera](part-3-camera.md) | A Raspberry Pi camera | A live view from the robot on your computer |

Each part has its own parts list, so you only buy what you need for the part you are on.

> [!TIP]
> **On a budget?** [ROS 2 robot for less](../ros2-zero/README.md) builds the same robot on a
> Raspberry Pi Zero 2 W, and says up front what it can't do.

## Before you start

- **Build the chassis first.** Follow the [chassis build guide](../../BUILD.md) to the end of
  step 14, so MC1 is configured and saved.
- **You don't need to know ROS 2 or Linux.** Every command is given in full. You type them into a
  terminal on your computer, which is connected to the Raspberry Pi over Wi-Fi. Copy them exactly:
  Linux cares about capitals and spaces.
- **You need a Wi-Fi network** that both your computer and the robot can join.

## The software

| Piece | What it does |
|---|---|
| [Ubuntu Server 24.04](https://ubuntu.com/download/raspberry-pi) | The operating system on the Raspberry Pi |
| [ROS 2 Jazzy](https://docs.ros.org/en/jazzy/) | The robotics framework. Jazzy is the version made for Ubuntu 24.04 |
| [`orcp-ros2`](https://github.com/orcp-protocol/orcp-ros2) | The driver that connects ROS 2 to MC1. It is open source under the MIT licence |
| [`orcp`](https://github.com/orcp-protocol/orcp-python) | The Python library the driver uses to talk to MC1 |
| [Files for this project](files) | A launch file and settings for the game controller, and two small helper scripts |

All of it is free.
