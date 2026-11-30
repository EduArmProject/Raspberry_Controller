
from gpiozero import LED

leds: dict[int, LED] = {}


def set_led(gpio: int, enabled: bool) -> None:
    if gpio not in leds:
        leds[gpio] = LED(gpio)

    if enabled:
        leds[gpio].on()
    else:
        leds[gpio].off()


def close_led(gpio: int) -> None:
    led = leds.pop(gpio, None)
    if led is not None:
        led.close()
