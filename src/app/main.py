"""Commandes de diagnostic de base pour le HAT EduArm."""

import argparse
import time
from GPIO.pins import LED_J, LED_R, LED_V
from core.led import close_led, set_led


def build_parser():
    parser = argparse.ArgumentParser(description="Outils de test du HAT EduArm")
    commands = parser.add_subparsers(dest="command", required=True)

    led_parser = commands.add_parser("led", help="Allumer ou éteindre une LED sur un GPIO BCM")
    led_parser.add_argument("gpio", type=int, help="Numéro GPIO en convention BCM")
    led_parser.add_argument("state", choices=("on", "off"))
    led_parser.add_argument(
        "--duration",
        type=float,
        default=1.0,
        help="Durée du test en secondes (défaut : 1)",
    )
    return parser


def main():
    args = build_parser().parse_args()
    if args.command == "led":
        if args.duration <= 0:
            raise SystemExit("--duration doit être strictement positif")
        try:
            set_led(args.gpio, args.state == "on")
            time.sleep(args.duration)
        finally:
            close_led(args.gpio)


if __name__ == "__main__":
    main()
