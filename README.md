# Fußgänger-Erkennungs-Simulation

Eine Monte-Carlo-Simulation zur Bewertung der Sicherheit autonomer (oder menschlich geführter) Fahrzeuge bei der Erkennung von Fußgängern, die eine Straße queren.
Eine Monte-Carlo-Simulation ist ein mathematisches Verfahren, das komplexe oder unsichere Vorgänge durch tausendfaches Durchspielen mit Zufallszahlen berechnet.

**Wichtig:** In dieser Simulation hat das Fahrzeug Vorrang. Der Fußgänger beachtet den Verkehr nicht und läuft unabhängig vom sich nähernden Auto über die Straße – das Auto muss erkennen und bremsen.

## Überblick

Die Simulation modelliert ein realistisches Szenario:

- **Auto**: Ein Auto fährt mit festgelegter Geschwindigkeit auf einer geraden, 6 Meter breiten Straße (Einbahnverkehr). Es nutzt eine zufällig positionierte, 2 Meter breite Spur mit je 1 Meter Abstand zu beiden Straßenrändern.

- **Fußgänger**: Ein Fußgänger läuft auf die Straße, ohne das sich nähernde Auto zu beachten. Er startet zu laufen, wenn das Auto noch 30–5 Meter entfernt ist (zufällig bestimmt). Sein Lauftempo wird ebenfalls zufällig gewählt: Senior, Erwachsener, Kind oder Rennendes Kind.

- **Gefahrenzone**: Der Fußgänger befindet sich in der Gefahrenzone, solange er sich beim Überqueren in der Fahrspur des Autos befindet.

- **Fußgängererkennung**: Die Erkennungsrate für Fußgänger des Systems fließt als Prozentwert in die Simulation ein.

- **Bremsweg**: Der Bremsweg wird nach der Faustformel für Notbremsung `((Geschwindigkeit km/h ÷ 10)² ÷ 2)` berechnet. Zusätzlich wird eine zufällige Witterungsbedingung (gewichtet) gewählt und der Bremsweg mit einem entsprechenden Faktor multipliziert.

- **Ergebnis**: Die Simulation berechnet für jeden Durchlauf, ob es zu einer Kollision kommt und ob diese durch erfolgreiche Fußgängererkennung und anschließende Notbremsung verhindert werden kann. 

## Installation

Keine externe Abhängigkeiten erforderlich – nur Python 3.6+

```bash
python simulation.py --help
```

## Verwendung

### Basis-Aufruf
```bash
python simulation.py
```
Führt 100.000 Durchläufe mit 30 km/h durch.

### Mit Parametern

```bash
# Anzahl Durchläufe angeben
python simulation.py 100000

# Geschwindigkeit setzen
python simulation.py 100000 --geschwindigkeit 50

# Erkennungsraten ändern
python simulation.py 100000 --erkennungsraten "0.90,0.95,0.99"

# Reaktionszeit ändern
python simulation.py 50000 --reaktionszeit 0.15

# Alles kombiniert
python simulation.py 100000 --geschwindigkeit 50 --erkennungsraten "0.80,0.90,1.00" --reaktionszeit 0.1
```

## Parameter

| Parameter | Typ | Standard | Beschreibung |
|-----------|-----|----------|-------------|
| `durchlaeufe` | int | 100000 | Anzahl der Simulationsdurchläufe |
| `--geschwindigkeit` | float | 30 | Fahrzeuggeschwindigkeit in km/h |
| `--reaktionszeit` | float | 0.1 | Reaktionszeit des Systems in Sekunden |
| `--erkennungsraten` | str | 0.80,0.85,0.90,0.95,0.99,1.00 | Komma-getrennte Erkennungsraten (0–1) |

## Ausgabe

Die Simulation gibt für jede Erkennungsrate folgende Statistiken aus:

```
Erkennungsrate ...%:
  ... Kollisionen
  ... erfolgreiche Erkennungen
  ... Gefahrensituationen
  Unfallquote gesamt: ...%
  Unfallquote Gefahrensituationen: ...%
```

**Bedeutung:**
- **Kollisionen**: Anzahl der simulierten Unfälle
- **erfolgreiche Erkennungen**: Anzahl der Fälle, in denen der Fußgänger erkannt wurde
- **Gefahrensituationen**: Anzahl der Szenarien, in denen ein Fußgänger tatsächlich in der Fahrspur war
- **Unfallquote gesamt**: Kollisionen / alle Durchläufe
- **Unfallquote Gefahrensituationen**: Kollisionen / Gefahrensituationen

## Modell-Parameter

Die Simulation nutzt folgende realistische Werte:

### Fahrzeug
- **Bremsweg (Fahrschulformel)**: `(Geschwindigkeit km/h ÷ 10)² ÷ 2` * gewichteter Faktor für Witterung
- **Reaktionszeit**: 0.1 Sekunden als default (Standard für autonome Systeme)

### Fußgänger-Typen
| Typ | Geschwindigkeit |
|-----|-----------------|
| Senior | 0.6 m/s (2.2 km/h) |
| Erwachsener | 1.4 m/s (5.0 km/h) |
| Kind | 2.0 m/s (7.2 km/h) |
| Rennendes Kind | 3.0 m/s (10.8 km/h) |

### Witterungsbedingungen
| Bedingung | Faktor | Wahrscheinlichkeit |
|-----------|--------|-------------------|
| Trocken | 1.0x | 55% |
| Nass | 1.5x | 40% |
| Schnee | 3.0x | 4% |
| Eis | 7.0x | 1% |

## Schaubild des Versuchsaufbaus

![Versuchsaufbau der Fußgänger-Erkennungs-Simulation](Versuchsaufbau.png)
Dieses Schaubild wurde anhand des Python-Codes und der README mithilfe von KI erstellt.