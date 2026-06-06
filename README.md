# hijri-convert

**🌐 Live demo: <https://khalidt.github.io/hijri-convert/>**


<p align="center">
  <a href="https://khalidt.github.io/hijri-convert/">
  <img src="docs/sc.png"
       alt="Hijri Converter Screenshot"
       width="400">
</p>

Convert dates between the **Islamic (Hijri)** and **Gregorian** calendars, in both
directions, with month names in English and Arabic. Pure Python, zero dependencies.



---

## Install

```bash
pip install hijri-convert
```



## Use it from the command line
after install it from **pip** run commands:

```bash
# Hijri -> Gregorian
hijri-convert --to-gregorian 17/04/1413

# Gregorian -> Hijri (the reverse direction)
hijri-convert --to-hijri 15/10/1992

# Dashes work too, not just slashes
hijri-convert --to-gregorian 01-09-1445

# Interactive mode -- run with no arguments, it prompts you
hijri-convert

# Check the installed version
hijri-convert --version

# See all options
hijri-convert --help
```

A converted result looks like this:

```
17/04/1413 AH  (17 Rabi al-Thani 1413 / ربيع الآخر)
  =  Thursday, 15/10/1992  (15 October 1992, Gregorian)
```

## Use it in Python (as a Python library)

```python
from hijri_convert import hijri_to_gregorian, gregorian_to_hijri

# Hijri -> Gregorian  (returns: year, month, day, weekday)
hijri_to_gregorian(1445, 9, 1)
# (2024, 3, 11, 'Monday')   -- 1 Ramadan 1445

# Gregorian -> Hijri
gregorian_to_hijri(2030, 1, 1)
# (1451, 8, 26, 'Tuesday')
```
Arguments are always in the order **year, month, day**.

### Month names

```python
from hijri_convert import hijri_month_name, gregorian_month_name

hijri_month_name(9)                 # 'Ramadan'
hijri_month_name(9, arabic=True)    # 'رمضان'
gregorian_month_name(3)             # 'March'
```

### Convert today's date to Hijri

```python
from datetime import date
from hijri_convert import gregorian_to_hijri, hijri_month_name

t = date.today()
hy, hm, hd, wd = gregorian_to_hijri(t.year, t.month, t.day)
print(f"{wd}, {hd} {hijri_month_name(hm)} {hy} AH")
# e.g. "Saturday, 20 Dhu al-Hijjah 1447 AH"
```

### Work directly with Julian Day Numbers

The low-level building blocks, useful as a calendar-neutral bridge:

```python
from hijri_convert import hijri_to_jdn, jdn_to_gregorian

jdn = hijri_to_jdn(1413, 4, 17)     # 2448911
jdn_to_gregorian(jdn)               # (1992, 10, 15)
```

### Days between two dates on different calendars

```python
from hijri_convert import hijri_to_jdn, gregorian_to_jdn

ramadan_start = hijri_to_jdn(1445, 9, 1)
new_year_2024 = gregorian_to_jdn(2024, 1, 1)
print(ramadan_start - new_year_2024, "days apart")   # 70 days apart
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
