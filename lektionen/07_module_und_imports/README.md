# Lektion 07: Module, Imports, Pakete

Ab hier lesen wir kein einzelnes Skript mehr, sondern ein Projekt aus mehreren Dateien:
das [Übungsprojekt `daforecast`](../../uebungsprojekt/). Die Kernfrage beim Lesen lautet jetzt:
**Woher kommt dieser Name?**

## Begriffe

- **Modul:** eine `.py`-Datei. `config.py` ist das Modul `config`.
- **Paket:** ein Ordner mit Modulen, meist mit einer `__init__.py`. `daforecast/` ist ein Paket,
  `daforecast/models/` ein Unterpaket.
- **Punktpfad:** `daforecast.models.naive` heißt Ordner `daforecast`, Ordner `models`, Datei `naive.py`.

## Zwei Formen von `import`

```
import daforecast.config as cfg            # Name cfg zeigt auf das Modul-Objekt
from daforecast.config import AREA         # Name AREA zeigt auf das Objekt hinter config.AREA
```

Ein Modul ist selbst ein Objekt, seine Variablen sind dessen Attribute (`cfg.AREA`).
`from … import` klebt ein **eigenes Etikett** im aktuellen Modul an dasselbe Objekt. Es gelten die
Regeln aus Lektion 01: Umkleben (`cfg.X = 48`) wirkt nicht auf andere Etiketten, Verändern
(`FEATURES.append`) sehen alle.

**R-Vergleich:** `library(dplyr)` schüttet alle Namen in den Suchpfad. In Python gibt es nur die
Namen, die ausdrücklich importiert wurden. `from x import *` wäre das Gegenstück zu `library()` und
gilt als schlechter Stil. `cfg.AREA` entspricht `pkg::name`.

## Was beim Import passiert

Beim ersten `import` wird die Datei **von oben nach unten ausgeführt**, genau einmal pro Prozess.
`def` und `class` legen dabei nur Namen an. Aufrufe auf oberster Ebene laufen dagegen wirklich.

Jedes Modul kennt seinen Namen in `__name__`. Für die Datei, die direkt gestartet wurde, ist das
`"__main__"`. Daher das Muster am Ende vieler Skripte:

```
if __name__ == "__main__":
    main()
```

Gestartet läuft `main()`, importiert nicht.

## Pakete und `__init__.py`

`import daforecast` führt nur `daforecast/__init__.py` aus. Untermodule sind erst da, wenn
irgendjemand sie importiert hat. Eine `__init__.py` kann Namen aus Untermodulen weiterreichen:

```
from .naive import MeanModel      # in daforecast/models/__init__.py
```

Dann genügt außen `from daforecast.models import MeanModel`. Definiert ist die Klasse trotzdem in
`naive.py`. Ein Punkt heißt „dieses Paket“, zwei Punkte heißen „das Paket darüber“.

## Lesestrategien

- **Erst die Imports lesen.** Sie sind das Inhaltsverzeichnis der Abhängigkeiten.
- **Jeden unbekannten Namen zurückverfolgen:** oben in der Datei importiert, in der Datei
  definiert, oder eingebaut. Sonst gibt es nichts.
- **Bei `from paket import X`:** in `paket/__init__.py` nachsehen, wohin es weiterzeigt.
- **Methode nicht in der Klasse gefunden?** In der Elternklasse suchen (Lektion 06), oft in
  einer anderen Datei.
