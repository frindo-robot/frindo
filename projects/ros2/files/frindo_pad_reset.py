#!/usr/bin/env python3
"""Clear an MC1 fault from the game controller, and say clearly when one happens.

Started by frindo_gamepad.launch.py. You don't normally run it yourself, but you can:

    python3 ~/frindo/projects/ros2/files/frindo_pad_reset.py              # Options button
    python3 ~/frindo/projects/ros2/files/frindo_pad_reset.py --button 3   # Square instead

When MC1 detects a problem, such as a wheel that will not turn or a low battery, it stops the
motors and keeps them stopped until it is told to carry on. Its red light flashes while it waits.

This script does two things:
  - When a fault happens, it prints one ERROR line saying which fault it is, with the wheel speeds
    and battery voltage at that moment. Read it before you reset: if the cause is still there, the
    fault comes straight back.
  - When you press the Options button, it switches MC1's motors back on, which clears the fault.
    It is the same command the launch file sends 5 seconds after starting.

Button numbers are the ones joy_node reports for a DualSense: Options is 9. Nothing else uses it,
and it is hard to press by accident while you hold R1 to drive.

Part of Frindo (https://frindo.org). MIT licence.
"""
import argparse

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Joy
from std_srvs.srv import SetBool
from diagnostic_msgs.msg import DiagnosticArray, DiagnosticStatus


class PadReset(Node):
    def __init__(self, button):
        super().__init__("frindo_pad_reset")
        self.button = button
        self.was_pressed = False
        self.in_fault = False
        self.cli = self.create_client(SetBool, "/orcp_driver/enable")
        self.create_subscription(Joy, "joy", self.on_joy, 10)
        self.create_subscription(DiagnosticArray, "/diagnostics", self.on_diag, 10)
        self.get_logger().info(f"Ready: press button {button} (Options) to clear a fault")

    def on_joy(self, msg):
        pressed = len(msg.buttons) > self.button and msg.buttons[self.button] == 1
        if pressed and not self.was_pressed:          # act once per press, not while held
            if not self.cli.service_is_ready():
                self.get_logger().warn("The MC1 driver is not running, so there is nothing to reset")
            else:
                self.cli.call_async(SetBool.Request(data=True)).add_done_callback(self.on_reply)
        self.was_pressed = pressed

    def on_reply(self, fut):
        r = fut.result()
        if r.success:
            self.get_logger().info("Reset: motors switched back on")
        else:
            self.get_logger().error(f"Reset failed: {r.message}")

    def on_diag(self, msg):
        for s in msg.status:
            if not s.name.startswith("orcp_driver"):
                continue
            faulted = s.level == DiagnosticStatus.ERROR
            if faulted and not self.in_fault:
                v = {kv.key: kv.value for kv in s.values}
                self.get_logger().error(
                    f"MC1 FAULT {s.message}: the motors are stopped. "
                    f"vl={v.get('vl')} vr={v.get('vr')} dl={v.get('dl')} dr={v.get('dr')} "
                    f"battery={v.get('vbat')} V. Press Options to reset")
            elif not faulted and self.in_fault:
                self.get_logger().info("Fault cleared")
            self.in_fault = faulted


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--button", type=int, default=9, help="joy button number (default 9, Options)")
    args, ros_args = ap.parse_known_args()
    rclpy.init(args=ros_args)
    node = PadReset(args.button)
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
