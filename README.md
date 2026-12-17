# ECE Circuit Lab

A beginner Electronics and Communication Engineering (ECE) learning project by **Pranav Bansal**, written in Python.

> Honest note: I am a beginner and this is a study project to practice basic electronics formulas in code. It is not a professional circuit-design tool. For real circuits, always check the datasheet, ask a teacher, and verify with a multimeter.

## What it calculates

- Ohm's law (find voltage, current, or resistance from the other two)
- Resistors in series and parallel
- Voltage-divider output
- LED series-resistor value
- Electrical power (P = V x I)
- Nearest common E12 resistor value

## Run it

```bash
python circuit_lab.py
```

Example output:

```text
ECE Circuit Lab (beginner learning project)
5 V across 220 ohm -> 0.0227 A
100 + 220 ohm in series -> 320 ohm
100 || 100 ohm -> 50.0 ohm
Divider 5 V, 10k/10k -> 2.5 V
LED resistor 5 V, 2 V LED, 20 mA -> 150.0 ohm; nearest E12: 150.0 ohm
```

## Run the tests

```bash
python -m unittest
```

## What I am learning

- Turning electronics formulas into clean Python functions
- Validating inputs instead of silently accepting wrong values
- Writing unit tests for each formula
- Documenting a project honestly on GitHub

## Next steps

- Add capacitor reactance and RC time-constant practice
- Add a small command-line menu
- Compare calculated values with breadboard measurements when I have hardware access
