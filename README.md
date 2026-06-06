# hijri-convert

Convert dates between the **Islamic (Hijri)** and **Gregorian** calendars, in both
directions, with month names in English and Arabic. Pure Python, zero dependencies.

**🌐 Live demo: <https://khalidt.github.io/hijri-convert/>**

---

## Install

```bash
pip install hijri-convert
```

## Use it in Python

```python
from hijri_convert import hijri_to_gregorian, gregorian_to_hijri

hijri_to_gregorian(1413, 4, 17)
# (1992, 10, 15, 'Thursday')   ->  year, month, day, weekday

gregorian_to_hijri(1992, 10, 15)
# (1413, 4, 17, 'Thursday')
```

Arguments are always in the order **year, month, day**.

## Use it from the command line

After installing, a `hijri-convert` command is available:

```bash
# Hijri -> Gregorian
hijri-convert --to-gregorian 17/04/1413

# Gregorian -> Hijri
hijri-convert --to-hijri 15/10/1992

# Or run with no arguments for an interactive prompt
hijri-convert
```

Example output:

```
17/04/1413 AH  (17 Rabi al-Thani 1413 / ربيع الآخر)
  =  Thursday, 15/10/1992  (15 October 1992, Gregorian)
```

---

## How it works

Conversion goes through the **Julian Day Number (JDN)**, a calendar-neutral day
count, so every conversion is just:

```
Hijri  <->  JDN  <->  Gregorian
```

This uses the **tabular (arithmetic)** Islamic calendar.

## API

| Function | Converts | Returns |
|----------|----------|---------|
| `hijri_to_gregorian(y, m, d)` | Hijri → Gregorian | `(year, month, day, weekday)` |
| `gregorian_to_hijri(y, m, d)` | Gregorian → Hijri | `(year, month, day, weekday)` |
| `hijri_to_jdn(y, m, d)` | Hijri → Julian Day Number | `int` |
| `jdn_to_hijri(jdn)` | Julian Day Number → Hijri | `(year, month, day)` |
| `gregorian_to_jdn(y, m, d)` | Gregorian → Julian Day Number | `int` |
| `jdn_to_gregorian(jdn)` | Julian Day Number → Gregorian | `(year, month, day)` |
| `hijri_month_name(m, arabic=False)` | month number → Hijri name | `str` |
| `gregorian_month_name(m)` | month number → Gregorian name | `str` |

### Hijri month names

| # | Name | الاسم | # | Name | الاسم |
|---|------|-------|---|------|-------|
| 1 | Muharram | المحرّم | 7 | Rajab | رجب |
| 2 | Safar | صفر | 8 | Shaban | شعبان |
| 3 | Rabi al-Awwal | ربيع الأول | 9 | Ramadan | رمضان |
| 4 | Rabi al-Thani | ربيع الآخر | 10 | Shawwal | شوّال |
| 5 | Jumada al-Awwal | جمادى الأولى | 11 | Dhu al-Qidah | ذو القعدة |
| 6 | Jumada al-Thani | جمادى الآخرة | 12 | Dhu al-Hijjah | ذو الحجة |

---

## Accuracy note

This library uses the **tabular (arithmetic)** Islamic calendar, which is consistent
and reversible. Some countries determine month starts by **moon sighting** or by
official almanacs such as Saudi Arabia's **Umm al-Qura** calendar, so a converted date
may differ by **±1 day**. For legal, religious, or official use, always check the
relevant official calendar.

---

## Development

```bash
git clone https://github.com/khalidt/hijri-convert
cd hijri-convert
pip install -e ".[test]"
pytest -v
```

## License

© 2026 **Khalid Alkhaldi**

This work is licensed under the
[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/).

You are free to share and adapt the material for **non-commercial** purposes, as
long as you give appropriate credit to Khalid Alkhaldi, link to the license, and
distribute any derivative work under the same license. See the [`LICENSE`](LICENSE)
file for the full terms.
