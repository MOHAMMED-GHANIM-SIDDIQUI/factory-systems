"""Turns a messy glass order into a checked draft that a person can approve.

The reader (rules or an AI model) only suggests values. This file decides what is
trustworthy: every field is checked against the text it came from, sizes are checked
against what the factory can make, and anything doubtful goes to a person with the
reason. A field that could not be read stays empty. It is never guessed.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

THICKNESSES_MM = (4, 5, 6, 8, 10, 12, 15, 19)
MIN_SIDE_MM, MAX_SIDE_MM = 100, 6000
OTHER_UNITS = ((r"\d\s*cm\b", 10), (r"\d\s*(?:in|inch|inches)\b", 25.4), (r"\d\s*m\b", 1000))


@dataclass
class Line:
    """One row of the order, as suggested by a reader."""

    glass: str | None
    thickness_mm: float | None
    width_mm: float | None
    height_mm: float | None
    quantity: int | None
    source: str  # the exact words this row came from
    area_sqm: float | None = None  # only if the customer wrote it
    problems: list[str] = field(default_factory=list)

    @property
    def ready(self) -> bool:
        return not self.problems


@dataclass
class Draft:
    customer_ref: str | None
    lines: list[Line]
    problems: list[str]

    @property
    def ready(self) -> bool:
        return not self.problems and all(line.ready for line in self.lines)

    @property
    def total_area_sqm(self) -> float | None:
        """Total area, or None while any size or quantity is missing."""
        if any(None in (l.width_mm, l.height_mm, l.quantity) for l in self.lines):
            return None
        return round(sum(l.width_mm * l.height_mm * l.quantity for l in self.lines) / 1e6, 3)


def read_order(text: str, reader) -> Draft:
    """Runs a reader over the text, then checks everything it says."""
    suggestion = reader(text)
    lines = [check_line(Line(**row), text) for row in suggestion.get("lines", [])]
    problems = []
    if not lines:
        problems.append("No order lines were found.")
    ref = suggestion.get("customer_ref")
    if ref and ref not in text:
        problems.append(f"Reference '{ref}' is not in the document.")
        ref = None
    if not ref:
        problems.append("The customer's order reference is missing.")
    seen = set()
    for line in lines:
        key = (line.glass, line.thickness_mm, line.width_mm, line.height_mm)
        if key in seen and None not in key:
            line.problems.append("Same glass and size as an earlier line. Check it is not listed twice.")
        seen.add(key)
    return Draft(ref, lines, problems)


def check_line(line: Line, text: str) -> Line:
    say = line.problems.append

    # 1. The words must really be in the document. This is what catches a model
    #    that has invented a row.
    if squash(line.source) not in squash(text):
        say("The source text for this line is not in the document.")

    # 2. Every number must appear in those words.
    for name, value in (
        ("thickness", line.thickness_mm),
        ("width", line.width_mm),
        ("height", line.height_mm),
        ("quantity", line.quantity),
    ):
        if value is None:
            say(f"The {name} could not be read.")
        elif not mentions(line.source, value, is_size=name in ("width", "height")):
            say(f"The {name} {value:g} is not in the source text.")

    # 3. The numbers must make sense for this factory.
    if line.thickness_mm is not None and line.thickness_mm not in THICKNESSES_MM:
        say(f"{line.thickness_mm:g} mm is not a standard thickness.")
    for name, side in (("width", line.width_mm), ("height", line.height_mm)):
        if side is not None and not MIN_SIDE_MM <= side <= MAX_SIDE_MM:
            say(f"The {name} {side:g} mm is outside {MIN_SIDE_MM} to {MAX_SIDE_MM} mm. Check the unit.")
    if line.quantity is not None and line.quantity < 1:
        say("The quantity must be at least 1.")
    if not line.glass:
        say("The glass type could not be read.")

    # 4. If the customer wrote an area, it has to agree with the sizes.
    if line.area_sqm is not None and None not in (line.width_mm, line.height_mm, line.quantity):
        worked_out = line.width_mm * line.height_mm * line.quantity / 1e6
        if abs(worked_out - line.area_sqm) > max(0.02, 0.01 * worked_out):
            say(f"The order says {line.area_sqm:g} sqm but the sizes give {worked_out:.2f} sqm.")
    return line


def squash(text: str) -> str:
    return " ".join(text.lower().split())


def mentions(source: str, value: float, is_size: bool = False) -> bool:
    """True if the number is written in the text on its own, not inside a longer number."""
    plain = re.sub(r"(?<=\d),(?=\d{3}\b)", "", source.lower())
    numbers = [float(n) for n in re.findall(r"\d+(?:\.\d+)?", plain)]
    # A size may be written in another unit, but only if that unit is there too.
    units = [1.0]
    if is_size:
        units += [size for pattern, size in OTHER_UNITS if re.search(pattern, plain)]
    return any(abs(value - n * unit) < 0.6 for n in numbers for unit in units)
