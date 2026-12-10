import random
import argparse

# ==========================
# Parameter
# ==========================

parser = argparse.ArgumentParser(description="Fußgänger-Erkennungs-Simulation")
parser.add_argument("durchlaeufe", type=int, nargs='?', default=100000, help="Anzahl Durchläufe (default: 100000)")
parser.add_argument("--geschwindigkeit", type=float, default=30, help="Geschwindigkeit in km/h (default: 30)")
parser.add_argument("--reaktionszeit", type=float, default=0.1, help="Reaktionszeit in Sekunden (default: 0.1)")
parser.add_argument("--erkennungsraten", type=str, default="0.95", help="Erkennungsraten komma-getrennt (default: 0.95)")
args = parser.parse_args()

ERKENNUNGSRATEN = [float(rate.strip()) for rate in args.erkennungsraten.split(',')]

# Anzahl Durchläufe für Simulation
ANZAHL_DURCHLAEUFE = args.durchlaeufe

# Fahrzeug
GESCHWINDIGKEIT_KMH = args.geschwindigkeit
GESCHWINDIGKEIT_AUTO = GESCHWINDIGKEIT_KMH / 3.6  # m/s
REAKTIONSZEIT = args.reaktionszeit  # s

# Bremsweg für Gefahrenbremsung nach Fahrschulformel
BREMSWEG = ((GESCHWINDIGKEIT_KMH / 10) ** 2 / 2)

#Reaktionsweg
REAKTIONSWEG = GESCHWINDIGKEIT_AUTO * REAKTIONSZEIT

# Strecke
QUERUNG_POSITION = 100  # m

# Zeitpunkt zu dem das Auto den Überweg erreicht
T_AUTO = QUERUNG_POSITION / GESCHWINDIGKEIT_AUTO

# Fußgänger kann loslaufen wenn Auto noch 30m weg ist
T_START = (QUERUNG_POSITION - 30) / GESCHWINDIGKEIT_AUTO

# Fußgänger läuft nicht los wenn Auto näher als 5m (sieht das Auto)
T_MAX_START = (QUERUNG_POSITION - 5) / GESCHWINDIGKEIT_AUTO

# Fahrbahnbreite in Metern
FAHRBAHNBREITE = 6

# Fußgängertypen und deren Geschwindigkeit in m/s
FUSSGAENGER_TYPEN = {
    "Senior": 0.6,
    "Erwachsener": 1.4,
    "Kind": 2.0,
    "Rennendes Kind": 3.0
}

WITTERUNGS_FAKTOR = {
    "Trocken": 1.0,
    "Nass": 1.5,
    "Schnee": 3.0,
    "Eis": 7.0 
}

WITTERUNGS_WAHRSCHEINLICHKEIT = {
    "Trocken": 0.55,    # 55% der Zeit
    "Nass": 0.4,        # 40% der Zeit
    "Schnee": 0.04,     # 4% der Zeit
    "Eis": 0.01         # 1% der Zeit
}

# ==========================
# Simulation
# ==========================

ueberschrift_linie1 = f"Starte Fußgänger-Erkennungs-Simulation mit {ANZAHL_DURCHLAEUFE} Durchläufen:"
ueberschrift_linie2 = f"  Auto fährt mit {GESCHWINDIGKEIT_KMH} km/h, Reaktionszeit beträgt: {REAKTIONSZEIT}s"
print("-" * max(len(ueberschrift_linie1), len(ueberschrift_linie2)))
print(ueberschrift_linie1)
print(ueberschrift_linie2)

for erkennungsrate in ERKENNUNGSRATEN:

    kollisionen = 0
    gefahren_situationen = 0
    erfolgreiche_erkennung = 0

    for _ in range(ANZAHL_DURCHLAEUFE):

        # Fußgängertyp und Startzeit zufällig wählen
        v_fuss = random.choice(
            list(FUSSGAENGER_TYPEN.values())
        )
        startzeit = random.uniform(T_START, T_MAX_START)

        #Witterungsbedingung zufällig wählen und Anhalteweg berechnen
        witterung = random.choices(
            list(WITTERUNGS_FAKTOR.keys()),
            weights=[WITTERUNGS_WAHRSCHEINLICHKEIT[w] for w in WITTERUNGS_FAKTOR.keys()],
            k=1
        )[0]
        anhalteweg = REAKTIONSWEG + (BREMSWEG * WITTERUNGS_FAKTOR[witterung])

        # 2 Meter breite Dahrspur des Autos auf der Fahrbahn mit jeweils
        # einem Meter Abstand zum Fahrbahnrand (Gefahrenbereich)
        spur_beginn = random.uniform(1, FAHRBAHNBREITE - 3)
        spur_ende = spur_beginn + 2

        # Zeitfenster des Fußgängers im Gefahrenbereich
        t_ein = startzeit + spur_beginn / v_fuss
        t_aus = startzeit + spur_ende / v_fuss

        # Befindet sich der Fußgänger überhaupt im Gefahrenbereich,
        # wenn das Auto die Querungsstelle erreicht?
        in_gefahrenbereich = (t_ein <= T_AUTO <= t_aus)

        # Fußgänger befindet sich im Gefahrenbereich
        if in_gefahrenbereich:
            gefahren_situationen += 1
            # Sensor erkennt Fußgänger?
            erkannt = random.random() < erkennungsrate
            if erkannt:
                erfolgreiche_erkennung += 1

            # Zeitpunkt der Erkennung
            t_erkennung = startzeit

            # Position des Autos bei Erkennung
            auto_pos = GESCHWINDIGKEIT_AUTO * t_erkennung

            verbleibender_weg = (
                QUERUNG_POSITION - auto_pos
            )
            
            # Fahrzeug stoppt vor dem Fußgänger
            kann_anhalten = (
                erkannt
                and verbleibender_weg >= anhalteweg
            )

            if not kann_anhalten:
                kollisionen += 1


    # Unfallquoten berechnen
    quote_gesamt = (
        kollisionen
        / ANZAHL_DURCHLAEUFE
        * 100
    )

    if gefahren_situationen > 0:
        quote_gefahren_situationen = (
            kollisionen
            / gefahren_situationen
            * 100
        )
    else:
        quote_gefahren_situationen = 0
    
    print()
    print(f"  Erkennungsrate {erkennungsrate:.0%}:")
    print(f"    {kollisionen} Kollisionen")
    print(f"    {erfolgreiche_erkennung} erfolgreiche Erkennungen")
    print(f"    {gefahren_situationen} Gefahrensituationen")
    print(f"    Unfallquote gesamt: {quote_gesamt:.2f}% ")
    print(f"    Unfallquote Gefahrensituationen: {quote_gefahren_situationen:.2f}%")
print("-" * max(len(ueberschrift_linie1), len(ueberschrift_linie2)))