"""ECE Circuit Lab - a beginner learning project by Pranav Bansal.
Original Python practice for basic electronics formulas.
This is a study tool, not a professional circuit-design tool.
Always verify real circuits with a datasheet, teacher, and multimeter.
"""


def _positive(name, value):
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero")
    return value


def ohms_law(voltage=None, current=None, resistance=None):
    given = [v is not None for v in (voltage, current, resistance)]
    if sum(given) != 2:
        raise ValueError("Give exactly two of voltage, current, resistance")
    if voltage is None:
        return _positive("current", current) * _positive("resistance", resistance)
    if current is None:
        return _positive("voltage", voltage) / _positive("resistance", resistance)
    return _positive("voltage", voltage) / _positive("current", current)


def series_resistance(resistors):
    if not resistors:
        raise ValueError("Give at least one resistor")
    return sum(_positive("resistance", r) for r in resistors)


def parallel_resistance(resistors):
    if not resistors:
        raise ValueError("Give at least one resistor")
    return 1 / sum(1 / _positive("resistance", r) for r in resistors)


def voltage_divider(vin, r1, r2):
    _positive("vin", vin)
    _positive("r1", r1)
    _positive("r2", r2)
    return vin * r2 / (r1 + r2)


def led_series_resistor(supply_v, led_forward_v, led_current_a):
    if supply_v <= led_forward_v:
        raise ValueError("Supply voltage must exceed LED forward voltage")
    _positive("led_current_a", led_current_a)
    return (supply_v - led_forward_v) / led_current_a


def electrical_power(voltage, current):
    return _positive("voltage", voltage) * _positive("current", current)


def nearest_e12(value):
    _positive("value", value)
    base = [1.0, 1.2, 1.5, 1.8, 2.2, 2.7, 3.3, 3.9, 4.7, 5.6, 6.8, 8.2]
    candidates = [b * (10 ** power) for power in range(0, 7) for b in base]
    return min(candidates, key=lambda c: abs(c - value))


if __name__ == "__main__":
    print("ECE Circuit Lab (beginner learning project)")
    print("5 V across 220 ohm ->", round(ohms_law(voltage=5, resistance=220), 4), "A")
    print("100 + 220 ohm in series ->", series_resistance([100, 220]), "ohm")
    print("100 || 100 ohm ->", parallel_resistance([100, 100]), "ohm")
    print("Divider 5 V, 10k/10k ->", voltage_divider(5, 10000, 10000), "V")
    r = led_series_resistor(5, 2.0, 0.02)
    print("LED resistor 5 V, 2 V LED, 20 mA ->", r, "ohm; nearest E12:", nearest_e12(r), "ohm")
