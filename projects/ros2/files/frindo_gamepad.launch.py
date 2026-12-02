"""Drive Frindo with a game controller: one command starts everything.

    ros2 launch ~/frindo/projects/ros2/files/frindo_gamepad.launch.py
    ros2 launch ~/frindo/projects/ros2/files/frindo_gamepad.launch.py camera:=true

Starts:
  - orcp_driver       MC1 on /dev/mc1, in NORMAL mode, with a 0.5 s command watchdog
  - joy_node          reads the controller, repeating its state 20 times a second
  - teleop_twist_joy  turns stick movements into speed commands, using frindo_gamepad.yaml
  - frindo_pad_reset  the Options button clears an MC1 fault; each fault prints an ERROR line
  - after 5 s, switches MC1's motors on. Nothing moves until you hold the R1 button.

With camera:=true it also starts the camera and the Foxglove bridge (part 3 of the guide).

Press Ctrl-C to stop everything.

See part 2 of the Frindo ROS 2 guide for why each setting is what it is. In short:
  - autorepeat_rate is essential. Without it, a stick held still sends nothing, and the watchdog
    stops the robot while you are driving it.
  - cmd_timeout is essential with a controller. If the controller goes to sleep, runs flat or
    loses its connection, it stops sending without sending a stop. The watchdog then stops the
    robot after 0.5 s instead of letting it carry on with the last command.

Part of Frindo (https://frindo.org). MIT licence.
"""
import os

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess, TimerAction
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

HERE = os.path.dirname(os.path.abspath(__file__))


def generate_launch_description():
    port = LaunchConfiguration("port")
    camera = LaunchConfiguration("camera")

    return LaunchDescription([
        DeclareLaunchArgument("port", default_value="/dev/mc1",
                              description="MC1's USB device"),
        DeclareLaunchArgument("camera", default_value="false",
                              description="Also start the camera and Foxglove bridge (part 3)"),

        Node(package="orcp_ros2", executable="orcp_driver", name="orcp_driver",
             output="screen",
             parameters=[{"port": port, "preset": "NORMAL", "cmd_timeout": 0.5}]),

        Node(package="joy", executable="joy_node", name="joy_node", output="screen",
             parameters=[{"autorepeat_rate": 20.0, "deadzone": 0.10}]),

        Node(package="teleop_twist_joy", executable="teleop_node",
             name="teleop_twist_joy_node", output="screen",
             parameters=[os.path.join(HERE, "frindo_gamepad.yaml")]),

        # The Options button clears an MC1 fault, and every fault prints one clear ERROR line.
        ExecuteProcess(output="screen",
                       cmd=["python3", os.path.join(HERE, "frindo_pad_reset.py")]),

        # Part 3: the camera, sending JPEG pictures on /camera/image/compressed for Foxglove.
        # Needs frindo_camera_build.sh to have been run once. See frindo_camera.py for why it is
        # used instead of the camera_ros package.
        ExecuteProcess(output="screen",
                       cmd=["python3", os.path.join(HERE, "frindo_camera.py")],
                       condition=IfCondition(camera)),

        Node(package="foxglove_bridge", executable="foxglove_bridge", output="screen",
             # "::" listens on IPv6 as well as IPv4. Computers often look up frindo.local as
             # IPv6 first, and Foxglove does not fall back to IPv4 if that is refused.
             parameters=[{"port": 8765, "address": "::"}],
             condition=IfCondition(camera)),

        # Switch the motors on once the driver has connected. NORMAL mode needs this; the
        # hold-to-drive button is what keeps the robot still until you are ready.
        TimerAction(period=5.0, actions=[
            ExecuteProcess(output="screen",
                           cmd=["ros2", "service", "call", "/orcp_driver/enable",
                                "std_srvs/srv/SetBool", "{data: true}"]),
        ]),
    ])
