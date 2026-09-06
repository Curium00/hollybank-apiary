from datetime import date

from apiary.inspections import Inspection, needs_feeding, queenless_warning


def visit(day, brood, queen, stores=14.0):
    return Inspection("H3", date(2026, 10, day), brood, queen, stores)


def test_feeding_threshold():
    assert needs_feeding(visit(1, 4, True, stores=9.5))
    assert not needs_feeding(visit(1, 4, True, stores=12.0))


def test_queenless_needs_two_bad_inspections():
    assert not queenless_warning([visit(1, 5, True), visit(8, 0, False)])
    assert queenless_warning([visit(1, 5, True), visit(8, 0, False), visit(15, 0, False)])
