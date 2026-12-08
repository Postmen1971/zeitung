# -*- coding: utf-8 -*-
"""
BANDGALVANIK – Inhalte für die Rubrik in MORGEN-KNALLER (Aziz 08.12.2026).

Zugeschnitten auf Aziz' Linie (Band-zu-Band / Reel-to-Reel):
Vorbehandlung → U-Cleaner → E-Cleaner → Nickelaktivator → Nickel (12 Bäder) → Palladium-Strike (zurzeit aus)
→ Palladium → Goldaktivator → Gold → Gold-Stripper (cyanidisch) → Zinnaktivator → Zinn.

Jeden Tag ein anderer Tipp und eine „Station des Tages“ mit kurzer Prüfliste.
Allgemeine Praxis – verbindlich sind immer die Datenblätter der Lieferanten und die Betriebsanweisungen.
Eigene Tipps einfach unten in TIPPS ergänzen (Station, Titel, Text).
"""

# Die Linie in Reihenfolge: (Kurzname, Rolle, aktiv?)
LINIE = [
    ("Vorbehandlung", "Grobe Reinigung, Öl und Schmutz vom Stanzen runter", True),
    ("U-Cleaner", "Ultraschall-Entfettung: löst Fett auch aus Ecken und Kanten", True),
    ("E-Cleaner", "Elektrolytische Entfettung: Feinreinigung mit Strom", True),
    ("Nickelaktivator", "Säure nimmt Oxide ab – Oberfläche wird aktiv für Nickel", True),
    ("Nickel (12 Bäder)", "Sperrschicht und Grundlage für alles danach", True),
    ("Palladium-Strike", "Dünne Haftschicht vor dem Palladium – zurzeit ausgeschaltet", False),
    ("Palladium", "Kontaktschicht, hart und korrosionsfest", True),
    ("Goldaktivator", "Aktiviert die Oberfläche, damit das Gold haftet", True),
    ("Gold", "Dünne Goldschicht für den Kontakt", True),
    ("Gold-Stripper", "Cyanidisch – löst Gold dort, wo keins hin soll", True),
    ("Zinnaktivator", "Nimmt Oxide vom Nickel – Vorbereitung fürs Zinn", True),
    ("Zinn", "Lötbare Schicht, meist Mattzinn", True),
]

# (Station, Titel, Text) – Station = Name aus LINIE oder „Band & Strom“ / „Spülen“ / „Sicherheit“
TIPPS = [
    # ── Band & Strom (gilt für die ganze Linie) ──
    ("Band & Strom", "Schichtdicke kommt aus Strom mal Zeit",
     "Die Schicht wächst mit Stromdichte × Verweilzeit × Stromausbeute. Die Verweilzeit ist die aktive Badlänge geteilt durch die "
     "Bandgeschwindigkeit. Läuft das Band schneller, muss der Strom im gleichen Verhältnis mit hoch – sonst wird die Schicht dünner."),
    ("Band & Strom", "In Stromdichte denken, nicht in Ampere",
     "Ampere geteilt durch die benetzte Fläche ergibt die Stromdichte (A/dm²). Ändert sich Bandbreite, Teilegeometrie oder die "
     "Eintauchtiefe, ändert sich die Fläche – dann passt der alte Ampere-Wert nicht mehr."),
    ("Band & Strom", "Spannung im Schichtbuch mitschreiben",
     "Steigt bei gleichem Strom die Spannung am Gleichrichter, stimmt etwas nicht: verschmutzte Kontaktrollen, passive Anoden oder "
     "zu wenig Leitsalz. Wer die Spannung je Zelle notiert, sieht den Trend, bevor Ausschuss entsteht."),
    ("Band & Strom", "Kontaktrollen sauber halten",
     "Belag auf Stromrollen oder Schleifkontakten erhöht den Übergangswiderstand. Folge: Brandstellen, ungleichmäßige Schicht, "
     "im schlimmsten Fall Lichtbögen. Rollen regelmäßig prüfen und reinigen."),
    ("Band & Strom", "Schichtdicke an Rand und Mitte messen",
     "Am Bandrand und an Spitzen ist die Stromdichte höher – dort wird es dicker. Mit dem Röntgen-Messgerät (XRF) deshalb immer "
     "mehrere Stellen messen und die Messpositionen gleich halten, sonst vergleicht man Äpfel mit Birnen."),
    ("Band & Strom", "Bandlauf beobachten",
     "Flattert das Band oder läuft es schief, kann es Anoden oder Abschirmungen berühren – Kurzschluss und Brandstellen. "
     "Führungen, Bandspannung und Umlenkrollen gehören zur täglichen Sichtkontrolle."),
    ("Band & Strom", "Hull-Zelle bei Unklarheit",
     "Wenn die Schicht komisch aussieht, zeigt ein Hull-Zellen-Blech auf einen Blick: Glanzbereich, Anbrennen bei hoher, "
     "Verfärbung bei niedriger Stromdichte (oft Fremdmetalle). Das spart Rätselraten an der Anlage."),
    ("Band & Strom", "Analysen mit Uhrzeit",
     "Konzentration, pH, Temperatur und Dichte immer mit Uhrzeit und Durchsatz notieren. Ein einzelner Wert sagt wenig – "
     "die Entwicklung über Tage zeigt, wann ein Bad kippt."),
    # ── Spülen ──
    ("Spülen", "Kaskadenspüle spart Wasser",
     "Im Gegenstrom fließt frisches Wasser zuerst in die letzte Spüle und läuft von dort nach vorn. So wird mit wenig Wasser sauber "
     "gespült – die letzte Spüle bleibt die sauberste."),
    ("Spülen", "Leitfähigkeit verrät Verschleppung",
     "Steigt die Leitfähigkeit einer Spüle, kommt zu viel Badlösung mit oder der Zulauf ist zu klein. Ein Leitwert-Messgerät an der "
     "letzten Spüle ist die einfachste Frühwarnung."),
    ("Spülen", "Abquetschen und Abblasen",
     "Abquetschrollen und Luftmesser halten die Lösung im Bad. Das spart Chemie und – beim Gold – bares Geld. Verschlissene Rollen "
     "lassen einen Film durch: auf Riefen und Härte prüfen."),
    ("Spülen", "Nichts antrocknen lassen",
     "Zwischen Aktivator und nächstem Bad darf das Band nicht antrocknen, sonst bildet sich sofort wieder Oxid und die Haftung leidet. "
     "Bei Bandstillstand das Band nicht in aggressiven Bädern stehen lassen."),
    # ── Vorbehandlung ──
    ("Vorbehandlung", "Der Wasserbruchtest",
     "Nach der Entfettung Band kurz beobachten: Läuft ein geschlossener Wasserfilm ab, ist die Oberfläche fettfrei. Reißt der Film "
     "auf und bildet Inseln, ist noch Öl drauf – dann haftet später auch das Nickel nicht."),
    ("Vorbehandlung", "Stanzöl reichert sich an",
     "Mit jedem Meter Band kommt Öl in die Reiniger. Ölabscheider oder Skimmer laufen lassen und die Bäder nach Durchsatz erneuern, "
     "nicht nach Gefühl. Ein erschöpfter Reiniger ist die häufigste Ursache für Haftungsprobleme."),
    # ── U-Cleaner ──
    ("U-Cleaner", "Temperatur im Fenster halten",
     "Reiniger wirken mit Wärme besser, aber Ultraschall braucht Kavitation – und die wird schwächer, wenn das Bad zu heiß ist. "
     "Das Temperaturfenster aus dem Datenblatt ist der Kompromiss: nicht „lieber etwas wärmer“."),
    ("U-Cleaner", "Neuansatz erst entgasen",
     "Frisch angesetzte Bäder enthalten viel gelöste Luft, die den Ultraschall schluckt. Nach dem Neuansatz den Ultraschall eine "
     "Weile ohne Band laufen lassen, bis das Bad „ruhig“ arbeitet."),
    ("U-Cleaner", "Fallen Schwinger aus?",
     "Arbeitet ein Generator oder Schwinger nicht, wird eine Bandseite oder ein Bereich schlechter gereinigt. Leistungsanzeige der "
     "Generatoren und das typische Arbeitsgeräusch gehören zur Schichtkontrolle."),
    # ── E-Cleaner ──
    ("E-Cleaner", "Polung bewusst wählen",
     "Kathodisch (Band als Minuspol) entsteht Wasserstoff am Band – sehr gute Reinigung, aber gelöste Metalle können sich als lockerer "
     "Belag abscheiden. Anodisch entsteht Sauerstoff – kein Wasserstoff, aber Kupferlegierungen können anlaufen. Welche Polung bzw. "
     "Polwechsel bei eurem Grundmaterial richtig ist, steht im Datenblatt."),
    ("E-Cleaner", "Stromdichte nicht unterschätzen",
     "Zu wenig Strom reinigt schlecht, zu viel lässt das Band anlaufen oder brennen. Ändert sich das Material oder die Bandbreite, "
     "die Stromdichte im E-Cleaner gleich mit anpassen."),
    ("E-Cleaner", "Metalle im Reiniger",
     "Gelöstes Kupfer oder Zink im elektrolytischen Reiniger kann sich auf dem Band als dünner, schlecht haftender Film absetzen. "
     "Abplatzer nach dem Nickel? Dann auch den E-Cleaner prüfen und rechtzeitig erneuern."),
    # ── Nickelaktivator ──
    ("Nickelaktivator", "Aktivator wird mit der Zeit müde",
     "Mit jedem Meter lösen sich Metalle (vor allem Kupfer) im Aktivator. Steigt der Metallgehalt, aktiviert er schlechter. "
     "Nach Analyse oder Durchsatz erneuern, nicht erst, wenn die Haftung schon schlecht ist."),
    ("Nickelaktivator", "Kurze Wege ins Nickel",
     "Die aktivierte Oberfläche oxidiert an der Luft schnell wieder. Nach dem Aktivator nur kurz spülen und zügig ins Nickel – "
     "Bandstillstände an dieser Stelle sind kritisch."),
    ("Nickelaktivator", "Haftung schnell prüfen",
     "Biegeprobe (180° umbiegen) und Klebebandtest am Muster: Platzt die Schicht ab, liegt die Ursache meist vor dem Nickel – "
     "Reinigung oder Aktivierung."),
    # ── Nickel ──
    ("Nickel (12 Bäder)", "pH regelmäßig messen",
     "Der pH steigt im Nickel durch den Betrieb meist langsam an. Zu hoch: raue, spröde Schicht durch Hydroxid-Einschlüsse. "
     "Zu niedrig: schlechtere Stromausbeute. Nur mit der Säure korrigieren, die der Lieferant vorgibt."),
    ("Nickel (12 Bäder)", "Borsäure ist der Puffer",
     "Borsäure hält den pH direkt an der Oberfläche stabil. Fehlt sie, brennt die Schicht bei hoher Stromdichte an und es gibt Pits. "
     "Beim Nachdosieren gut lösen – sie löst sich in warmem Bad deutlich besser."),
    ("Nickel (12 Bäder)", "Pits haben meist drei Ursachen",
     "Kleine Krater entstehen durch Bläschen, die am Band hängen bleiben: zu wenig Netzmittel, Luft im Umwälzkreis (undichte Pumpe "
     "auf der Saugseite) oder organische Verunreinigung, z. B. eingeschlepptes Öl."),
    ("Nickel (12 Bäder)", "Aktivkohle mit Nachdosieren",
     "Eine Aktivkohle-Behandlung holt organische Verunreinigungen raus – aber auch Netzmittel und Zusätze. Danach also immer "
     "nachdosieren und mit Hull-Zelle prüfen."),
    ("Nickel (12 Bäder)", "Fremdmetalle mit Dummy entfernen",
     "Kupfer, Zink oder Eisen machen die Schicht im niedrigen Stromdichtebereich dunkel und matt. Mit Wellblech bei niedriger "
     "Stromdichte „dummy-plating“ fahren – das zieht die Fremdmetalle selektiv heraus."),
    ("Nickel (12 Bäder)", "Anodensäcke kontrollieren",
     "Löcher in Anodensäcken lassen Anodenschlamm ins Bad – das gibt raue Schichten und Knospen. Säcke regelmäßig sichten, "
     "Anodenmaterial rechtzeitig nachfüllen, damit die Anodenfläche nicht schrumpft."),
    ("Nickel (12 Bäder)", "12 Zellen – gleiche Bedingungen",
     "Bei mehreren Zellen lohnt der Vergleich: gleiche Temperatur, gleiche Umwälzung, plausible Strom- und Spannungswerte je Zelle. "
     "Fällt eine Zelle aus der Reihe (höhere Spannung, wärmer, anderes Aussehen), dort zuerst suchen."),
    ("Nickel (12 Bäder)", "Innenspannung und Biegen",
     "Zu hohe Innenspannung im Nickel führt zu Rissen beim Biegen oder Stanzen. Ursachen: Zusätze aus dem Gleichgewicht, "
     "Verunreinigungen, falsche Temperatur. Biegeprobe am Muster ist der schnelle Check."),
    ("Nickel (12 Bäder)", "Sulfamat-Nickel nicht überhitzen",
     "Falls ihr Sulfamat-Nickel fahrt: Über der Höchsttemperatur aus dem Datenblatt und bei zu niedrigem pH zersetzt sich Sulfamat "
     "langsam. Das erhöht die Spannung in der Schicht – die Grenze also wirklich einhalten."),
    # ── Palladium-Strike (aus) ──
    ("Palladium-Strike", "Ausgeschaltetes Bad richtig parken",
     "Ein stillgelegtes Bad trotzdem abdecken, gelegentlich umwälzen und vor dem Wiedereinschalten analysieren (pH, Palladium) "
     "und mit Musterband testen. So gibt es beim Neustart keine Überraschung."),
    ("Palladium-Strike", "Ohne Strike zählt jede Sekunde",
     "Solange der Strike aus ist, muss das Nickel frisch und aktiv ins Palladium kommen: kurze Wege, kein Antrocknen, und die Haftung "
     "Palladium auf Nickel öfter prüfen."),
    # ── Palladium ──
    ("Palladium", "Ammoniak verdunstet",
     "Viele Palladium- und Palladium-Nickel-Bäder arbeiten ammoniakalisch. Ammoniak verdunstet laufend, der pH fällt. "
     "pH oft messen und so nachstellen, wie es das Datenblatt sagt – Abdeckung und Absaugung helfen."),
    ("Palladium", "Edelmetall nach Amperestunden",
     "Palladium wird mit dem Strom verbraucht. Nach Amperestunden-Zähler nachdosieren und mit der Analyse bestätigen – "
     "so bleibt der Gehalt stabil und die Schicht gleichmäßig."),
    ("Palladium", "Legierung im Blick (PdNi)",
     "Bei Palladium-Nickel bestimmen das Verhältnis im Bad und die Stromdichte die Zusammensetzung der Schicht. "
     "Ändert sich die Bandgeschwindigkeit stark, die Legierung per XRF kontrollieren."),
    # ── Goldaktivator ──
    ("Goldaktivator", "Aktivator nicht ins Gold schleppen",
     "Der Aktivator soll die Oberfläche frisch machen – im Goldbad hat er nichts zu suchen. Gute Spüle dazwischen schützt das teure "
     "Goldbad vor Verunreinigung."),
    # ── Gold ──
    ("Gold", "Sparspüle gleich nach dem Gold",
     "Die erste Spüle nach dem Gold als Standspüle (Sparspüle) führen: Sie sammelt das ausgeschleppte Gold, das sich über "
     "Ionentauscher oder Elektrolyse zurückgewinnen lässt. Jedes Gramm zählt."),
    ("Gold", "Hartgold: Kobalt oder Nickel",
     "Hartgold enthält Kobalt oder Nickel als Härter. Gehalt und pH bestimmen Härte, Abrieb und Farbe. Regelmäßig analysieren – "
     "eine Farbveränderung ist oft das erste Zeichen."),
    ("Gold", "XRF mit Standards prüfen",
     "Bei Gold geht es um Zehntel Mikrometer – und um viel Geld. Das Messgerät regelmäßig mit Kalibrierstandards prüfen, "
     "sonst wird unbemerkt zu dick (teuer) oder zu dünn (Reklamation) beschichtet."),
    ("Gold", "Badalter über die Dichte",
     "Mit der Zeit reichern sich Leitsalz und Abbauprodukte an, die Dichte steigt. Irgendwann hilft nur eine Teilerneuerung – "
     "den Verlauf der Dichte im Schichtbuch verfolgen."),
    # ── Gold-Stripper (cyanidisch) ──
    ("Gold-Stripper", "Gold steckt im Stripper",
     "Die Stripper-Lösung enthält das abgelöste Gold. Nie einfach entsorgen, sondern zur Rückgewinnung geben und den Goldgehalt "
     "mitverfolgen."),
    ("Gold-Stripper", "Cyanid-Abwasser getrennt",
     "Cyanidhaltiges Abwasser gehört in die Cyanid-Entgiftung und darf nie mit sauren Abwässern zusammenkommen."),
    # ── Zinnaktivator ──
    ("Zinnaktivator", "Frisch rein ins Zinn",
     "Der Zinnaktivator nimmt die Oxide vom Nickel. Danach gilt wie beim Nickelaktivator: kurze Wege, nicht antrocknen, "
     "Aktivator nach Analyse erneuern."),
    # ── Zinn ──
    ("Zinn", "Zinn(II) will oxidieren",
     "Im Zinnbad oxidiert Zinn(II) zu Zinn(IV) – das gibt Trübung und Schlamm und am Ende raue Schichten. Luft nicht einwirbeln, "
     "Temperatur nicht höher als nötig, Filtration laufen lassen."),
    ("Zinn", "Whisker vermeiden",
     "Mattzinn auf einer Nickel-Sperrschicht ist der Standard gegen Zinn-Whisker. Schichtdicke einhalten und – falls der Kunde es "
     "vorgibt – Tempern oder Reflow nicht weglassen. Glanzzinn neigt stärker zu Whiskern."),
    ("Zinn", "Lötbarkeit prüfen",
     "Zu viel Glanzbildner, organische Einschlüsse oder Zinnoxid verschlechtern die Lötbarkeit. Benetzungstest am Muster und gute "
     "Endspüle mit sauberem Wasser – und das Band danach gut trocknen."),
    ("Zinn", "Anoden passivieren",
     "Lösliche Zinnanoden können passivieren, dann steigt die Spannung. Genug Anodenfläche, saubere Anodensäcke und ein Blick auf "
     "die Spannung je Zelle helfen."),
    ("Zinn", "Trocken ist fertig",
     "Nach der letzten Spüle muss das Band wirklich trocken sein. Restfeuchte gibt Flecken und Korrosion auf der Rolle. "
     "Die Leitfähigkeit der Endspüle niedrig halten."),
]

# Sicherheit beim cyanidischen Gold-Stripper – steht jeden Tag in der Rubrik
SICHERHEIT = [
    "Cyanid nie mit Säure in Kontakt bringen: Dabei entsteht hochgiftige Blausäure (HCN-Gas). Getrennte Wannen, Leitungen und Abwasser.",
    "Die Absaugung muss laufen, der Gaswarner muss funktionieren – vor Arbeitsbeginn prüfen.",
    "Schutzbrille bzw. Gesichtsschutz und chemikalienbeständige Handschuhe tragen; am Arbeitsplatz nicht essen und trinken.",
    "Was im Notfall zu tun ist, steht in der Betriebsanweisung – Notfallplan und Ersthelfer kennen.",
]

# Prüfliste je Station (Station des Tages)
PRUEFLISTE = {
    "Vorbehandlung": ["Temperatur und Konzentration laut Datenblatt", "Ölabscheider/Skimmer läuft", "Wasserbruchtest am Band"],
    "U-Cleaner": ["Generatoren zeigen Leistung", "Temperatur im Fenster", "Badstand und Ölfilm prüfen"],
    "E-Cleaner": ["Strom und Spannung plausibel", "Polung wie vorgegeben", "Band ohne Anlaufen"],
    "Nickelaktivator": ["Konzentration/Metallgehalt im Rahmen", "kurze Wege ins Nickel", "kein Antrocknen bei Stillstand"],
    "Nickel (12 Bäder)": ["pH und Temperatur je Zelle", "Spannung je Zelle im Vergleich", "Filter und Anodensäcke", "Netzmittel/Oberflächenspannung"],
    "Palladium-Strike": ["Bad abgedeckt und geparkt", "vor Neustart: Analyse + Musterband"],
    "Palladium": ["pH (Ammoniak) nachgestellt", "Palladium nach Amperestunden dosiert", "Schichtdicke/Legierung per XRF"],
    "Goldaktivator": ["Konzentration im Rahmen", "Spüle vor dem Gold sauber"],
    "Gold": ["Goldgehalt, pH, Dichte", "Sparspüle führen", "XRF mit Standard geprüft"],
    "Gold-Stripper": ["Absaugung und Gaswarner ok", "keine Säure in der Nähe", "Goldgehalt für Rückgewinnung notiert"],
    "Zinnaktivator": ["Konzentration im Rahmen", "zügig ins Zinn"],
    "Zinn": ["Bad klar, kein Schlamm", "Temperatur nicht zu hoch", "Lötbarkeit/Benetzung am Muster", "Band trocken aufgewickelt"],
}


def heute(tag: int):
    """(Tipp, Station, Prüfliste, Tipp von morgen) für den Tag `tag` (date.toordinal())."""
    tipp = TIPPS[tag % len(TIPPS)]
    station = LINIE[tag % len(LINIE)]
    return tipp, station, PRUEFLISTE.get(station[0], []), TIPPS[(tag + 1) % len(TIPPS)]
