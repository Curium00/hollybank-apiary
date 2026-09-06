"""Hive inspection records and the checks the apiary runs on them."""
from dataclasses import dataclass
from datetime import date


@dataclass
class Inspection:
    hive: str
    day: date
    frames_of_brood: int
    queen_seen: bool
    stores_kg: float


def needs_feeding(inspection, minimum_kg=12.0):
    """Going into winter a colony needs at least 12 kg of stores."""
    return inspection.stores_kg < minimum_kg


def queenless_warning(history):
    """True when the last two inspections of a hive found no queen and no brood."""
    recent = sorted(history, key=lambda i: i.day)[-2:]
    return len(recent) == 2 and all(not i.queen_seen and i.frames_of_brood == 0 for i in recent)
