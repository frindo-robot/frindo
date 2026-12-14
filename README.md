# Frindo

The open robot you print yourself: a 3D-printed chassis, an exact parts list, and closed-loop motor
control with ROS 2 or Python.

[![A finished Frindo, here built as the ROS 2 robot with a Raspberry Pi and camera on its deck](guide-images/thumbs/31.jpg)](guide-images/31.jpg)

Frindo began in 2009 as an open robotics platform, with published drawings, free to download and
build yourself. This version is redrawn to print on a standard desktop 3D printer. Motion control
comes from Motion Core MC1, a commercial motor controller that handles closed-loop control, current
limiting and encoder odometry for you.

## Start here

1. **Build the chassis.** The [chassis build guide](BUILD.md) takes you from printing the parts to
   a configured robot base, in 14 steps, with its [bill of materials](BUILD.md#bill-of-materials).
2. **Choose a project.** The [Frindo projects](projects/README.md) show you what to put on the deck,
   each with its own parts list. The first is a [ROS 2 robot](projects/ros2/README.md) in three
   parts: keyboard driving, a game controller, then a camera.
3. **Share what you build.** [Contributing to Frindo](CONTRIBUTING.md) explains how to add your own
   project. It doesn't have to use the same parts as the guides.

The [3D print files](3D%20files) are STL files, plus ready-made print sets in `.3mf`.

## No printer?

The design is free to print yourself. If you don't have a 3D printer, you can send the files to a
print service, which prints the parts and posts them to you. Some also supply the other parts, or a
complete kit with Motion Core MC1, so you don't have to source everything yourself. See
[3D print services](#3d-print-services) below.

## What you need

- A desktop 3D printer. Everything prints in about 8 hours, using roughly 310 g of PLA.
  No printer? [Use a print service](#no-printer).
- A [Motion Core MC1](https://firstlayerrobotics.com/motion-core) motor controller
- Two 12 V 25D gearmotors with a 4 mm D-shaft and quadrature encoders (reference: Pololu #4885; any
  motor meeting the [drop-in spec](BUILD.md#choosing-the-gearmotors) works), and a 3S LiPo battery
- Whatever your project puts on the deck. The ROS 2 project uses a Raspberry Pi 5, and adds a
  game controller and a camera if you want them.

## Software

Frindo sends velocity commands to MC1 and gets odometry back, over the open
[ORCP](https://github.com/orcp-protocol/orcp) serial protocol. You can drive it with either of these:

- **ROS 2:** the [`orcp-ros2`](https://github.com/orcp-protocol/orcp-ros2) driver. The
  [ROS 2 project](projects/ros2/README.md) sets it up step by step.
- **Python:** the [`orcp-python`](https://github.com/orcp-protocol/orcp-python) library.

## 3D print services

Services that make the Frindo parts to order. To list one here, email
[hello@frindo.org](mailto:hello@frindo.org).

| Service | Website | Country | 3D parts | Kits |
|---|---|---|:-:|:-:|
| 3D On Demand | [3d-od.com/frindo](https://3d-od.com/frindo/?utm_source=github&utm_medium=referral&utm_campaign=frindo-kits) | United Kingdom | ✓ | ✓ |

## Licence

The robot's design files and this documentation are released under
[CC BY-SA 4.0](LICENSE). You may modify, print and sell them, as long as you give credit and share
your changes under the same licence. The image script, `make-guide-images.py`, is under the MIT
licence, as stated in the file, as are the scripts and launch files in
[`projects/ros2/files`](projects/ros2/files).

To give credit, use: *Frindo by Jonathan Luke, [frindo.org](https://frindo.org)*.

This does not cover:

- **Motion Core MC1**, which is a commercial product and is not open source.
- **The Frindo name.** Frindo™ is a trade mark of Jonathan Luke. If you sell or publish your own
  version, please give it a different name.

## More

[frindo.org](https://frindo.org) · [hello@frindo.org](mailto:hello@frindo.org)
