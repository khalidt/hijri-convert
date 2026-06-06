"""hijri-convert: convert dates between the Hijri and Gregorian calendars."""

from .converter import (
    hijri_to_jdn, jdn_to_hijri,
    gregorian_to_jdn, jdn_to_gregorian,
    hijri_to_gregorian, gregorian_to_hijri,
    weekday, hijri_month_name, gregorian_month_name,
    WEEKDAYS, HIJRI_MONTHS, HIJRI_MONTHS_AR, GREGORIAN_MONTHS,
)

__version__ = "1.0.0"

__all__ = [
    "hijri_to_jdn", "jdn_to_hijri",
    "gregorian_to_jdn", "jdn_to_gregorian",
    "hijri_to_gregorian", "gregorian_to_hijri",
    "weekday", "hijri_month_name", "gregorian_month_name",
    "WEEKDAYS", "HIJRI_MONTHS", "HIJRI_MONTHS_AR", "GREGORIAN_MONTHS",
    "__version__",
]
