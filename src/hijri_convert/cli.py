"""Command-line interface for hijri-convert."""

import argparse
import sys

from .converter import (
    hijri_to_gregorian, gregorian_to_hijri,
    hijri_month_name, gregorian_month_name,
)
from . import __version__


def _parse_date(date_str):
    parts = date_str.replace("-", "/").split("/")
    if len(parts) != 3:
        raise ValueError("Date must be in DD/MM/YYYY format")
    d, m, y = (int(p) for p in parts)
    return y, m, d


def _interactive():
    print("Hijri <-> Gregorian converter (tabular Islamic calendar)")
    print("-" * 56)
    print("  1) Hijri (AH)   -> Gregorian")
    print("  2) Gregorian    -> Hijri (AH)")
    choice = input("Choose 1 or 2: ").strip()
    date_str = input("Enter date as DD/MM/YYYY: ").strip()
    y, m, d = _parse_date(date_str)
    direction = "h2g" if choice == "1" else "g2h" if choice == "2" else None
    if direction is None:
        print("Invalid choice.")
        return 1
    _show(direction, y, m, d)
    return 0


def _show(direction, y, m, d):
    if direction == "h2g":
        gy, gm, gd, wd = hijri_to_gregorian(y, m, d)
        hname = hijri_month_name(m)
        hname_ar = hijri_month_name(m, arabic=True)
        gname = gregorian_month_name(gm)
        print(f"\n{d:02d}/{m:02d}/{y} AH  ({d} {hname} {y} / {hname_ar})")
        print(f"  =  {wd}, {gd:02d}/{gm:02d}/{gy}  ({gd} {gname} {gy}, Gregorian)")
    else:
        hy, hm, hd, wd = gregorian_to_hijri(y, m, d)
        gname = gregorian_month_name(m)
        hname = hijri_month_name(hm)
        hname_ar = hijri_month_name(hm, arabic=True)
        print(f"\n{d:02d}/{m:02d}/{y}  ({d} {gname} {y}, Gregorian)")
        print(f"  =  {wd}, {hd:02d}/{hm:02d}/{hy} AH  "
              f"({hd} {hname} {hy} / {hname_ar})")
    print("\nNote: tabular/arithmetic calendar. Saudi Umm al-Qura "
          "(observation-based) may differ by +/-1 day.")


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="hijri-convert",
        description="Convert dates between the Hijri and Gregorian calendars.",
    )
    parser.add_argument("--version", action="version",
                        version=f"hijri-convert {__version__}")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--to-gregorian", metavar="DD/MM/YYYY",
                       help="convert a Hijri date to Gregorian")
    group.add_argument("--to-hijri", metavar="DD/MM/YYYY",
                       help="convert a Gregorian date to Hijri")
    args = parser.parse_args(argv)

    try:
        if args.to_gregorian:
            _show("h2g", *_parse_date(args.to_gregorian))
        elif args.to_hijri:
            _show("g2h", *_parse_date(args.to_hijri))
        else:
            return _interactive()
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
