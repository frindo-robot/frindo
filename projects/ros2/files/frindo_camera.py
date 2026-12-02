#!/usr/bin/env python3
"""Publish Frindo's Raspberry Pi camera on ROS 2, ready for Foxglove.

Started by frindo_gamepad.launch.py when you add camera:=true. You can also run it on its own:

    python3 ~/frindo/projects/ros2/files/frindo_camera.py

It publishes JPEG pictures on /camera/image/compressed (sensor_msgs/CompressedImage), 640 x 480
at 15 pictures a second. Change them with, for example:

    python3 frindo_camera.py --ros-args -p width:=1280 -p height:=720 -p framerate:=10

Needs Raspberry Pi's camera programs, built by frindo_camera_build.sh (part 3 of the Frindo ROS 2
guide). It runs rpicam-vid, which sends a stream of JPEG pictures, and publishes each one. The
pictures are already compressed, so they cross Wi-Fi small (about 2.6 Mbit/s at the default
settings) and the Pi does no extra work compressing them.

Why not the standard ROS 2 camera package, camera_ros? On Ubuntu 24.04 on a Pi 5 it stops with
"no cameras available": its camera library expects a newer Linux kernel than Ubuntu 24.04 has.

Keep the size and frame rate modest. The camera can go much higher, but it has no heatsink, the
Wi-Fi link fills up, and a bigger picture is no more useful for driving.

Part of Frindo (https://frindo.org). MIT licence.
"""
import os
import signal
import subprocess

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import CompressedImage

SOI = b"\xff\xd8"   # JPEG start of image
EOI = b"\xff\xd9"   # JPEG end of image
ERR_LOG = "/tmp/frindo_camera.log"


class FrindoCamera(Node):
    def __init__(self) -> None:
        super().__init__("frindo_camera")
        self.declare_parameter("width", 640)
        self.declare_parameter("height", 480)
        self.declare_parameter("framerate", 15)
        self.declare_parameter("frame_id", "camera")

        self._w = int(self.get_parameter("width").value)
        self._h = int(self.get_parameter("height").value)
        self._fps = int(self.get_parameter("framerate").value)
        self._frame = self.get_parameter("frame_id").value

        self._pub = self.create_publisher(CompressedImage, "camera/image/compressed", 5)
        self._buf = b""
        self._proc = None
        self._start()
        self.create_timer(0.005, self._poll)
        self.create_timer(5.0, self._watchdog)

    def _start(self) -> None:
        cmd = [
            "rpicam-vid", "-t", "0", "-n",
            "--width", str(self._w), "--height", str(self._h),
            "--framerate", str(self._fps),
            "--codec", "mjpeg",
            "-o", "-",
        ]
        # Two camera libraries are installed: ROS 2's in /opt/ros, and Raspberry Pi's in
        # /usr/local. rpicam-vid needs Raspberry Pi's. ROS 2 puts its own library folder on
        # LD_LIBRARY_PATH, and a program started from a ROS 2 node inherits that, so rpicam-vid
        # would load the wrong library and fail with "undefined symbol". It doesn't need ROS 2,
        # so remove the ROS 2 folders for it.
        env = os.environ.copy()
        ld = [p for p in env.get("LD_LIBRARY_PATH", "").split(":") if p and "/opt/ros" not in p]
        if ld:
            env["LD_LIBRARY_PATH"] = ":".join(ld)
        else:
            env.pop("LD_LIBRARY_PATH", None)

        try:
            self._proc = subprocess.Popen(
                cmd, stdout=subprocess.PIPE, env=env,
                stderr=open(ERR_LOG, "ab", buffering=0))
            self.get_logger().info(
                f"Camera started: {self._w} x {self._h}, {self._fps} pictures a second, "
                f"on /camera/image/compressed")
        except FileNotFoundError:
            self.get_logger().error(
                "rpicam-vid not found. Build the camera software first: "
                "sudo bash ~/frindo/projects/ros2/files/frindo_camera_build.sh")
            self._proc = None
        self._buf = b""

    def _watchdog(self) -> None:
        if self._proc is None or self._proc.poll() is not None:
            self.get_logger().warn(f"The camera stopped, restarting it. Details in {ERR_LOG}")
            self._start()

    def _poll(self) -> None:
        if self._proc is None or self._proc.stdout is None:
            return
        chunk = self._proc.stdout.read1(65536)
        if not chunk:
            return
        self._buf += chunk

        # The stream is JPEG pictures one after another, so cut it at the start and end markers.
        # The end marker can in theory appear inside a picture's data; if it ever does, that one
        # picture fails to show, and nothing else is affected.
        while True:
            start = self._buf.find(SOI)
            if start < 0:
                if len(self._buf) > 1_000_000:   # no picture start yet: don't grow forever
                    self._buf = b""
                return
            end = self._buf.find(EOI, start + 2)
            if end < 0:
                return
            frame = self._buf[start:end + 2]
            self._buf = self._buf[end + 2:]
            self._publish(frame)

    def _publish(self, jpeg: bytes) -> None:
        msg = CompressedImage()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = self._frame
        msg.format = "jpeg"
        msg.data = jpeg
        self._pub.publish(msg)

    def close(self) -> None:
        if self._proc is not None and self._proc.poll() is None:
            self._proc.send_signal(signal.SIGINT)
            try:
                self._proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                self._proc.kill()


def main() -> None:
    rclpy.init()
    node = FrindoCamera()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.close()
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
