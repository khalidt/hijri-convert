"""Tests for hijri_convert."""

import pytest

from hijri_convert import (
    hijri_to_jdn, jdn_to_hijri,
    gregorian_to_jdn, jdn_to_gregorian,
    hijri_to_gregorian, gregorian_to_hijri,
    weekday, hijri_month_name, gregorian_month_name,
)


# (hijri y, m, d) -> (jdn, gregorian y, m, d, weekday)
KNOWN = [
    ((1408, 5, 30), (2447181, 1988, 1, 20, "Wednesday")),
    ((1413, 4, 17), (2448911, 1992, 10, 15, "Thursday")),
    ((1400, 10, 30), (2444494, 1980, 9, 11, "Thursday")),
]


@pytest.mark.parametrize("hijri,expected", KNOWN)
def test_hijri_to_jdn(hijri, expected):
    assert hijri_to_jdn(*hijri) == expected[0]


@pytest.mark.parametrize("hijri,expected", KNOWN)
def test_hijri_to_gregorian(hijri, expected):
    jdn, gy, gm, gd, wd = expected
    assert hijri_to_gregorian(*hijri) == (gy, gm, gd, wd)


def test_gregorian_to_hijri_basic():
    assert gregorian_to_hijri(1992, 10, 15) == (1413, 4, 17, "Thursday")
    assert gregorian_to_hijri(1988, 1, 20) == (1408, 5, 30, "Wednesday")


def test_gregorian_jdn_roundtrip():
    for (y, m, d) in [(1988, 1, 20), (1992, 10, 15), (2024, 3, 11), (1900, 1, 1)]:
        jdn = gregorian_to_jdn(y, m, d)
        assert jdn_to_gregorian(jdn) == (y, m, d)


def test_hijri_roundtrip_valid_dates():
    # Days <= 29 are always valid in the tabular calendar, so they round-trip.
    for (y, m, d) in [(1408, 5, 29), (1445, 9, 1), (1300, 1, 1), (1500, 12, 29)]:
        gy, gm, gd, _ = hijri_to_gregorian(y, m, d)
        assert gregorian_to_hijri(gy, gm, gd) == (y, m, d, _)


def test_weekday():
    assert weekday(2447181) == "Wednesday"
    assert weekday(2448911) == "Thursday"


def test_month_names():
    assert hijri_month_name(10) == "Shawwal"
    assert hijri_month_name(10, arabic=True) == "شوّال"
    assert hijri_month_name(1) == "Muharram"
    assert gregorian_month_name(1) == "January"
    assert gregorian_month_name(12) == "December"
    # out of range
    assert hijri_month_name(0) == "?"
    assert gregorian_month_name(13) == "?"
