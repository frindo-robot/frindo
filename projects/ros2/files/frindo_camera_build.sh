#!/usr/bin/env bash
# Build the Raspberry Pi camera software for Frindo, on Ubuntu 24.04 on a Raspberry Pi 5 or
# a Raspberry Pi Zero 2 W.
#
#     sudo bash ~/frindo/projects/ros2/files/frindo_camera_build.sh
#
# Takes 20 to 30 minutes on a Pi 5, and about an hour on a Zero 2 W. See part 3 of the Frindo ROS 2
# guide.
#
# On a Pi with less than 1 GB of memory, such as the Zero 2 W, it builds two files at a time instead
# of one per processor core, skips the Python camera module, and only builds support for the
# Pi's own camera hardware (not the Pi 5's), so the build fits in memory. Add a swap file first.
#
# Why this is needed: Ubuntu 24.04's own camera library only supports the Pi 4's camera hardware,
# and the one that comes with ROS 2 expects a newer Linux kernel than Ubuntu 24.04 has. Both stop
# with "no cameras available" on a Pi 5. Raspberry Pi's own version of the library works, but is
# not packaged for Ubuntu, so this script builds it from source, together with Raspberry Pi's
# camera programs (rpicam-apps). frindo_camera.py then uses those programs to publish the picture.
# On a Zero 2 W, ROS 2's library does find the camera, but stops with "A list of V4L2 controls
# requires a ControlInfoMap" as soon as the picture starts, so the same route is used there too.
#
# Everything is installed in /usr/local, next to the ROS 2 software, and changes nothing that
# ROS 2 uses. It does not edit /boot/firmware/config.txt.
#
# Part of Frindo (https://frindo.org). MIT licence.
set -euo pipefail

[ "$(id -u)" -eq 0 ] || { echo "Run this with sudo:  sudo bash $0"; exit 1; }

U="${SUDO_USER:-$(id -un)}"
H=$(getent passwd "$U" | cut -d: -f6)
SRC="$H/camera-build"
say() { echo; echo "=== $* ==="; }

# Small Pis: fewer jobs at once, and only what they need, so the build fits in memory.
MEM_MB=$(awk '/MemTotal/ {print int($2/1024)}' /proc/meminfo)
if [ "$MEM_MB" -lt 1024 ]; then
    JOBS=(-j 2); PIPES=rpi/vc4; PYCAM=disabled
    echo "Small Pi ($MEM_MB MB): building with 2 jobs at a time. This takes about an hour."
else
    JOBS=(); PIPES=rpi/vc4,rpi/pisp; PYCAM=enabled
fi

say "1/5  Installing the tools needed to build (a few minutes)"
apt-get update -qq
apt-get install -y -qq git python3-pip python3-jinja2 meson cmake ninja-build \
    libboost-dev libgnutls28-dev openssl libtiff5-dev pybind11-dev \
    python3-yaml python3-ply libglib2.0-dev libgstreamer-plugins-base1.0-dev \
    libboost-program-options-dev libdrm-dev libexif-dev \
    libepoxy-dev libjpeg-dev libpng-dev v4l-utils

sudo -u "$U" mkdir -p "$SRC"

say "2/5  Building Raspberry Pi's camera library (10 to 15 minutes on a Pi 5)"
cd "$SRC"
[ -d libcamera ] || sudo -u "$U" git clone --depth 1 https://github.com/raspberrypi/libcamera.git
cd libcamera
sudo -u "$U" meson setup build --buildtype=release --wipe \
    -Dpipelines=$PIPES \
    -Dipas=$PIPES \
    -Dv4l2=true -Dgstreamer=enabled -Dtest=false \
    -Dlc-compliance=disabled -Dcam=disabled -Dqcam=disabled \
    -Ddocumentation=disabled -Dpycamera=$PYCAM
sudo -u "$U" ninja -C build "${JOBS[@]}"
ninja -C build install
ldconfig    # registers the new library, so the next build can find it

say "3/5  Checking the library installed"
pkg-config --modversion libcamera || { echo "The camera library was not registered. Run: sudo ldconfig, then run this script again"; exit 1; }

say "4/5  Building the camera programs (about 5 minutes on a Pi 5)"
cd "$SRC"
[ -d rpicam-apps ] || sudo -u "$U" git clone --depth 1 https://github.com/raspberrypi/rpicam-apps.git
cd rpicam-apps
sudo -u "$U" meson setup build --wipe \
    -Denable_libav=disabled -Denable_drm=enabled -Denable_egl=disabled \
    -Denable_qt=disabled -Denable_opencv=disabled \
    -Denable_tflite=disabled -Denable_hailo=disabled
sudo -u "$U" meson compile -C build "${JOBS[@]}"
meson install -C build
ldconfig

say "5/5  Done"
echo "Now check the camera, as yourself (without sudo):"
echo
echo "    env -u LD_LIBRARY_PATH rpicam-hello --list-cameras"
echo
echo "It should list one camera, such as imx708_wide. You can delete $SRC afterwards."
echo "(The 'env -u LD_LIBRARY_PATH' part stops it picking up ROS 2's camera library by mistake.)"
