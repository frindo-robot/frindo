#!/usr/bin/env python3
"""Show how far Frindo has driven and turned, according to its odometry.

    python3 odom_check.py

Run it while the driver is running. Twice a second it prints the straight-line distance from
where the robot was when the script started, and the total angle it has turned since then
(positive = anticlockwise, seen from above). Compare these with what you measure on the floor to
check the wheel radius and track width: see part 1, step 10, of the Frindo ROS 2 guide.

Press Ctrl-C to stop. Start it again to count from zero.

Part of Frindo (https://frindo.org). MIT licence.
"""
import math

import rclpy
from nav_msgs.msg import Odometry
from rclpy.node import Node


def yaw_of(q):
    """Heading in radians from a quaternion."""
    return math.atan2(2.0 * (q.w * q.z + q.x * q.y), 1.0 - 2.0 * (q.y * q.y + q.z * q.z))


class OdomCheck(Node):
    def __init__(self):
        super().__init__("odom_check")
        self.start = None
        self.last_yaw = None
        self.turned = 0.0
        self.distance = 0.0
        self.create_subscription(Odometry, "/odom", self.on_odom, 10)
        self.create_timer(0.5, self.report)

    def on_odom(self, msg):
        p = msg.pose.pose.position
        yaw = yaw_of(msg.pose.pose.orientation)
        if self.start is None:
            self.start = (p.x, p.y)
            self.last_yaw = yaw
            return
        # Add up the change in heading, so a full turn reads 360 degrees, not 0.
        step = (yaw - self.last_yaw + math.pi) % (2.0 * math.pi) - math.pi
        self.turned += step
        self.last_yaw = yaw
        self.distance = math.hypot(p.x - self.start[0], p.y - self.start[1])

    def report(self):
        if self.start is None:
            print("Waiting for odometry... is the driver running?", flush=True)
            return
        print(f"distance: {self.distance:6.3f} m    turned: {math.degrees(self.turned):+7.1f} degrees",
              flush=True)


def main():
    rclpy.init()
    node = OdomCheck()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
