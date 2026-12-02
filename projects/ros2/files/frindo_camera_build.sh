#!/usr/bin/env bash
# Build the Raspberry Pi camera software for Frindo, on Ubuntu 24.04 on a Raspberry Pi 5.
#
#     sudo bash ~/frindo/projects/ros2/files/frindo_camera_build.sh
#
# Takes 20 to 30 minutes. See part 3 of the Frindo ROS 2 guide.
#
# Why this is needed: Ubuntu 24.04's own camera library only supports the Pi 4's camera hardware,
# and the one that comes with ROS 2 expects a newer Linux kernel than Ubuntu 24.04 has. Both stop
# with "no cameras available" on a Pi 5. Raspberry Pi's own version of the library works, but is
# not packaged for Ubuntu, so this script builds it from source, together with Raspberry Pi's
# camera programs (rpicam-apps). frindo_camera.py then uses those programs to publish the picture.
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

say "1/5  Installing the tools needed to build (a few minutes)"
apt-get update -qq
apt-get install -y -qq git python3-pip python3-jinja2 meson cmake ninja-build \
    libboost-dev libgnutls28-dev openssl libtiff5-dev pybind11-dev \
    python3-yaml python3-ply libglib2.0-dev libgstreamer-plugins-base1.0-dev \
    libboost-program-options-dev libdrm-dev libexif-dev \
    libepoxy-dev libjpeg-dev libpng-dev v4l-utils

sudo -u "$U" mkdir -p "$SRC"

say "2/5  Building Raspberry Pi's camera library (10 to 15 minutes)"
cd "$SRC"
[ -d libcamera ] || sudo -u "$U" git clone --depth 1 https://github.com/raspberrypi/libcamera.git
cd libcamera
sudo -u "$U" meson setup build --buildtype=release --wipe \
    -Dpipelines=rpi/vc4,rpi/pisp \
    -Dipas=rpi/vc4,rpi/pisp \
    -Dv4l2=true -Dgstreamer=enabled -Dtest=false \
    -Dlc-compliance=disabled -Dcam=disabled -Dqcam=disabled \
    -Ddocumentation=disabled -Dpycamera=enabled
sudo -u "$U" ninja -C build
ninja -C build install
ldconfig    # registers the new library, so the next build can find it

say "3/5  Checking the library installed"
pkg-config --modversion libcamera || { echo "The camera library was not registered. Run: sudo ldconfig, then run this script again"; exit 1; }

say "4/5  Building the camera programs (about 5 minutes)"
cd "$SRC"
[ -d rpicam-apps ] || sudo -u "$U" git clone --depth 1 https://github.com/raspberrypi/rpicam-apps.git
cd rpicam-apps
sudo -u "$U" meson setup build --wipe \
    -Denable_libav=disabled -Denable_drm=enabled -Denable_egl=disabled \
    -Denable_qt=disabled -Denable_opencv=disabled \
    -Denable_tflite=disabled -Denable_hailo=disabled
sudo -u "$U" meson compile -C build
meson install -C build
ldconfig

say "5/5  Done"
echo "Now check the camera, as yourself (without sudo):"
echo
echo "    env -u LD_LIBRARY_PATH rpicam-hello --list-cameras"
echo
echo "It should list one camera, such as imx708_wide. You can delete $SRC afterwards."
echo "(The 'env -u LD_LIBRARY_PATH' part stops it picking up ROS 2's camera library by mistake.)"
