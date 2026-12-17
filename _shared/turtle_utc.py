"""Zeitliterale in Turtle-Text einheitlich in UTC mit Z schreiben (Runde 4, Entscheidung Albrecht 17.10.2026).

rdflib normalisiert beim Einlesen ein "Z" zu "+00:00" und schreibt es so zurueck. Die cMod-Konvention ist
xsd:dateTime mit Zone, geschrieben in UTC mit Z. utc_z() wandelt jedes xsd:dateTime-Literal mit Offset
in denselben Zeitpunkt in UTC um und schreibt Z. Literale ohne Zone bleiben unveraendert (nicht raten)
und werden von utc_z_report() gemeldet.
"""
from __future__ import annotations

import datetime as _dt
import re

_DT = r'(?:xsd:dateTime|<http://www\.w3\.org/2001/XMLSchema#dateTime>)(?![A-Za-z])'
_LIT = re.compile(r'"(-?\d{4,}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?)(Z|[+-]\d\d:\d\d)?"\^\^(' + _DT + r')')


def _conv(m: re.Match) -> str:
    base, zone, dt = m.group(1), m.group(2), m.group(3)
    if zone is None or zone == "Z":
        return m.group(0)
    if zone in ("+00:00", "-00:00"):
        return f'"{base}Z"^^{dt}'
    frac = ""
    core = base
    if "." in base:
        core, frac = base.split(".", 1)
        frac = "." + frac
    t = _dt.datetime.fromisoformat(core + zone).astimezone(_dt.timezone.utc)
    return f'"{t.strftime("%Y-%m-%dT%H:%M:%S")}{frac}Z"^^{dt}'


def utc_z(text: str) -> str:
    """Alle xsd:dateTime-Literale mit Offset nach UTC umrechnen und mit Z schreiben."""
    return _LIT.sub(_conv, text)


def utc_z_report(text: str) -> list[tuple[int, str]]:
    """Zeilen mit xsd:dateTime-Literalen ohne Zone (werden nicht veraendert)."""
    out = []
    for i, line in enumerate(text.split("\n"), 1):
        for m in _LIT.finditer(line):
            if m.group(2) is None:
                out.append((i, m.group(0)))
    return out
