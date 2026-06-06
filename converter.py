"""
Hijri <-> Gregorian date conversion.

Uses the tabular (arithmetic) Islamic calendar, going through the
Julian Day Number (JDN) as a calendar-neutral bridge:

    Hijri  <-->  JDN  <-->  Gregorian
"""

__all__ = [
    "hijri_to_jdn", "jdn_to_hijri",
    "gregorian_to_jdn", "jdn_to_gregorian",
    "hijri_to_gregorian", "gregorian_to_hijri",
    "weekday", "hijri_month_name", "gregorian_month_name",
    "WEEKDAYS", "HIJRI_MONTHS", "HIJRI_MONTHS_AR", "GREGORIAN_MONTHS",
]


# ----------------------------------------------------------------------
# Hijri  <-->  JDN
# ----------------------------------------------------------------------

def hijri_to_jdn(y, m, d):
    """Tabular Islamic (Hijri) date -> Julian Day Number."""
    return (
        (11 * y + 3) // 30
        + 354 * y
        + 30 * m
        - (m - 1) // 2
        + d
        + 1948440 - 385
    )


def jdn_to_hijri(jdn):
    """Julian Day Number -> tabular Islamic (Hijri) date (y, m, d)."""
    jd = jdn - 1948440 + 10632
    n = (jd - 1) // 10631
    jd = jd - 10631 * n + 354
    j = (((10985 - jd) // 5316) * ((50 * jd) // 17719)
         + (jd // 5670) * ((43 * jd) // 15238))
    jd = (jd - ((30 - j) // 15) * ((17719 * j) // 50)
          - (j // 16) * ((15238 * j) // 43) + 29)
    m = (24 * jd) // 709
    d = jd - (709 * m) // 24
    y = 30 * n + j - 30
    return y, m, d


# ----------------------------------------------------------------------
# Gregorian  <-->  JDN
# ----------------------------------------------------------------------

def gregorian_to_jdn(y, m, d):
    """Proleptic Gregorian date -> Julian Day Number."""
    a = (14 - m) // 12
    yy = y + 4800 - a
    mm = m + 12 * a - 3
    return (d + (153 * mm + 2) // 5 + 365 * yy
            + yy // 4 - yy // 100 + yy // 400 - 32045)


def jdn_to_gregorian(jdn):
    """Julian Day Number -> proleptic Gregorian date (y, m, d)."""
    a = jdn + 32044
    b = (4 * a + 3) // 146097
    c = a - (146097 * b) // 4
    dd = (4 * c + 3) // 1461
    e = c - (1461 * dd) // 4
    m = (5 * e + 2) // 153
    day = e - (153 * m + 2) // 5 + 1
    month = m + 3 - 12 * (m // 10)
    year = 100 * b + dd - 4800 + (m // 10)
    return year, month, day


# ----------------------------------------------------------------------
# Names
# ----------------------------------------------------------------------

WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday",
            "Friday", "Saturday", "Sunday"]

# Hijri (Islamic) month names, index 1..12
HIJRI_MONTHS = [
    "", "Muharram", "Safar", "Rabi al-Awwal", "Rabi al-Thani",
    "Jumada al-Awwal", "Jumada al-Thani", "Rajab", "Shaban",
    "Ramadan", "Shawwal", "Dhu al-Qidah", "Dhu al-Hijjah",
]

HIJRI_MONTHS_AR = [
    "", "المحرّم", "صفر", "ربيع الأول", "ربيع الآخر",
    "جمادى الأولى", "جمادى الآخرة", "رجب", "شعبان",
    "رمضان", "شوّال", "ذو القعدة", "ذو الحجة",
]

# Gregorian month names, index 1..12
GREGORIAN_MONTHS = [
    "", "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]


def weekday(jdn):
    """Return the English weekday name for a Julian Day Number."""
    # JDN 0 was a Monday; (jdn mod 7) == 0 -> Monday
    return WEEKDAYS[jdn % 7]


def hijri_month_name(m, arabic=False):
    """Return the Hijri month name for month number m (1..12)."""
    names = HIJRI_MONTHS_AR if arabic else HIJRI_MONTHS
    return names[m] if 1 <= m <= 12 else "?"


def gregorian_month_name(m):
    """Return the Gregorian month name for month number m (1..12)."""
    return GREGORIAN_MONTHS[m] if 1 <= m <= 12 else "?"


# ----------------------------------------------------------------------
# Public convenience functions
# ----------------------------------------------------------------------

def hijri_to_gregorian(y, m, d):
    """Convert a Hijri date to Gregorian; returns (year, month, day, weekday)."""
    jdn = hijri_to_jdn(y, m, d)
    gy, gm, gd = jdn_to_gregorian(jdn)
    return gy, gm, gd, weekday(jdn)


def gregorian_to_hijri(y, m, d):
    """Convert a Gregorian date to Hijri; returns (year, month, day, weekday)."""
    jdn = gregorian_to_jdn(y, m, d)
    hy, hm, hd = jdn_to_hijri(jdn)
    return hy, hm, hd, weekday(jdn)
