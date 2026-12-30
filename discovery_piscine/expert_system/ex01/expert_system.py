#!/usr/bin/env python3
"""
Air conditioning expert system.

Reads outside temperatures from standard input (one per line) and decides,
for each 30 minute slice, whether to heat, cool, or do nothing, in order to
keep the indoor temperature inside a comfort zone.

Usage:
    python environment.py spring | python expert_system.py <min> <max>
    min, max: the comfort zone (e.g. 19.0 23.0)

Knowledge base (rules), the system is a state machine with 3 states:
    nothing -> heating   when indoor < min
    nothing -> cooling   when indoor > max
    heating -> nothing   when indoor reached the middle of the zone
    cooling -> nothing   when indoor reached the middle of the zone

Effects on the indoor temperature for one slice:
    heating : +0.5, then +1.0, +1.5 ... (the power ramps up, capped at MAX_POWER)
    cooling : same, downwards
    nothing : the indoor temperature drifts 0.25 toward the outside one
"""

import sys

POWER_STEP = 0.5     # power gained each slice while heating/cooling is on
MAX_POWER = 2.0      # maximum change per slice
DRIFT = 0.25         # natural drift toward outside temperature when off


def parse_args():
    if len(sys.argv) != 3:
        print("usage: python expert_system.py <min> <max>", file=sys.stderr)
        sys.exit(1)
    try:
        low, high = float(sys.argv[1]), float(sys.argv[2])
    except ValueError:
        print("error: thresholds must be numbers", file=sys.stderr)
        sys.exit(1)
    if low >= high:
        print("error: min must be lower than max", file=sys.stderr)
        sys.exit(1)
    return low, high


def next_state(state, indoor, low, high):
    """Inference engine: apply the rules to choose the next action."""
    target = (low + high) / 2
    if state == "heating" and indoor >= target:
        state = "nothing"
    elif state == "cooling" and indoor <= target:
        state = "nothing"
    if state == "nothing":
        if indoor < low:
            state = "heating"
        elif indoor > high:
            state = "cooling"
    return state


def drift_toward(indoor, outside):
    if abs(outside - indoor) <= DRIFT:
        return outside
    return indoor + DRIFT if outside > indoor else indoor - DRIFT


def run(low, high):
    target = (low + high) / 2
    state = "nothing"
    power = 0.0
    indoor = None
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            outside = float(line)
        except ValueError:
            print(f"warning: ignoring invalid input '{line}'", file=sys.stderr)
            continue

        if indoor is None:
            indoor = outside   # at the very beginning, inside == outside

        new_state = next_state(state, indoor, low, high)
        if new_state != state:
            power = 0.0        # the machine just switched: restart the ramp
        state = new_state

        if state == "heating":
            power = min(power + POWER_STEP, MAX_POWER)
            indoor = min(indoor + power, target)
        elif state == "cooling":
            power = min(power + POWER_STEP, MAX_POWER)
            indoor = max(indoor - power, target)
        else:
            indoor = drift_toward(indoor, outside)

        print(f"{outside} - {state} - {round(indoor, 2)}", flush=True)


def main():
    low, high = parse_args()
    try:
        run(low, high)
    except KeyboardInterrupt:
        pass
    except BrokenPipeError:
        sys.stderr.close()


if __name__ == "__main__":
    main()
