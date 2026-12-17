# OCP-ABox-Serie (Deltas)

Die Stufen S01 bis S18 liegen als Deltas unter `deltas/`. S01 ist der vollständige Anfang (leere Basis). Jede folgende Stufe setzt auf der zusammengesetzten Vorgängerin auf. S17 und S18 sind Deltas auf S16 bzw. S17. S04 und S05 fügen keine Tripel hinzu. Es gibt keine `remove.ttl`. Keine Stufe entfernt Tripel.

Die Vollstufe `OCP_S16_Parthood_Valid.ttl` bleibt als Datei (im Dissertationstext genannt). Alle übrigen Stufen-Vollkopien entfallen. Zusammengesetzte Kopien erzeugt nur `--materialize` und werden nicht eingecheckt.

`SERIES.csv` (Semikolon): `stufe;basis;delta;remove;vollkopie;kanon_sha256`. `kanon_sha256` stammt aus `pruefung/delta_serien/phase0_basis/BASIS_HASHES.csv`. `vollkopie=1` nur bei S16.

## Aufruf

Aus diesem Paketordner:

```text
python _shared/series_compose.py --check ABOX/series
python _shared/series_compose.py --materialize ./materialize_ocp_voll ABOX/series
```

`--check` prüft die kanonischen Hashes, die Isomorphie der vorhandenen Vollstufe und das Monotonieprotokoll. `--materialize` schreibt jede zusammengesetzte Stufe unter dem heutigen Dateinamen in den Zielordner.
