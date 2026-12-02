# ROS 2 robot, part 3: add a camera

In this part you fit a Raspberry Pi camera to the front of the deck, and watch a live picture from
the robot on your computer while you drive it with the game controller.

The picture is shown in [Foxglove](https://foxglove.dev), a free tool for looking at what a ROS 2
robot is doing. It runs on your computer and connects to the robot over Wi-Fi. Once it is set up,
you can use it to look at any of the robot's ROS 2 topics, not just the camera.

Allow an hour and a half. About half an hour of that is the Pi building the camera software, which
it does on its own.

- [What you need](#what-you-need)
- [Step 1: Fit the camera](#step-1-fit-the-camera)
- [Step 2: Install the camera software](#step-2-install-the-camera-software)
- [Step 3: Check the camera](#step-3-check-the-camera)
- [Step 4: Watch the picture in Foxglove](#step-4-watch-the-picture-in-foxglove)
- [If something doesn't work](#if-something-doesnt-work)

---

## What you need

You need a Frindo finished up to the end of [part 2](part-2-game-controller.md).

### Parts to print

| Part | File | Qty | PLA | Time |
|---|---|---|---|---|
| Raspberry Pi camera mount | `accessories/Pi Camera Mount.stl` | 1 | 6 g | 18 min |

### Parts to buy

| Item | Qty | Step |
|---|---|---|
| [Raspberry Pi Camera Module 3 Wide](https://www.raspberrypi.com/products/camera-module-3/) | 1 | 1 |
| 200 mm Raspberry Pi 5 camera cable. The Pi 5 uses a smaller camera connector than earlier Pis, so the cable that comes with the camera does not fit it | 1 | 1 |
| M3 x 10 mm screws, M3 washers and M3 nuts, to fix the camera mount to the deck | 4 of each | 1 |
| M2 x 10 mm screws, M2 washers and M2 nuts, to fix the camera to its mount | 4 of each | 1 |

### You will also need

- The [Foxglove](https://foxglove.dev/download) desktop app on your computer. It is free for
  personal and educational use, but needs an account.

---

## Step 1: Fit the camera

Shut the Pi down and unplug the battery for this step.

1. **Fit the mount.** Fix the camera mount at the front edge of the deck with four M3 x 10 mm
   screws, with an M3 washer and nut on each under the deck.
2. **Fit the camera** to its mount with four M2 x 10 mm screws, washers and nuts, with the lens
   facing forward.
3. **Connect the camera cable.** The narrow end goes to the Pi and the wide end to the camera. On
   each connector, lift the latch, push the cable fully in, and close the latch. Use the Pi's camera
   connector nearest the Ethernet port.

The cable only works one way round. If the camera is not found later, check that the cable is the
right way round and fully home at both ends.

[![The camera on its mount, with washers and nuts visible under the deck](../../guide-images/thumbs/29.jpg)](../../guide-images/29.jpg) [![Close-up of the camera and Raspberry Pi on the deck](../../guide-images/thumbs/32.jpg)](../../guide-images/32.jpg)

---

## Step 2: Install the camera software

Plug the battery in, switch on, and log in to the Pi.

**Give yourself permission to use the camera.** Without this, the camera software stops with
`Permission denied` and `no cameras available`, even though the camera is connected:

```bash
sudo usermod -aG video $USER
sudo reboot
```

Wait a minute, then log in again.

**Install the bridge that Foxglove connects to:**

```bash
sudo apt install -y ros-jazzy-foxglove-bridge
```

**Build the camera software.** The Pi 5's camera needs Raspberry Pi's own camera software, which
Ubuntu doesn't include, so a script downloads and builds it. This takes 20 to 30 minutes.

First update the Frindo files, so you have the script:

```bash
cd ~/frindo && git pull && cd ~
```

Then start the build inside `tmux`, a tool that keeps it running if your connection to the Pi
drops:

```bash
tmux
sudo bash ~/frindo/projects/ros2/files/frindo_camera_build.sh
```

It works through five stages and ends with `Done`. If you lose the connection part way through,
log in again and type `tmux attach` to get back to it. When it has finished, type `exit` to leave
`tmux`.

> [!NOTE]
> If it stops with `Could not resolve host: github.com`, the Pi lost its internet connection for a
> moment. Run the same `sudo bash` command again: it carries on from where it got to.

> [!NOTE]
> Why not the standard ROS 2 camera package, `camera_ros`? On Ubuntu 24.04 on a Pi 5 it can't find
> the camera, because it expects a newer Linux kernel than Ubuntu 24.04 has. Frindo's own camera
> program, `frindo_camera.py`, uses Raspberry Pi's software instead.

---

## Step 3: Check the camera

First check that Raspberry Pi's software can see the camera:

```bash
env -u LD_LIBRARY_PATH rpicam-hello --list-cameras
```

It should list one camera, such as `imx708_wide`. The `env -u LD_LIBRARY_PATH` part stops it
picking up the ROS 2 camera library, which would make it fail.

Now start Frindo's camera program on its own:

```bash
python3 ~/frindo/projects/ros2/files/frindo_camera.py
```

It should print `Camera started` and keep running. In a second terminal, check that pictures are
arriving:

```bash
ros2 topic hz /camera/image/compressed
```

This shows how many pictures arrive per second, which should be about 15. Press Ctrl-C in both
terminals.

---

## Step 4: Watch the picture in Foxglove

Start everything, with the camera this time:

```bash
ros2 launch ~/frindo/projects/ros2/files/frindo_gamepad.launch.py camera:=true
```

Wait until the motors have switched on, after about 5 seconds. Then, on your computer:

**1. Connect Foxglove to the robot.**

1. Open the Foxglove desktop app and sign in.
2. Open Foxglove's main menu and choose **Open connection**. (The first screen may also show
   buttons for opening files or sample data. Ignore those.)
3. Choose **Foxglove WebSocket**. Don't choose Rosbridge, which is a different kind of connection.
4. In the address box, enter `ws://frindo.local:8765` and click **Open**.

Foxglove shows that it is connected, and the robot's terminal prints a line for each topic it
offers to Foxglove, such as `Advertising new channel 12 for topic "/camera/image/compressed"`.

**2. Show the camera picture.**

1. Add a panel and choose **Image**.
2. Open the panel's settings, and set the topic to `/camera/image/compressed`.

You should now see what the robot sees. Drive it with the controller and watch the picture.

**3. If the picture is upside down**, it depends on which way round the camera sits in its
mount. Fix it in the same Image panel settings, under **Transformations**: turn on **Flip
vertical**. Then hold something with writing on it in front of the camera. If the writing reads
backwards, turn on **Flip horizontal** too. Foxglove remembers these settings for next time.

The robot sends **compressed** JPEG pictures, which use only a small part of the Wi-Fi network's
capacity: about 2.6 Mbit/s at the standard size of 640 x 480 and 15 pictures a second.

Use the desktop app rather than Foxglove's website: the website runs over a secure connection, and
browsers block it from connecting to the robot's plain `ws://` address.

---

## If something doesn't work

| What you see | What to do |
|---|---|
| `Permission denied` on `/dev/media0` and the others, then `no cameras available` | You are not in the `video` group yet. See the end of step 2, and reboot |
| `rpicam-hello` lists no cameras | Shut down, check the cable is the right way round and fully home at both ends, and that it is in the connector nearest the Ethernet port |
| `rpicam-hello: command not found`, or `frindo_camera.py` says `rpicam-vid not found` | The camera build in step 2 has not finished. Run it again |
| `rpicam-hello` fails with `undefined symbol` | You left out `env -u LD_LIBRARY_PATH` at the start of the command |
| `frindo_camera.py` keeps saying `The camera stopped, restarting it` | Check `rpicam-hello` lists the camera. The camera's own error messages are in `/tmp/frindo_camera.log` |
| Foxglove cannot connect | Use **Open connection** from Foxglove's main menu, choose **Foxglove WebSocket**, and check the address is exactly `ws://frindo.local:8765`. Check the launch command included `camera:=true`, and that your computer is on the same Wi-Fi network as the robot. If `frindo.local` does not work, use the Pi's address instead |
| The picture is upside down | Flip it in the Image panel's settings. See step 4 |
| The picture is jerky or lags behind | Move closer to the Wi-Fi router. Check nothing else on the network is streaming video |
| The robot stops when you are watching the picture | Driving does not use Wi-Fi, so this is not the camera. See the table at the end of [part 2](part-2-game-controller.md#if-something-doesnt-work) |
