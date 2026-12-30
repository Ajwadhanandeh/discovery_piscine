#!/usr/bin/env python3
"""
Outside temperature simulator.

Simulates a full day in 48 seconds: every second represents a 30 minute
slice of the day. The temperature follows a sine curve (coldest around
03:00, warmest around 15:00), shaped by the chosen season, with small
random variations from one slice to the next and from one day to the next.

Usage:
    python environment.py <season>
    season: winter | spring | summer | autumn (or fall), or 1 | 2 | 3 | 4
"""

import math
import random
import sys
import time

SLICES_PER_DAY = 48          # 30 minute slices
SECONDS_PER_SLICE = 1.0      # 1 real second = 30 simulated minutes
COLDEST_HOUR = 3.0           # the curve is lowest at 03:00, highest at 15:00

# season -> (minimum temperature of the day, maximum temperature of the day)
SEASONS = {
    "winter": (-2.0, 8.0),
    "spring": (7.5, 18.0),
    "summer": (18.0, 34.0),
    "autumn": (6.0, 16.0),
}

ALIASES = {
    "1": "winter",
    "2": "spring",
    "3": "summer",
    "4": "autumn",
    "fall": "autumn",
}


def parse_season(arg):
    name = arg.strip().lower()
    name = ALIASES.get(name, name)
    if name not in SEASONS:
        raise ValueError(f"unknown season '{arg}'")
    return name


def base_temperature(hour, t_min, t_max):
    """Smooth daily curve: t_min at COLDEST_HOUR, t_max 12 hours later."""
    mean = (t_min + t_max) / 2
    amplitude = (t_max - t_min) / 2
    return mean - amplitude * math.cos(2 * math.pi * (hour - COLDEST_HOUR) / 24)


def simulate(season):
    t_min, t_max = SEASONS[season]
    slice_index = 0
    day_offset = 0.0
    noise = 0.0
    while True:
        if slice_index % SLICES_PER_DAY == 0:
            # every new day is a bit warmer or colder than the previous one
            day_offset = random.uniform(-1.5, 1.5)
        hour = (slice_index % SLICES_PER_DAY) * 24 / SLICES_PER_DAY
        # noise changes slowly so consecutive values stay coherent
        noise = max(-0.75, min(0.75, noise + random.uniform(-0.25, 0.25)))
        temperature = base_temperature(hour, t_min, t_max) + day_offset + noise
        print(round(temperature, 2), flush=True)
        slice_index += 1
        time.sleep(SECONDS_PER_SLICE)


def main():
    if len(sys.argv) != 2:
        print("usage: python environment.py <season>", file=sys.stderr)
        print("season: winter|spring|summer|autumn or 1|2|3|4", file=sys.stderr)
        sys.exit(1)
    try:
        season = parse_season(sys.argv[1])
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
    try:
        simulate(season)
    except KeyboardInterrupt:
        pass
    except BrokenPipeError:
        # the program reading our output stopped: exit quietly
        sys.stderr.close()


if __name__ == "__main__":
    main()
