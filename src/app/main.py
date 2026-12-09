"""Basic diagnostic commands for the EduArm HAT."""

import argparse
import time
from gpio.pins import LED_J, LED_R, LED_V
from core.led import close_led, set_led
from communication_can.message import Message
from communication_can.canbus import CanBus


def parse_move(text):
    # "1:20:1000" -> (1, 20.0, 1000)
    parts = text.split(":")
    if len(parts) != 3:
        raise argparse.ArgumentTypeError("expected format: MOTOR:ANGLE:SPEED (e.g. 1:20:1000)")
    try:
        motor = int(parts[0])
        angle = float(parts[1])
        speed = int(parts[2])
    except ValueError:
        raise argparse.ArgumentTypeError("expected format: MOTOR:ANGLE:SPEED (e.g. 1:20:1000)")
    return (motor, angle, speed)


def build_parser():
    parser = argparse.ArgumentParser(description="EduArm HAT test tools")
    commands = parser.add_subparsers(dest="command", required=True)

    led_parser = commands.add_parser("led", help="Turn an LED on or off on a BCM GPIO")
    led_parser.add_argument("gpio", type=int, help="GPIO number (BCM numbering)")
    led_parser.add_argument("state", choices=("on", "off"))
    led_parser.add_argument(
        "--duration",
        type=float,
        default=1.0,
        help="Test duration in seconds (default: 1)",
    )

    can_parser = commands.add_parser("can", help="Send or listen to CAN frames")
    can_parser.add_argument(
        "action",
        choices=("stop", "desactivate", "led", "set_angle", "listen"),
        help="Action to send (listen: read the bus)",
    )
    can_parser.add_argument(
        "--motor",
        type=int,
        choices=range(1, 7),
        help="Motor number (1 to 6). Omitted = broadcast",
    )
    can_parser.add_argument(
        "--color",
        choices=("green", "blue", "blink"),
        help="LED color (led action)",
    )
    can_parser.add_argument(
        "--angle",
        type=float,
        help="Relative angle in degrees (set_angle on a single motor)",
    )
    can_parser.add_argument(
        "--speed",
        type=int,
        help="Speed in microsteps/s (set_angle on a single motor)",
    )
    can_parser.add_argument(
        "--move",
        type=parse_move,
        action="append",
        metavar="MOTOR:ANGLE:SPEED",
        help="Broadcast: one motor per option, repeatable (e.g. --move 1:20:1000 --move 2:-45:2000)",
    )
    can_parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print the frame without sending it (no access to can0)",
    )
    return parser


def run_can(args):
    # Listen mode: read the bus until Ctrl+C
    if args.action == "listen":
        try:
            with CanBus() as can_bus:
                can_bus.listen()
        except KeyboardInterrupt:
            print("\nStopped listening")
        return

    # Build the message according to the requested action
    if args.action == "led":
        if args.color is None:
            raise SystemExit("--color is required for the led action")
        msg = Message("led", motor=args.motor, color=args.color)

    elif args.action == "set_angle":
        if args.motor is not None:
            # Single motor: angle and speed are mandatory
            if args.angle is None or args.speed is None:
                raise SystemExit("--angle and --speed are required with --motor")
            msg = Message("set_angle", motor=args.motor, angle=args.angle, speed=args.speed)
        else:
            # Broadcast: collect one (angle, speed) pair per motor
            if not args.move:
                raise SystemExit("In broadcast mode, use --move MOTOR:ANGLE:SPEED (repeatable)")
            moves = {}
            for motor, angle, speed in args.move:
                moves[motor] = (angle, speed)
            msg = Message("set_angle", moves=moves)

    else:
        # stop / desactivate: no payload
        msg = Message(args.action, motor=args.motor)

    msg.print_message_can()
    if msg.message is None:
        raise SystemExit(1)

    # Dry run: show the frame only, never open can0
    if args.dry_run:
        return

    with CanBus() as can_bus:
        if not can_bus.send_message(msg.message):
            raise SystemExit(1)


def main():
    args = build_parser().parse_args()

    if args.command == "led":
        if args.duration <= 0:
            raise SystemExit("--duration must be strictly positive")
        try:
            set_led(args.gpio, args.state == "on")
            time.sleep(args.duration)
        finally:
            # Always release the GPIO, even on error
            close_led(args.gpio)

    elif args.command == "can":
        run_can(args)


if __name__ == "__main__":
    main()