# ROS 2 robot for less, part 3: add a camera

In this part you fit a small, low-cost camera to the front of the deck, and watch a live picture from
the robot on your computer while you drive it with the game controller.

The picture is shown in [Foxglove](https://foxglove.dev), a free tool for looking at what a ROS 2
robot is doing. It runs on your computer and connects to the robot over Wi-Fi. Once it is set up,
you can use it to look at any of the robot's ROS 2 topics, not just the camera.

Allow two hours. About an hour of that is the Pi building the camera software, which it does on
its own.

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

Nothing, if you printed the Pi ZeroCam mount in part 1. It already has the stand for the camera.

If you used the plain Pi Zero mount in part 1, print the Pi ZeroCam mount now. It replaces the plain
one.

| Part | File | Qty | PLA | Time |
|---|---|---|---|---|
| Pi ZeroCam mount, only if you don't have one | `accessories/Pi ZeroCam Mount.stl` | 1 | 7.5 g | 25 min |

### Parts to buy

| Item | Qty | Step |
|---|---|---|
| [ZeroCam](https://thepihut.com/products/zerocam-camera-for-raspberry-pi-zero) from The Pi Hut. The camera comes fixed to its own cable, so there is no separate cable to buy | 1 | 1 |

The ZeroCam is a small 5 megapixel camera made for the Pi Zero. Its picture is lower resolution than the
Raspberry Pi Camera Module 3 used in the [Pi 5 project](../ros2/part-3-camera.md), and it has a
narrower view, but it is a fraction of the price and plenty for seeing where the robot is going.

### You will also need

- The [Foxglove](https://foxglove.dev/download) desktop app on your computer. It is free for
  personal and educational use, but needs an account.

---

## Step 1: Fit the camera

Shut the Pi down and unplug the battery for this step. Unplug both cables from the Pi, then take
the Pi off its mount. The mount stays on the deck. You reuse the Pi's four screws.

If you used the plain Pi Zero mount in part 1, take it off the deck and fit the Pi ZeroCam mount in
its place, the same way as in [part 1, step 1](part-1-teleop.md#step-1-fit-the-raspberry-pi).

The photos show the mount off the deck, so the steps are easier to see.

1. **Connect the camera cable** to the Pi's camera connector, on the short edge of the board. Lift
   the connector's dark latch gently, push the cable fully in with its metal contacts facing the
   board, and push the latch closed. The cable only works one way round.
2. **Fit the Pi back on the mount** with its four M2.5 x 5 mm screws. Turn it so the microSD
   card is at the opposite end from the upright stand for the camera.

   [![The Pi Zero 2 W screwed to the Pi ZeroCam mount, with the camera cable connected and the microSD card at the far end from the camera stand](../../guide-images/thumbs/33.jpg)](../../guide-images/33.jpg)

3. **Peel the backing off the larger sticky pad** on the back of the camera cable. Take care not to
   bend the cable sharply.

   [![Peeling the backing off the sticky pad on the camera cable, next to the camera stand](../../guide-images/thumbs/34.jpg)](../../guide-images/34.jpg)

4. **Press the cable onto the back of the stand**, with the top of the sticky pad level with the
   top of the stand.

   [![The camera cable stuck to the back of the stand, with the camera hanging over the top](../../guide-images/thumbs/35.jpg)](../../guide-images/35.jpg)

5. **Fit the camera to the front of the stand.** Peel the backing off the small sticky pad on the
   back of the camera. Carefully fold the camera over the top of the stand, **without creasing the
   cable**, and stick it squarely to the front of the stand. It naturally sits about halfway up.
   Don't pull or stretch the cable.

   [![The camera stuck squarely to the front of the stand, about halfway up, with the cable folded over the top](../../guide-images/thumbs/36.jpg)](../../guide-images/36.jpg)

6. **Reconnect the cables from MC1** as in part 1: the data cable to the Pi's socket marked `USB`,
   and the power cable to the socket marked `PWR IN`.

   [![Top view of the data and power cables from MC1 plugged into the Pi's USB and PWR IN sockets](../../guide-images/thumbs/39.jpg)](../../guide-images/39.jpg) [![Angled view of the Pi on the deck with both cables connected](../../guide-images/thumbs/40.jpg)](../../guide-images/40.jpg)

If the camera is not found later, check that the cable is the right way round and fully home in
the Pi's connector.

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

**Build the camera software.** The camera needs Raspberry Pi's own camera software, which Ubuntu
doesn't include, so a script downloads and builds it. On a Zero 2 W this takes about an hour. The
script sees that the Pi has little memory, and builds in a way that fits: it prints
`Small Pi (409 MB): building with 2 jobs at a time` when it starts.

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
> Why not the standard ROS 2 camera package, `camera_ros`? On a Zero 2 W it finds the camera, but
> stops with `A list of V4L2 controls requires a ControlInfoMap` as soon as the picture starts.
> Frindo's own camera program, `frindo_camera.py`, uses Raspberry Pi's software instead.

---

## Step 3: Check the camera

First check that Raspberry Pi's software can see the camera:

```bash
env -u LD_LIBRARY_PATH rpicam-hello --list-cameras
```

It should list one camera, `ov5647`, which is the ZeroCam's sensor. The `env -u LD_LIBRARY_PATH` part stops it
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

Wait until the motors have switched on, after about 10 seconds. Then, on your computer:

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
| `rpicam-hello` lists no cameras | Shut down, and check the cable is the right way round and fully home, with its metal contacts facing the board |
| The build stops with `Killed` | The Pi ran out of memory. Check the swap file from part 1 step 4 is on with `free -h`, then run the build again |
| `rpicam-hello: command not found`, or `frindo_camera.py` says `rpicam-vid not found` | The camera build in step 2 has not finished. Run it again |
| `rpicam-hello` fails with `undefined symbol` | You left out `env -u LD_LIBRARY_PATH` at the start of the command |
| `frindo_camera.py` keeps saying `The camera stopped, restarting it` | Check `rpicam-hello` lists the camera. The camera's own error messages are in `/tmp/frindo_camera.log` |
| Foxglove cannot connect | Use **Open connection** from Foxglove's main menu, choose **Foxglove WebSocket**, and check the address is exactly `ws://frindo.local:8765`. Check the launch command included `camera:=true`, and that your computer is on the same Wi-Fi network as the robot. If `frindo.local` does not work, use the Pi's address instead |
| The picture is upside down | Flip it in the Image panel's settings. See step 4 |
| The picture is jerky or lags behind | Move closer to the Wi-Fi router. Check nothing else on the network is streaming video |
| The robot stops when you are watching the picture | Driving does not use Wi-Fi, so this is not the camera. See the table at the end of [part 2](part-2-game-controller.md#if-something-doesnt-work) |
