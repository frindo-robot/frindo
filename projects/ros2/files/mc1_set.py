#!/usr/bin/env python3
"""Read or change Motion Core MC1 settings from the Raspberry Pi.

    python3 mc1_set.py kin.wheel_radius kin.track_width          read values
    python3 mc1_set.py kin.wheel_radius=0.0255 kin.max_v=0.204    change and save values

Stop the ROS 2 driver first: only one program at a time can talk to MC1.

When you change values, the script saves them on MC1, so they survive a power cycle, and reads
them back so you can check them. Restart the driver afterwards, because it reads the wheel radius
and track width only when it starts.

Part of Frindo (https://frindo.org). MIT licence.
"""
import sys

from orcp import ORCP

PORT = "/dev/mc1"


def main(args):
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 1

    changes = []
    reads = []
    for arg in args:
        if "=" in arg:
            key, value = arg.split("=", 1)
            try:
                changes.append((key.strip(), float(value)))
            except ValueError:
                print(f"'{value}' is not a number. Use key=value with no spaces, for example "
                      f"kin.wheel_radius=0.026")
                return 1
        else:
            reads.append(arg.strip())

    try:
        mc1 = ORCP(PORT)
    except Exception as exc:  # the port is missing, busy or not permitted
        print(f"Could not open MC1 on {PORT}: {exc}")
        print("Is the battery on, and is the ROS 2 driver stopped?")
        return 1

    with mc1:
        for key, value in changes:
            mc1.set(key, value)
        if changes:
            mc1.save()
        for key in [key for key, _ in changes] + reads:
            print(f"{key} = {mc1.get(key)}")
    if changes:
        print("Saved on MC1.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
