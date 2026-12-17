import unittest

from circuit_lab import (
    led_series_resistor,
    nearest_e12,
    ohms_law,
    parallel_resistance,
    series_resistance,
    voltage_divider,
)


class TestCircuitLab(unittest.TestCase):
    def test_ohms_law(self):
        self.assertEqual(ohms_law(voltage=10, resistance=5), 2)
        self.assertEqual(ohms_law(current=2, resistance=5), 10)

    def test_resistors(self):
        self.assertEqual(series_resistance([100, 220]), 320)
        self.assertEqual(parallel_resistance([100, 100]), 50)

    def test_divider_and_led(self):
        self.assertEqual(voltage_divider(5, 10000, 10000), 2.5)
        self.assertEqual(led_series_resistor(5, 2, 0.02), 150)
        self.assertEqual(nearest_e12(150), 150)

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            ohms_law(voltage=5)


if __name__ == "__main__":
    unittest.main()
