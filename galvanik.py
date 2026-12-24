# -*- coding: utf-8 -*-
"""
BANDGALVANIK – Inhalte für die Rubrik in MORGEN-KNALLER (Aziz 08.12.2026).

Zugeschnitten auf Aziz' Linie (Band-zu-Band / Reel-to-Reel), Grundmaterial CuNi2Si und CuSn6:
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

# ── 100 weitere Tipps (Aziz 09.12.2026: „weitere 100 Stück“) ──
TIPPS += [
    # ── Band & Strom ──
    ("Band & Strom", "Faustregel Nickel: 0,2 µm pro Minute",
     "Bei 1 A/dm² und voller Stromausbeute wachsen im Nickel etwa 0,2 µm pro Minute (ca. 12 µm pro Stunde). Doppelte Stromdichte "
     "oder doppelte Verweilzeit gibt ungefähr die doppelte Schicht. So lässt sich schnell abschätzen, ob ein Messwert plausibel ist."),
    ("Band & Strom", "Faustregel Zinn: 0,5 µm pro Minute",
     "Zinn aus Zinn(II)-Bädern wächst bei 1 A/dm² und voller Stromausbeute etwa 0,5 µm pro Minute. Weicht die gemessene Dicke "
     "deutlich von der Rechnung ab, stimmt die Stromausbeute nicht – dann das Bad prüfen, nicht nur den Strom hochdrehen."),
    ("Band & Strom", "Gold hat eine schlechte Stromausbeute",
     "Saure Hartgoldbäder scheiden oft nur mit einem Teil des Stroms Gold ab, der Rest geht in Wasserstoff. Deshalb gilt beim Gold "
     "besonders: die Dicke messen, nicht rechnen. Ändert sich die Ausbeute, ändert sich bei gleichem Strom auch die Schicht."),
    ("Band & Strom", "Strom mit der Bandgeschwindigkeit koppeln",
     "Beim Hoch- und Runterfahren der Linie muss der Strom im gleichen Verhältnis mitgehen. Ist die Kopplung aus oder falsch "
     "eingestellt, sind die Meter beim Anfahren zu dünn oder zu dick – diese Meter markieren und gesondert prüfen."),
    ("Band & Strom", "Anfahren nach Stillstand",
     "Erst wenn alle Bäder Temperatur haben und das Band läuft, den Strom zuschalten. Die ersten Meter nach dem Anfahren als Muster "
     "nehmen und messen, bevor man wieder „normal“ produziert."),
    ("Band & Strom", "Anodenabstand gleichmäßig halten",
     "Ein verbogener Anodenkorb oder eine schief hängende Anode bedeutet ungleichen Abstand zum Band – das gibt Streifen und "
     "unterschiedliche Dicken über die Breite. Nach jeder Wartung den Abstand kontrollieren."),
    ("Band & Strom", "Blenden gegen dicke Ränder",
     "Abschirmungen und Blenden nehmen den Rändern Strom weg, damit die Kanten nicht zu dick werden. Nach Umbauten oder Reinigung "
     "prüfen, ob die Blenden wieder an der richtigen Stelle sitzen – sonst steigt die Randdicke sofort."),
    ("Band & Strom", "Warme Verbindungen finden",
     "Lockere oder korrodierte Verbindungen an Stromschienen und Kabeln werden warm und kosten Spannung. Eine Wärmebildkamera "
     "findet solche Stellen in Minuten – am besten bei voller Last regelmäßig durchgehen."),
    ("Band & Strom", "Streuströme in Spülen",
     "Fließt Strom über Spülen, Rohre oder das Band in Bereiche, wo er nicht hingehört, gibt es Anlaufen oder ungewollte "
     "Abscheidung in der Spüle. Isolierte Rollen und Leitungen in Ordnung halten, Verfärbungen in Spülen ernst nehmen."),
    ("Band & Strom", "Stromausbeute selbst prüfen",
     "Berechnete Dicke (aus Strom und Zeit) mit der gemessenen XRF-Dicke vergleichen. Sinkt das Verhältnis über Tage, kippt meist "
     "das Bad: Zusätze, Temperatur, Verunreinigung. Ein einfacher Wert fürs Schichtbuch."),
    ("Band & Strom", "Welligkeit des Gleichrichters",
     "Ein defekter Gleichrichter oder eine ausgefallene Phase lässt den Strom stärker schwanken. Das kann Aussehen und Härte der "
     "Schicht verändern. Sieht eine Zelle plötzlich anders aus, auch den Gleichrichter prüfen lassen."),
    ("Band & Strom", "Artikelwechsel sauber dokumentieren",
     "Bei jedem Artikelwechsel Bandgeschwindigkeit, Ströme je Zelle und Sollwerte ins Schichtbuch. Kommt später eine Reklamation, "
     "lässt sich genau nachvollziehen, mit welchen Einstellungen gefahren wurde."),

    # ── Spülen ──
    ("Spülen", "Zwei Stufen statt eine",
     "Eine zweistufige Kaskade braucht für das gleiche Spülergebnis nur einen Bruchteil des Wassers einer einzelnen Spüle. "
     "Wer Wasser sparen will, spart es über die Stufen – nicht durch weniger Zulauf."),
    ("Spülen", "VE-Wasser vor Edelmetall und am Ende",
     "Vor den Edelmetallbädern und in der Endspüle vollentsalztes Wasser verwenden. Kalk und Chlorid aus Stadtwasser geben Flecken "
     "und können die Bäder verunreinigen."),
    ("Spülen", "Sprühbild täglich anschauen",
     "Verstopfte Spritzdüsen spülen nur einen Teil der Bandbreite. Ein kurzer Blick aufs Sprühbild zu Schichtbeginn verhindert "
     "Streifen und Verschleppung auf einer Bandseite."),
    ("Spülen", "Zulauf nicht zudrehen",
     "Den Wasserzulauf einer Spüle „zum Sparen“ zu drosseln, rächt sich durch Verschleppung ins nächste Bad. Durchflussmesser "
     "an den Spülen zeigen, ob die eingestellte Menge wirklich fließt."),
    ("Spülen", "Standspüle zurück ins Nickel",
     "Warme Nickelbäder verdunsten Wasser. Die erste Spüle nach dem Nickel als Standspüle führen und damit den Badstand auffüllen – "
     "so kommt ausgeschlepptes Nickel zurück und es fällt weniger Abwasser an."),
    ("Spülen", "Beläge in Spülen entfernen",
     "In Spülen bilden sich mit der Zeit Beläge, Kalk oder Algen. Die lösen sich und landen als Partikel auf dem Band. "
     "Spülwannen bei Stillständen mitreinigen."),
    ("Spülen", "Warmspüle vor dem Trockner",
     "Eine warme letzte Spüle mit sauberem VE-Wasser lässt das Band schneller und fleckenfrei trocknen. Das Wasser dort besonders "
     "sauber halten – alles, was drin ist, bleibt als Fleck auf der Oberfläche."),
    ("Spülen", "Spüle vor dem Stripper ist Pflicht",
     "Vor und nach dem cyanidischen Gold-Stripper muss gründlich gespült werden. Kommt Säure aus den Nachbarbädern in Kontakt mit "
     "Cyanid, entsteht giftiges Gas – diese Spülen nie auslassen oder zusammenlegen."),

    # ── Vorbehandlung ──
    ("Vorbehandlung", "Neues Grundmaterial = neu prüfen",
     "Bronze, Messing, Kupfer oder Stahl reagieren unterschiedlich auf Reiniger und Aktivator. Bei einem Materialwechsel Erstmuster "
     "mit Haftungstest fahren, auch wenn der Artikel „fast gleich“ aussieht."),
    ("Vorbehandlung", "Ältere Coils brauchen mehr",
     "Lange gelagertes Band ist stärker angelaufen oder oxidiert. Solche Coils am Anfang genau beobachten – manchmal reicht die "
     "normale Aktivierung nicht und die Haftung leidet."),
    ("Vorbehandlung", "Saubere Handschuhe beim Einfädeln",
     "Fingerabdrücke enthalten Fett und Salz und gehen durch die Reinigung nicht immer ganz weg. Beim Einfädeln und Spleißen "
     "saubere Handschuhe tragen."),
    ("Vorbehandlung", "Späne und Stanzreste rausfiltern",
     "Metallspäne vom Stanzen landen im Reiniger und wandern weiter. Filter und Siebe regelmäßig leeren – Späne im Nickel geben "
     "Knospen und Rauigkeit."),
    ("Vorbehandlung", "Schaum ist kein gutes Zeichen",
     "Starker Schaum im Reiniger wird mit dem Band ausgetragen und kann Spülen und Bäder belasten. Entschäumer nur nach Vorgabe "
     "des Lieferanten einsetzen und die Ursache suchen."),

    # ── U-Cleaner ──
    ("U-Cleaner", "Badstand über den Schwingern",
     "Die Ultraschall-Schwinger müssen immer vollständig bedeckt sein. Zu niedriger Badstand reinigt schlechter und kann die "
     "Schwinger beschädigen – Badstand zu Schichtbeginn prüfen."),
    ("U-Cleaner", "Schlamm dämpft den Ultraschall",
     "Bodensatz und Schlamm in der Wanne schlucken Ultraschall-Energie. Beim Badwechsel die Wanne gründlich reinigen, sonst "
     "reinigt das frische Bad schlechter als erwartet."),
    ("U-Cleaner", "Alufolie zeigt die Wirkung",
     "Ein Stück Haushalts-Alufolie kurz ins Bad halten: Wo die Folie Löcher und Dellen bekommt, arbeitet der Ultraschall. "
     "Bleibt eine Stelle glatt, ist dort ein Schwinger schwach."),
    ("U-Cleaner", "Ölfilm nicht wieder aufnehmen",
     "Schwimmt Öl auf der Oberfläche, nimmt das Band es beim Austritt wieder mit. Überlauf und Skimmer müssen laufen, damit die "
     "Oberfläche an der Austrittsstelle sauber ist."),

    # ── E-Cleaner ──
    ("E-Cleaner", "Federstahl und Wasserstoff",
     "Bei kathodischer Reinigung entsteht Wasserstoff am Band. Hochfeste Stähle können dadurch verspröden. Falls ihr solches "
     "Material fahrt: Vorgaben zu Polung und Nachbehandlung genau einhalten."),
    ("E-Cleaner", "Gleichmäßige Gasbläschen",
     "Ein gut arbeitender E-Cleaner zeigt gleichmäßige Gasentwicklung über die ganze Bandbreite. Ist sie einseitig oder fleckig, "
     "stimmt der Kontakt oder der Elektrodenabstand nicht."),
    ("E-Cleaner", "Elektroden sauber halten",
     "Beläge auf den Elektroden erhöhen die Spannung und verteilen den Strom ungleich. Elektroden beim Badwechsel reinigen und "
     "auf festen Sitz prüfen."),
    ("E-Cleaner", "Gut spülen vor dem Aktivator",
     "Alkalischer Reiniger, der in den sauren Aktivator verschleppt wird, neutralisiert ihn und macht ihn schneller müde. "
     "Die Spüle zwischen E-Cleaner und Aktivator ist deshalb wichtig."),
    ("E-Cleaner", "Wechsel nach Durchsatz",
     "Notiert, wie viele Meter oder Quadratmeter seit dem letzten Ansatz gelaufen sind. So wechselt man den Reiniger nach Plan und "
     "nicht erst, wenn Haftungsfehler auftauchen."),

    # ── Nickelaktivator ──
    ("Nickelaktivator", "Blaue Farbe = Kupfer",
     "Färbt sich der Aktivator langsam bläulich, hat sich Kupfer aus dem Grundmaterial angereichert. Das ist ein grobes, aber "
     "schnelles Zeichen, dass Analyse oder Erneuerung fällig ist."),
    ("Nickelaktivator", "Kein Werkzeug ins Bad",
     "Stahlwerkzeug oder heruntergefallene Teile lösen sich im sauren Aktivator auf und bringen Eisen ins Bad. Teile sofort "
     "herausholen – das Eisen wandert sonst weiter ins Nickel."),
    ("Nickelaktivator", "Säure passend zum Nickel",
     "Welche Säure im Aktivator verwendet wird, hängt vom Nickelbad ab – sonst schleppt man fremde Anionen ein. Nur die vom "
     "Lieferanten vorgegebene Säure und Konzentration verwenden."),
    ("Nickelaktivator", "Konzentration nachschärfen",
     "Durch Verschleppung und Verbrauch sinkt die Säurekonzentration. Regelmäßig titrieren und nach Vorgabe nachschärfen – ein "
     "schwacher Aktivator ist eine häufige Ursache für Abplatzer."),

    # ── Nickel (12 Bäder) ──
    ("Nickel (12 Bäder)", "Temperatur je Zelle",
     "Ein zu kaltes Nickelbad brennt bei hoher Stromdichte schneller an und gibt spröde Schichten. Heizungen und Thermostate der "
     "Zellen vergleichen – eine kalte Zelle fällt sonst erst am Ausschuss auf."),
    ("Nickel (12 Bäder)", "Nickelgehalt steigt langsam",
     "Lösliche Anoden lösen oft etwas mehr Nickel, als am Band abgeschieden wird. Der Nickelgehalt kann deshalb langsam steigen. "
     "Regelmäßig analysieren und nach Vorgabe verdünnen statt raten."),
    ("Nickel (12 Bäder)", "Chlorid hilft den Anoden",
     "Chlorid sorgt dafür, dass sich die Nickelanoden gut auflösen. Zu viel Chlorid erhöht aber die Spannung in der Schicht. "
     "Den Chloridgehalt im Rahmen des Datenblatts halten."),
    ("Nickel (12 Bäder)", "Filter rechtzeitig wechseln",
     "Steigt der Druck vor dem Filter, ist er voll und filtert schlechter. Druck regelmäßig ablesen, Filterkerzen nach Plan "
     "wechseln – Partikel im Bad sind die häufigste Ursache für Knospen."),
    ("Nickel (12 Bäder)", "Netzmittel messen statt schätzen",
     "Die Oberflächenspannung zeigt, ob genug Netzmittel im Bad ist. Mit einem Tensiometer oder Stalagmometer messen und "
     "nachdosieren, bevor Pits auftreten."),
    ("Nickel (12 Bäder)", "Mindestdicke als Sperrschicht",
     "Das Nickel verhindert, dass Kupfer in Gold und Zinn diffundiert. Ist es zu dünn, wird die Oberfläche mit der Zeit schlechter "
     "lötbar oder verfärbt sich. Die Mindestdicke laut Zeichnung immer einhalten."),
    ("Nickel (12 Bäder)", "Eisen mit dem Magnet fischen",
     "Heruntergefallene Stahlteile lösen sich im Nickel und machen die Schicht rau. Mit einem Magnet am Stiel den Wannenboden "
     "abfahren, wenn etwas hineingefallen ist."),
    ("Nickel (12 Bäder)", "Anströmung gegen Bläschen",
     "Gleichmäßige Umwälzung und Anströmung des Bandes lösen Wasserstoffbläschen ab, bevor Pits entstehen. Ausgefallene Pumpen "
     "oder verstopfte Düsen erkennt man an plötzlichen Pits in einer Zelle."),
    ("Nickel (12 Bäder)", "Dichte als schnelle Kontrolle",
     "Die Dichte (Aräometer) zeigt grob, ob der Salzgehalt stimmt. Sie ersetzt keine Analyse, aber eine plötzliche Änderung "
     "verrät Verdünnung durch Wasser oder zu viel Verdunstung."),
    ("Nickel (12 Bäder)", "Übers Wochenende richtig parken",
     "Bei längerem Stillstand Bäder abdecken und vor dem Start pH, Temperatur und Badstand prüfen. Ein kurzer Hull-Zellen-Test "
     "nach dem Wochenende spart Ausschuss am Montagmorgen."),
    ("Nickel (12 Bäder)", "Glanzbildner mit Maß",
     "Glanzzusätze erhöhen Härte und Spannung. Für Kontaktbänder, die später gebogen oder gelötet werden, ist oft Matt- oder "
     "Halbglanznickel vorgegeben. Nur die Zusätze verwenden, die zum Artikel passen."),
    ("Nickel (12 Bäder)", "Dunkle Stellen bei wenig Strom",
     "Wird die Schicht dort dunkel, wo wenig Strom ankommt (Löcher, Innenkanten), sind oft Kupfer oder Zink im Bad. Hull-Zelle "
     "machen und ggf. mit Dummy-Blech bei niedriger Stromdichte reinigen."),
    ("Nickel (12 Bäder)", "Anodenkontakt prüfen",
     "Lockere Haken oder korrodierte Kontakte an den Anodenkörben bringen Ungleichgewicht zwischen den Zellen. Beim Nachfüllen "
     "von Anodenmaterial auch die Kontakte anschauen."),

    # ── Palladium-Strike ──
    ("Palladium-Strike", "Bei Haftungsproblemen zuerst hier",
     "Gibt es Abplatzer von Palladium auf Nickel, ist das Wiedereinschalten des Strikes eine der ersten Maßnahmen, die man mit "
     "der Technik besprechen sollte."),
    ("Palladium-Strike", "Edelmetall im stillen Bad",
     "Auch ein ausgeschaltetes Strike-Bad enthält wertvolles Palladium. Nicht verwerfen, sondern parken oder zur Rückgewinnung geben."),
    ("Palladium-Strike", "Vorher und nachher vergleichen",
     "Im Schichtbuch festhalten, seit wann der Strike aus ist, und die Haftungstests davor und danach vergleichen. So sieht man, "
     "ob die Linie ohne Strike genauso sicher läuft."),

    # ── Palladium ──
    ("Palladium", "Dünnes Palladium ist porös",
     "Sehr dünne Palladiumschichten haben Poren. Darunter schützt das Nickel. Fehlt Nickeldicke, kann Korrosion durch die Poren "
     "kommen – Schichtaufbau als Ganzes sehen."),
    ("Palladium", "Wasserstoff im Palladium",
     "Palladium nimmt bei der Abscheidung Wasserstoff auf. Zu hohe Stromdichte erhöht das und kann zu Spannungsrissen führen. "
     "Im Stromdichte-Fenster des Datenblatts bleiben."),
    ("Palladium", "Farbe verrät die Stromdichte",
     "Palladium soll hell und gleichmäßig aussehen. Dunkle oder graue Stellen deuten auf zu hohe Stromdichte oder Verunreinigung hin."),
    ("Palladium", "Feinfiltration",
     "Schon kleine Partikel geben im dünnen Palladium sichtbare Knospen. Feinfilter laufen lassen und rechtzeitig wechseln."),
    ("Palladium", "Sparspüle auch beim Palladium",
     "Was beim Gold gilt, lohnt sich beim Palladium auch: erste Spüle als Standspüle führen und das ausgeschleppte Palladium "
     "zurückgewinnen."),
    ("Palladium", "Temperatur stabil halten",
     "Schwankende Temperatur verändert die Abscheidung und bei PdNi die Legierung. Thermostate prüfen und Temperatur mit "
     "Uhrzeit notieren."),
    ("Palladium", "Gold schützt das Palladium",
     "Ein dünner Goldflash auf dem Palladium verbessert Kontaktwiderstand und Steckverhalten. Fehlt das Gold an Stellen, liegt "
     "das Palladium frei – XRF-Messung auch auf die Goldfläche ausrichten."),

    # ── Goldaktivator ──
    ("Goldaktivator", "Palladium wird schnell passiv",
     "Eine Palladiumoberfläche verliert ihre Aktivität schnell an der Luft. Kurze Wege durch Aktivator und Spüle ins Gold sind "
     "wichtig für die Haftung."),
    ("Goldaktivator", "Säure verschiebt den Gold-pH",
     "Verschleppte Säure aus dem Aktivator senkt den pH im Goldbad. Gute Spüle dazwischen hält das Goldbad stabil."),
    ("Goldaktivator", "Nach Plan erneuern",
     "Auch der Goldaktivator reichert Metalle an und wird schwächer. Nach Analyse oder Durchsatz erneuern, nicht erst bei "
     "Haftungsproblemen."),

    # ── Gold ──
    ("Gold", "pH ist beim Gold entscheidend",
     "Der pH beeinflusst Härte, Farbe und Abscheidung. Regelmäßig messen und nur mit den Mitteln korrigieren, die der Lieferant "
     "vorgibt."),
    ("Gold", "Gold nach Amperestunden",
     "Gold wird mit dem Strom verbraucht. Nach Amperestunden-Zähler nachdosieren und den Goldgehalt mit der Analyse bestätigen."),
    ("Gold", "Braune Stellen = verbrannt",
     "Braune oder fleckige Goldschicht kommt oft von zu hoher Stromdichte oder zu wenig Gold im Bad. Strom, Goldgehalt und "
     "Anströmung prüfen."),
    ("Gold", "Platinierte Anoden verschleißen",
     "Unlösliche Anoden aus platiniertem Titan verlieren mit der Zeit ihre Beschichtung. Dann steigt die Spannung und die "
     "Verteilung wird ungleich – Anoden regelmäßig sichten."),
    ("Gold", "Monatliche Goldbilanz",
     "Eingesetztes Gold mit dem abgeschiedenen (aus Fläche × Dicke) vergleichen. Eine große Lücke zeigt Ausschleppung oder "
     "zu dicke Schichten – beides kostet viel Geld."),
    ("Gold", "Nicht mit bloßen Händen",
     "Fingerabdrücke auf Gold erhöhen den Kontaktwiderstand und können Flecken machen. Goldbeschichtetes Band nur mit "
     "Handschuhen anfassen."),
    ("Gold", "Fremdmetalle ändern die Farbe",
     "Eingeschlepptes Nickel oder Kupfer verändert Farbe und Härte des Goldes. Gute Spülen davor und regelmäßige Analyse "
     "halten das Bad sauber."),
    ("Gold", "Porosität im Labor prüfen",
     "Bei dünnem Gold zeigt ein Porositätstest, ob die Schicht dicht genug ist. Bei Reklamationen wegen Korrosion ist das einer "
     "der ersten Tests."),

    # ── Gold-Stripper ──
    ("Gold-Stripper", "Stripper wird langsamer",
     "Je mehr Gold im Stripper gelöst ist, desto langsamer arbeitet er. Goldgehalt mitverfolgen und rechtzeitig erneuern – "
     "die alte Lösung geht zur Rückgewinnung."),
    ("Gold-Stripper", "Unterschicht kontrollieren",
     "Der Stripper soll nur Gold entfernen. Per XRF prüfen, dass an den gestrippten Stellen Nickel bzw. Palladium in "
     "Ordnung sind."),
    ("Gold-Stripper", "Auffangwanne und Leckagen",
     "Cyanidische Lösungen gehören über eine Auffangwanne. Undichte Pumpen und Schläuche sofort melden – nicht provisorisch flicken."),

    # ── Zinnaktivator ──
    ("Zinnaktivator", "Säure passend zum Zinnbad",
     "Viele Zinnbäder arbeiten mit Methansulfonsäure. Der Aktivator sollte zum Zinnbad passen, damit keine fremden Stoffe "
     "eingeschleppt werden – Vorgabe des Lieferanten beachten."),
    ("Zinnaktivator", "Bei Stillstand nicht im Bad",
     "Bleibt das Band im sauren Aktivator stehen, wird die Nickeloberfläche angegriffen. Bei längerem Stillstand das Band aus "
     "dem Aktivator bringen oder das Bad absenken."),
    ("Zinnaktivator", "Konzentration titrieren",
     "Auch der Zinnaktivator verliert durch Verschleppung an Stärke. Regelmäßig titrieren und nachschärfen."),

    # ── Zinn ──
    ("Zinn", "Zinn(II) und Säure analysieren",
     "Zinngehalt und Säure regelmäßig analysieren und nach Vorgabe nachdosieren. Zu wenig Säure fördert die Oxidation zu Zinn(IV)."),
    ("Zinn", "Gleichmäßig grau",
     "Mattzinn soll gleichmäßig hell-grau aussehen. Streifen, dunkle Stellen oder Glanzflecken zeigen Probleme bei Stromdichte, "
     "Zusätzen oder Anströmung."),
    ("Zinn", "Zu viel Strom an den Kanten",
     "An Rändern und Spitzen wird Zinn bei zu hoher Stromdichte dunkel und schwammig bis hin zu Bäumchen (Dendriten). "
     "Randdicke messen und Blenden prüfen."),
    ("Zinn", "Temperatur stabil und eher kühl",
     "Viele Zinnbäder arbeiten bei moderater Temperatur. Zu warm beschleunigt die Oxidation und den Zusatzverbrauch – Kühlung "
     "und Temperaturanzeige im Blick halten."),
    ("Zinn", "Nachbehandlung gegen Anlaufen",
     "Falls eine Nachtauchlösung vorgesehen ist, schützt sie das Zinn vor Verfärbung. Konzentration und Spülung danach "
     "nicht vernachlässigen."),
    ("Zinn", "Coils richtig lagern",
     "Verzinntes Band trocken lagern und nicht neben schwefelhaltigen Materialien (manche Gummis, Pappen). Sonst läuft es an und "
     "die Lötbarkeit sinkt."),
    ("Zinn", "Schlamm abfiltrieren",
     "Zinn(IV)-Schlamm setzt sich ab und wird aufgewirbelt. Filtration durchgehend laufen lassen und Filter rechtzeitig wechseln."),
    ("Zinn", "Reflow nur nach Vorgabe",
     "Wird nach dem Verzinnen umgeschmolzen (Reflow), entscheidet die Temperatur über Glanz und Gefüge. Abweichungen sieht man "
     "oft erst beim Kunden – Einstellungen protokollieren."),

    # ── Sicherheit ──
    ("Sicherheit", "Cyanid und Säure: Spüle dazwischen",
     "Der Gold-Stripper ist cyanidisch, der Zinnaktivator sauer. Die Spülen dazwischen trennen beides sicher. Nie Spülwasser oder "
     "Lösungen dieser beiden Bereiche mischen."),
    ("Sicherheit", "Nickel auf der Haut vermeiden",
     "Nickelsalze können Allergien auslösen und sind gesundheitsschädlich. Handschuhe tragen, Hautschutzplan beachten und Spritzer "
     "sofort abwaschen."),
    ("Sicherheit", "Notdusche und Augendusche testen",
     "Notduschen und Augenduschen regelmäßig durchspülen, damit sie im Ernstfall funktionieren und kein abgestandenes Wasser kommt."),
    ("Sicherheit", "Erst Wasser, dann Säure",
     "Beim Ansetzen oder Verdünnen immer die Säure langsam ins Wasser geben, nie umgekehrt – sonst kann es heftig spritzen."),
    ("Sicherheit", "Ammoniak im Palladiumbereich",
     "Ammoniakalische Palladiumbäder geben Dämpfe ab. Absaugung muss laufen; bei stechendem Geruch Ursache melden."),
    ("Sicherheit", "Ringe und Uhr ab",
     "An Stromschienen ist die Spannung niedrig, aber der Strom sehr hoch. Ein Ring oder eine Metalluhr kann einen Kurzschluss "
     "bilden und schwere Verbrennungen verursachen."),
    ("Sicherheit", "Nie in laufende Rollen greifen",
     "Einzugsstellen an Rollen und Wicklern sind gefährlich. Arbeiten am Band nur bei Stillstand und gesicherter Anlage."),
    ("Sicherheit", "Behälter immer beschriften",
     "Chemikalien nie in unbeschriftete Gefäße oder Getränkeflaschen umfüllen. Jeder Behälter braucht Inhalt und Gefahrenzeichen."),

    # ── Qualität & Schichtbuch ──
    ("Qualität", "Erstmuster nach jedem Wechsel",
     "Nach Artikel-, Coil- oder Badwechsel ein Erstmuster messen und auf Haftung prüfen, bevor die Rolle weiterläuft."),
    ("Qualität", "Rückstellmuster aufheben",
     "Von jedem Auftrag ein kurzes Stück mit Datum und Coilnummer aufheben. Bei Reklamationen ist das Gold wert."),
    ("Qualität", "Fehlerbilder fotografieren",
     "Pits, Abplatzer oder Verfärbungen mit Handy-Foto und Uhrzeit ins Schichtbuch. Die nächste Schicht und die Technik sehen "
     "sofort, worum es geht."),
    ("Qualität", "Nur eine Änderung zur gleichen Zeit",
     "Bei einem Fehler nicht gleichzeitig Strom, Temperatur und Zusätze ändern. Eine Sache ändern, Muster prüfen – sonst weiß "
     "niemand, was geholfen hat."),
    ("Qualität", "Saubere Schichtübergabe",
     "Bei der Übergabe kurz sagen: Was lief, was war auffällig, was wurde nachdosiert, was steht an. Fünf Minuten Übergabe sparen "
     "Stunden Fehlersuche."),
    ("Qualität", "Messgeräte kalibrieren",
     "pH-Meter, Thermometer und XRF regelmäßig mit Standards prüfen. Falsche Messwerte führen zu falschen Korrekturen."),
]

# ── 150 weitere Tipps (Aziz 11.12.2026): Grundmaterial CuNi2Si und CuSn6, Bäder pflegen, Fehlersuche, Vorbeugen ──
TIPPS += [
    # ── Grundmaterial: CuNi2Si und CuSn6 ──
    ("Grundmaterial", "CuNi2Si ist schwerer zu aktivieren",
     "CuNi2Si (Corson-Legierung) bildet an der Oberfläche schnell Oxide mit Nickel- und Siliziumanteilen. Die lösen sich in einfacher "
     "Säure schlechter als reines Kupferoxid. Haftungsprobleme auf CuNi2Si fast immer zuerst bei Reinigung und Aktivierung suchen."),
    ("Grundmaterial", "Bei CuNi2Si die Beize nach Vorgabe",
     "Für Corson-Legierungen empfehlen Chemielieferanten oft eine eigene, stärkere Beize oder Aktivierung. Nicht einfach mit der "
     "Aktivierung für Bronze fahren – beim Lieferanten nachfragen, was für CuNi2Si vorgesehen ist."),
    ("Grundmaterial", "CuNi2Si: Erstmuster mit Biegeprobe",
     "CuNi2Si ist fest und federnd – genau deshalb wird es für Kontakte genommen. Beim Biegen zeigen sich Haftungsfehler sofort. "
     "Bei jedem neuen Coil eine Biegeprobe mit Klebebandtest machen."),
    ("Grundmaterial", "CuNi2Si-Lieferzustand beachten",
     "Je nach Wärmebehandlung beim Hersteller ist die Oberfläche unterschiedlich stark oxidiert. Coils aus einer neuen Charge oder "
     "von einem anderen Werk am Anfang genauer beobachten."),
    ("Grundmaterial", "CuSn6 ist Phosphorbronze",
     "CuSn6 enthält etwa 6 % Zinn und etwas Phosphor. Es lässt sich in der Regel gut beschichten, die Oberfläche trägt aber eine dünne "
     "Zinnoxidschicht. Saubere Entfettung und eine passende Aktivierung reichen meist aus."),
    ("Grundmaterial", "CuSn6 läuft beim Lagern an",
     "Phosphorbronze verfärbt sich bei feuchter Lagerung. Angelaufene Coils brauchen eine gründliche Aktivierung – sonst gibt es "
     "Flecken oder schwache Haftung unter dem Nickel."),
    ("Grundmaterial", "Materialwechsel ins Schichtbuch",
     "Ob CuNi2Si oder CuSn6 gerade läuft, gehört ins Schichtbuch. Treten Fehler nur bei einem Material auf, ist die Ursache meist "
     "Vorbehandlung oder Aktivierung, nicht das Nickel."),
    ("Grundmaterial", "Gleiche Einstellung, anderes Ergebnis",
     "CuNi2Si und CuSn6 verhalten sich im Reiniger und Aktivator unterschiedlich. Wer mit denselben Einstellungen fährt, sollte "
     "beide Materialien regelmäßig mit Haftungstest vergleichen."),
    ("Grundmaterial", "Kupfer wandert in die Bäder",
     "Beide Legierungen sind kupferhaltig. Kupfer löst sich in den sauren Aktivatoren und wird ins Nickel verschleppt. Steigt der "
     "Kupfergehalt im Nickel, wird die Schicht bei niedriger Stromdichte dunkel."),
    ("Grundmaterial", "Walzriefen und Rauigkeit",
     "Die Oberfläche des Grundmaterials bestimmt das Aussehen der Endschicht. Tiefe Walzriefen oder Kratzer werden durch dünne "
     "Schichten nicht zugedeckt. Bei Reklamation wegen Aussehen zuerst das Rohband anschauen."),
    ("Grundmaterial", "Schutzöl und Folie vom Hersteller",
     "Manche Bänder kommen mit Schutzöl oder Konservierung. Das muss in der Vorbehandlung komplett herunter. Neue Lieferung mit "
     "anderer Konservierung? Wasserbruchtest nach dem Entfetten machen."),
    ("Grundmaterial", "Nickel als Sperre gegen Kupfer",
     "Ohne ausreichende Nickelschicht diffundiert Kupfer aus CuNi2Si oder CuSn6 mit der Zeit in Gold und Zinn. Das macht Gold fleckig "
     "und Zinn schlechter lötbar – die Nickel-Mindestdicke nie unterschreiten."),
    ("Grundmaterial", "Stanzkanten sind blank",
     "An Stanzkanten liegt frisches Grundmaterial ohne Walzoberfläche frei. Dort haften Schichten meist gut, aber Grate und "
     "Stanzöl sammeln sich. Kanten bei Haftungstests mitprüfen."),
    ("Grundmaterial", "Federeigenschaften und Wärme",
     "Hohe Badtemperaturen und Reflow beeinflussen die Federeigenschaften kaum, Tempern nach Kundenvorgabe aber schon. Vorgaben zu "
     "Wärmebehandlung genau einhalten, damit die Kontaktkraft stimmt."),
    ("Grundmaterial", "Coilenden nicht verwechseln",
     "Beim Spleißen von CuNi2Si auf CuSn6 (oder umgekehrt) die Übergangsstelle markieren. So lässt sich später sauber trennen, "
     "falls ein Material andere Einstellungen braucht."),

    # ── Band & Strom ──
    ("Band & Strom", "Stromdichte bei schmalem Band neu rechnen",
     "Wechselt man auf ein schmaleres Band oder Teile mit weniger Fläche, sinkt die benetzte Fläche. Mit gleichem Ampere-Wert wird "
     "die Stromdichte zu hoch – Anbrennen am Rand ist die Folge."),
    ("Band & Strom", "Kontaktrollen-Abdruck",
     "Ein regelmäßiger Fehler im Abstand des Rollenumfangs zeigt fast immer auf eine Kontakt- oder Umlenkrolle. Abstand messen und "
     "mit dem Rollenumfang vergleichen – so findet man die Rolle schnell."),
    ("Band & Strom", "Bandspannung gleichmäßig",
     "Schwankende Bandspannung lässt das Band im Bad wandern. Dann ändert sich der Anodenabstand und die Schicht wird ungleich. "
     "Abwickler- und Aufwicklerbremse regelmäßig prüfen."),
    ("Band & Strom", "Gleichrichter nicht am Limit",
     "Läuft ein Gleichrichter dauernd an seiner Höchstspannung, reicht er bei verschmutzten Kontakten nicht mehr. Spannungsreserve "
     "im Blick halten – steigende Spannung ist ein Warnsignal."),
    ("Band & Strom", "Ah-Zähler täglich ablesen",
     "Die Amperestunden je Bad zeigen den Verbrauch an Metall und Zusätzen. Täglich ablesen und notieren – so wird nach Verbrauch "
     "dosiert, nicht nach Gefühl."),
    ("Band & Strom", "Strom aus bei Stillstand",
     "Steht das Band, muss der Strom an den Zellen aus sein, sonst brennt die Schicht an der stehenden Stelle an. Prüfen, ob die "
     "Abschaltung bei Bandstopp sicher funktioniert."),
    ("Band & Strom", "Kurzschluss durch Fremdteile",
     "Ein herabgefallenes Teil zwischen Band und Anode verursacht Kurzschluss und Brandstellen. Bei plötzlichen Strom- oder "
     "Spannungssprüngen die Zelle auf Fremdkörper prüfen."),
    ("Band & Strom", "Isolierung der Stromrollen",
     "Beschädigte Isolierung an Stromrollen führt zu Streuströmen und Anlaufen in Spülen. Rollenlager und Isolierungen bei jeder "
     "Wartung mitprüfen."),
    ("Band & Strom", "Stromverteilung über die Breite",
     "Mit XRF links, Mitte und rechts messen. Ist eine Seite dauerhaft dicker, liegt das Band schief, eine Anode ist näher oder eine "
     "Blende verrutscht."),

    # ── Spülen ──
    ("Spülen", "Spülwasser zwischen Edelmetallen getrennt",
     "Spülwasser nach Palladium und Gold nicht ins allgemeine Abwasser geben, bevor die Edelmetalle zurückgewonnen sind. "
     "Getrennte Leitungen und Sammelbehälter lohnen sich."),
    ("Spülen", "Spüle nach Nickel gegen Flecken",
     "Nickelsalze, die auf dem Band antrocknen, geben grünliche Flecken und stören die nächste Schicht. Nach dem Nickel gründlich "
     "spülen, bevor es in den Palladium- oder Zinnbereich geht."),
    ("Spülen", "Spritzschutz zwischen den Wannen",
     "Spritzer von einer Wanne in die nächste verschleppen Chemie. Spritzschutze und Abdeckungen nach der Reinigung wieder richtig "
     "einsetzen."),
    ("Spülen", "Temperatur der Spülen",
     "Kaltes Spülwasser nach einem heißen Bad kann Salze ausfallen lassen. Wo vorgesehen, die Spülen temperiert halten."),
    ("Spülen", "Leitwertgrenze festlegen",
     "Für die letzte Spüle einen Höchstwert für die Leitfähigkeit festlegen und ins Schichtbuch schreiben. Wird er überschritten, "
     "Zulauf erhöhen oder Spüle erneuern."),
    ("Spülen", "Ionentauscher rechtzeitig wechseln",
     "Bei Kreislaufspülen mit Ionentauscher steigt die Leitfähigkeit, wenn das Harz erschöpft ist. Leitwert nach dem Tauscher "
     "überwachen und Wechsel einplanen."),

    # ── Vorbehandlung ──
    ("Vorbehandlung", "Reiniger-Konzentration titrieren",
     "Alkalische Reiniger verbrauchen sich mit dem Öl. Regelmäßig titrieren und nach Vorgabe nachdosieren – ein schwacher Reiniger "
     "ist der häufigste Grund für Haftungsprobleme."),
    ("Vorbehandlung", "Öl im Reiniger messen",
     "Steigt der Ölgehalt im Reiniger, reinigt er schlechter, auch wenn die Konzentration stimmt. Ölabscheider prüfen und "
     "Badwechsel nach Ölbeladung planen."),
    ("Vorbehandlung", "Badwechsel vor dem Wochenende",
     "Wer Reiniger vor längeren Stillständen wechselt, startet danach mit frischem Bad. So gibt es weniger Fehler bei den ersten "
     "Metern."),
    ("Vorbehandlung", "Heiß reinigt besser – im Fenster",
     "Alkalische Reiniger wirken warm deutlich besser. Ist das Bad zu kalt, bleibt Öl am Band. Temperatur zu Schichtbeginn "
     "kontrollieren."),
    ("Vorbehandlung", "Wasserbruchtest als Routine",
     "Den Wasserbruchtest nicht nur bei Problemen machen, sondern jede Schicht einmal. Er dauert eine Minute und zeigt Fettreste, "
     "bevor sie Ausschuss werden."),
    ("Vorbehandlung", "Bürsten und Rollen prüfen",
     "Falls Bürsten oder Abquetschrollen in der Vorbehandlung laufen, verschleißen sie. Abgenutzte Bürsten reinigen ungleichmäßig "
     "und können Kratzer machen."),

    # ── U-Cleaner ──
    ("U-Cleaner", "Leistung bei Badwechsel prüfen",
     "Nach dem Neuansatz die Generatoranzeigen kontrollieren. Ein Schwinger, der vorher schon schwach war, fällt im frischen Bad "
     "besonders auf."),
    ("U-Cleaner", "Nichts auf die Wanne legen",
     "Gegenstände auf der Ultraschallwanne oder am Wannenrand dämpfen und stören den Ultraschall. Wanne frei halten."),
    ("U-Cleaner", "Konzentration auch hier",
     "Auch im Ultraschallreiniger wird Reinigungsmittel verbraucht. Ultraschall allein reinigt nicht – Konzentration nach Vorgabe "
     "halten."),
    ("U-Cleaner", "Geräusch verändert sich",
     "Erfahrene Bediener hören, wenn der Ultraschall anders klingt. Ein verändertes Geräusch melden – oft ist ein Generator "
     "ausgefallen."),

    # ── E-Cleaner ──
    ("E-Cleaner", "Anlaufen bei CuNi2Si beobachten",
     "Bei anodischer Schaltung können kupferhaltige Bänder anlaufen. Wird das Band nach dem E-Cleaner bräunlich, Polung, "
     "Stromdichte und Zeit mit dem Datenblatt abgleichen."),
    ("E-Cleaner", "Schaum durch zu viel Gas",
     "Sehr starke Gasentwicklung erzeugt Schaum, der mit dem Band ausgetragen wird. Stromdichte im Fenster halten und Schaum "
     "an der Oberfläche beobachten."),
    ("E-Cleaner", "Elektrodenfläche nicht verkleinern",
     "Abgedeckte oder verschmutzte Elektroden verkleinern die wirksame Fläche. Dann steigt die Spannung und die Reinigung wird "
     "ungleichmäßig."),
    ("E-Cleaner", "E-Cleaner vor Wochenende",
     "Elektrolytische Reiniger reichern gelöste Metalle an. Bei langen Stillständen kann sich Metall absetzen. Vor dem Start "
     "Badzustand prüfen."),
    ("E-Cleaner", "Spüle danach neutral halten",
     "Die Spüle nach dem E-Cleaner wird alkalisch. Genug Zulauf, damit keine Lauge in den sauren Aktivator kommt."),

    # ── Nickelaktivator ──
    ("Nickelaktivator", "CuNi2Si braucht frischen Aktivator",
     "Ein Aktivator, der für CuSn6 noch reicht, kann für CuNi2Si schon zu schwach sein. Bei Haftungsfehlern auf CuNi2Si den "
     "Aktivator zuerst analysieren."),
    ("Nickelaktivator", "Einwirkzeit beachten",
     "Zu kurze Zeit im Aktivator reicht nicht, um alle Oxide zu lösen. Ändert sich die Bandgeschwindigkeit stark, ändert sich auch "
     "die Einwirkzeit."),
    ("Nickelaktivator", "Temperatur im Aktivator",
     "Säureaktivatoren arbeiten oft bei Raumtemperatur, manche erwärmt. Ist es im Winter in der Halle kalt, kann die Wirkung "
     "nachlassen – Temperatur nach Datenblatt prüfen."),
    ("Nickelaktivator", "Aktivator nicht überdosieren",
     "Zu starke Säure kann das Grundmaterial angreifen und die Oberfläche aufrauen. Auch hier gilt: im Fenster des Datenblatts "
     "bleiben."),

    # ── Nickel (12 Bäder) ──
    ("Nickel (12 Bäder)", "Hull-Zelle nach jeder Korrektur",
     "Nach größeren Zusätzen, Aktivkohle oder Verdünnung eine Hull-Zelle machen. So sieht man, ob das Bad über den ganzen "
     "Stromdichtebereich wieder sauber arbeitet."),
    ("Nickel (12 Bäder)", "Netzmittel nicht überdosieren",
     "Zu viel Netzmittel kann schäumen und Zusätze aus dem Gleichgewicht bringen. Nach Oberflächenspannung dosieren, nicht "
     "„sicherheitshalber mehr“."),
    ("Nickel (12 Bäder)", "Zink macht schwarze Streifen",
     "Zink im Nickel zeigt sich oft als dunkle oder schwarze Streifen im niedrigen Stromdichtebereich. Quelle suchen (Messing, "
     "verzinkte Teile) und mit Dummy-Blech entfernen."),
    ("Nickel (12 Bäder)", "Eisen macht Rauigkeit",
     "Eisen bildet bei höherem pH Hydroxid-Teilchen, die in die Schicht eingebaut werden. Ergebnis: raue Oberfläche. Eisenquelle "
     "finden und Filtration prüfen."),
    ("Nickel (12 Bäder)", "Organik macht spröde",
     "Abbauprodukte von Zusätzen und eingeschlepptes Öl machen Nickel spröde und fleckig. Regelmäßige Aktivkohlebehandlung "
     "nach Plan hilft vorzubeugen."),
    ("Nickel (12 Bäder)", "Umwälzung bei Stillstand",
     "Auch bei Stillstand sollte die Umwälzung und Filtration zeitweise laufen. So setzt sich weniger ab und das Bad ist beim "
     "Start gleichmäßig."),
    ("Nickel (12 Bäder)", "Badstand halten",
     "Sinkt der Badstand, ändern sich Konzentration und eventuell die Eintauchtiefe. Badstand jede Schicht prüfen und mit "
     "Spülwasser oder VE-Wasser auffüllen."),
    ("Nickel (12 Bäder)", "Anoden nicht zu klein",
     "Mit der Zeit verbraucht sich das Anodenmaterial. Sinkt die Anodenfläche, steigt die Spannung und die Anoden können "
     "passivieren. Körbe immer gut gefüllt halten."),
    ("Nickel (12 Bäder)", "Härte der Nickelschicht",
     "Ist das Nickel zu hart, bricht es beim Umformen. Ursachen sind oft zu viele Zusätze oder Verunreinigungen. Biegeprobe "
     "regelmäßig, nicht erst bei Reklamation."),
    ("Nickel (12 Bäder)", "Blasen auf der Schicht",
     "Blasen im Nickel bedeuten fast immer, dass die Schicht auf der Unterlage nicht haftet. Die Ursache liegt dann vor dem "
     "Nickel: Reinigung oder Aktivierung."),
    ("Nickel (12 Bäder)", "Zelle für Zelle analysieren",
     "Bei 12 Zellen lohnt es, nicht nur eine Sammelprobe zu nehmen. Wer jede Zelle einzeln prüft, findet eine kippende Zelle früher."),
    ("Nickel (12 Bäder)", "Verdunstung im Winter",
     "Warme Bäder verdunsten in der kalten Jahreszeit stärker, wenn die Halle trocken ist. Badstand öfter kontrollieren."),

    # ── Palladium-Strike ──
    ("Palladium-Strike", "Vor dem Einschalten testen",
     "Soll der Strike wieder laufen, erst Analyse, dann Hull-Zelle oder Musterband. Ein lange stehendes Bad kann sich verändert haben."),
    ("Palladium-Strike", "Abdeckung gegen Verdunstung",
     "Auch ein ruhendes Bad verdunstet. Abdeckung drauflassen und Badstand gelegentlich prüfen."),

    # ── Palladium ──
    ("Palladium", "Haftung Pd auf Ni prüfen",
     "Abplatzen von Palladium deutet auf passives Nickel hin. Wege zwischen Nickel und Palladium kurz halten, nicht antrocknen lassen."),
    ("Palladium", "Risse im Palladium",
     "Feine Risse entstehen bei zu hoher Spannung in der Schicht: zu hohe Stromdichte, falscher pH oder Verunreinigung. "
     "Schicht unter dem Mikroskop anschauen."),
    ("Palladium", "Stabilisatoren im Blick",
     "Palladiumbäder enthalten Stabilisatoren und Glanzzusätze. Fehlen sie, wird die Schicht matt oder fleckig. Nach Ah dosieren."),
    ("Palladium", "Kein Eisen ins Palladium",
     "Fremdmetalle im Palladiumbad verändern Farbe und Härte. Werkzeuge und Probennehmer aus geeignetem Material verwenden."),
    ("Palladium", "Wertvolle Proben",
     "Analyseproben aus Edelmetallbädern nicht wegschütten, sondern in den Sammelbehälter zur Rückgewinnung geben."),
    ("Palladium", "Dicke bei Geschwindigkeitswechsel",
     "Palladiumschichten sind dünn – schon kleine Änderungen der Verweilzeit machen viel aus. Nach jeder Geschwindigkeitsänderung XRF messen."),

    # ── Goldaktivator ──
    ("Goldaktivator", "Kurz und gründlich",
     "Der Goldaktivator soll nur aktivieren, nicht ätzen. Einwirkzeit kurz, danach gründlich spülen."),
    ("Goldaktivator", "Bei fleckigem Gold auch hier suchen",
     "Fleckiges oder schlecht haftendes Gold kann vom erschöpften Goldaktivator kommen. Aktivator in die Fehlersuche einbeziehen."),

    # ── Gold ──
    ("Gold", "Selektive Goldfläche kontrollieren",
     "Wird Gold nur auf einen Streifen oder Kontaktbereich aufgebracht, regelmäßig die Lage und Breite der Goldfläche messen. "
     "Verrutscht sie, fehlt Gold an der Kontaktstelle."),
    ("Gold", "Goldfarbe als Frühwarnung",
     "Rötliches, blasses oder dunkles Gold ist meist das erste Zeichen eines Badproblems. Farbe mit Rückstellmuster vergleichen."),
    ("Gold", "Gold nicht zu dick",
     "Mehr Gold als verlangt kostet viel Geld und bringt keinen Vorteil. Sollwert eng am Minimum der Zeichnung fahren, mit "
     "sicherem Abstand."),
    ("Gold", "Goldbad sauber halten",
     "Filtration und saubere Spülen vor dem Gold verhindern Partikel und Fremdmetalle. Ein verunreinigtes Goldbad ist sehr teuer."),
    ("Gold", "Temperatur genau einhalten",
     "Die Temperatur beeinflusst Abscheidegeschwindigkeit und Härte. Schon wenige Grad Abweichung ändern das Ergebnis."),
    ("Gold", "Kontaktwiderstand beim Kunden",
     "Der Kunde misst oft den Kontaktwiderstand. Saubere, fingerabdruckfreie Goldflächen und ausreichende Nickel-Sperre sind "
     "dafür entscheidend."),
    ("Gold", "Gold auf Palladium: Haftung",
     "Haftet das Gold schlecht, ist oft die Palladiumoberfläche passiv. Aktivierung und kurze Wege zwischen Pd und Gold prüfen."),
    ("Gold", "Badverluste dokumentieren",
     "Jede Nachdosierung mit Menge und Datum aufschreiben. So fällt schnell auf, wenn das Bad plötzlich mehr Gold braucht."),

    # ── Gold-Stripper ──
    ("Gold-Stripper", "Stripper nicht verunreinigen",
     "Fremde Lösungen im Stripper ändern seine Wirkung und können gefährlich reagieren. Nur das vorgesehene Material hinein."),
    ("Gold-Stripper", "Stripperwirkung prüfen",
     "Nach dem Strippen per XRF prüfen, ob an den vorgesehenen Stellen wirklich kein Gold mehr ist."),
    ("Gold-Stripper", "Arbeiten nur mit Einweisung",
     "Am cyanidischen Stripper arbeiten nur unterwiesene Personen. Neue Kollegen erst nach Einweisung ran lassen."),

    # ── Zinnaktivator ──
    ("Zinnaktivator", "Nickel muss aktiv sein",
     "Zinn haftet schlecht auf passivem Nickel. Der Zinnaktivator muss frisch genug sein, und das Band darf dazwischen nicht trocknen."),
    ("Zinnaktivator", "Kupfer im Zinnaktivator",
     "Gelangt Kupfer in den Zinnaktivator (z. B. über Stanzkanten), wird es ins Zinn verschleppt. Aktivator regelmäßig erneuern."),

    # ── Zinn ──
    ("Zinn", "Zinn auf Kupfer bildet Zwischenschichten",
     "Ohne Nickel bildet Zinn mit Kupfer intermetallische Phasen, die mit der Zeit wachsen und die Lötbarkeit verschlechtern. "
     "Die Nickel-Sperrschicht verhindert das."),
    ("Zinn", "Zusätze nach Ah",
     "Zinnbäder verbrauchen Kornverfeinerer und Zusätze mit dem Strom. Nach Amperestunden nachdosieren und mit Hull-Zelle prüfen."),
    ("Zinn", "Mattzinn darf nicht glänzen",
     "Glänzende Stellen im Mattzinn deuten auf zu viele Zusätze oder Verunreinigungen hin. Ursache klären, nicht ignorieren."),
    ("Zinn", "Kupfer im Zinnbad",
     "Kupfer im Zinnbad verschlechtert das Aussehen und kann Whisker fördern. Gute Spülen vor dem Zinn halten es fern."),
    ("Zinn", "Zinndicke bei Kanten",
     "Zinn baut an Kanten stark auf. Bei engen Toleranzen (z. B. Einpresszonen) die Dicke an der Kante extra messen."),
    ("Zinn", "Zinn nicht zu dünn",
     "Zu dünnes Zinn bietet keinen ausreichenden Schutz und schlechte Lötbarkeit nach Lagerung. Mindestdicke immer einhalten."),
    ("Zinn", "Nach dem Zinn schnell trocknen",
     "Wasserreste auf frischem Zinn geben Flecken und Verfärbungen. Trockner und Luftmesser regelmäßig prüfen."),

    # ── Fehlersuche ──
    ("Fehlersuche", "Abplatzen: von unten nach oben suchen",
     "Platzt eine Schicht ab, liegt die Ursache meist an der Grenzfläche darunter. Feststellen, welche Schicht sich löst – dann den "
     "Schritt davor (Reinigung, Aktivierung, Spüle) untersuchen."),
    ("Fehlersuche", "Pits: Bläschen oder Partikel?",
     "Runde, glatte Krater kommen meist von Gasbläschen (Netzmittel, Anströmung). Kleine Erhebungen mit Loch eher von Partikeln "
     "(Filter, Anodensäcke)."),
    ("Fehlersuche", "Rauigkeit: Partikel im Bad",
     "Fühlt sich die Schicht rau an, sind meistens Partikel eingebaut. Filter, Anodensäcke, Späne und Hydroxide prüfen."),
    ("Fehlersuche", "Anbrennen: Strom oder Bad",
     "Dunkle, pulvrige Stellen an Rändern bedeuten zu hohe Stromdichte – oder das Bad verträgt die normale Stromdichte nicht mehr "
     "(zu wenig Metall, zu kalt, pH falsch)."),
    ("Fehlersuche", "Streifen in Laufrichtung",
     "Streifen entlang des Bandes kommen oft von Düsen, Anoden, Blenden oder Rollen. Gleiche Position auf dem Band = feste Ursache "
     "in der Anlage."),
    ("Fehlersuche", "Querstreifen",
     "Streifen quer zum Band entstehen oft beim Anhalten und Anfahren oder durch Stromschwankungen. Zeitpunkt mit dem Schichtbuch "
     "vergleichen."),
    ("Fehlersuche", "Flecken nach dem Trocknen",
     "Flecken, die erst nach dem Trocknen sichtbar werden, kommen meist aus der letzten Spüle oder vom Trockner. Leitfähigkeit "
     "der Endspüle messen."),
    ("Fehlersuche", "Verfärbung nach Tagen",
     "Verfärbt sich die Oberfläche erst nach Lagerung, sind Spülreste, zu dünne Schichten oder Kupferdiffusion möglich. "
     "Rückstellmuster vergleichen."),
    ("Fehlersuche", "Nur eine Bandseite betroffen",
     "Ist nur die Ober- oder Unterseite fehlerhaft, liegt die Ursache an Düsen, Anoden oder Rollen auf dieser Seite."),
    ("Fehlersuche", "Fehler nur am Rand",
     "Fehler nur am Bandrand: Stromdichte zu hoch, Blenden verrutscht oder Kantenkontakt an Führungen."),
    ("Fehlersuche", "Fehler nach Materialwechsel",
     "Tritt der Fehler erst seit dem Wechsel auf CuNi2Si oder CuSn6 auf, zuerst Vorbehandlung und Aktivierung für dieses "
     "Material prüfen."),
    ("Fehlersuche", "Fehler nach Badkorrektur",
     "Kam der Fehler kurz nach einer Zugabe oder Aktivkohle-Behandlung, liegt der Verdacht beim Bad. Zusätze und Hull-Zelle prüfen."),
    ("Fehlersuche", "Zu dünn trotz richtigem Strom",
     "Stimmt der Strom, aber die Schicht ist zu dünn, sinkt die Stromausbeute: Metallgehalt zu niedrig, Temperatur, pH oder "
     "Verunreinigung."),
    ("Fehlersuche", "Zu dick an manchen Stellen",
     "Lokale Dickstellen kommen von Spitzen, Kanten oder zu nahen Anoden. Teilegeometrie und Anodenposition anschauen."),
    ("Fehlersuche", "Schlechte Lötbarkeit",
     "Schlechte Lötbarkeit: Zinn zu dünn, Zinnoxid, organische Einschlüsse, Kupferdiffusion oder Verunreinigung nach dem "
     "Verzinnen. Benetzungstest mit Rückstellmuster vergleichen."),
    ("Fehlersuche", "Risse beim Biegen",
     "Reißt die Schicht beim Biegen, ist sie zu hart oder zu spröde – oft durch Zusätze oder organische Verunreinigung im Nickel."),
    ("Fehlersuche", "Erst messen, dann ändern",
     "Bei einem Fehler zuerst Werte erfassen: Strom, Spannung, Temperatur, pH, Analysen. Erst dann eine Sache ändern und Muster prüfen."),
    ("Fehlersuche", "Rückstellmuster als Vergleich",
     "Ein gutes Muster vom Vortag neben das fehlerhafte legen. Unterschiede in Farbe, Glanz und Haftung zeigen, wo man suchen muss."),

    # ── Wartung & Vorbeugen ──
    ("Wartung", "Wartungsplan für jede Station",
     "Für jede Station festhalten: Was wird täglich, wöchentlich, monatlich geprüft? Ein Plan an der Anlage verhindert, dass etwas "
     "vergessen wird."),
    ("Wartung", "Filterwechsel dokumentieren",
     "Datum und Druck beim Filterwechsel notieren. So sieht man, wie schnell sich ein Filter zusetzt – ein schnelleres Zusetzen "
     "zeigt ein Problem an."),
    ("Wartung", "Pumpen auf Dichtheit prüfen",
     "Undichte Pumpen saugen Luft an (Pits) oder verlieren Lösung. Pumpen regelmäßig ansehen und Geräusche beachten."),
    ("Wartung", "Heizungen auf Beläge prüfen",
     "Beläge auf Heizstäben verschlechtern die Wärmeübertragung und können überhitzen. Bei Badwechsel die Heizungen reinigen."),
    ("Wartung", "Thermometer gegen Referenz",
     "Fest eingebaute Temperaturfühler driften. Einmal im Monat mit einem geprüften Thermometer vergleichen."),
    ("Wartung", "Ersatzteile auf Lager",
     "Filterkerzen, Anodensäcke, Dichtungen und Düsen auf Lager halten. Ein fehlendes Teil kann sonst die ganze Linie stoppen."),
    ("Wartung", "Rollen auf Verschleiß",
     "Abquetsch- und Umlenkrollen mit Riefen hinterlassen Abdrücke und lassen Lösung durch. Rollen regelmäßig tauschen oder "
     "überschleifen."),
    ("Wartung", "Reinigung beim Stillstand nutzen",
     "Geplante Stillstände für Wannenreinigung, Anodenkontrolle und Filterwechsel nutzen. Was im Betrieb nicht geht, wird dann "
     "erledigt."),

    # ── Sicherheit ──
    ("Sicherheit", "Sicherheitsdatenblatt kennen",
     "Für jede Chemikalie an der Linie gibt es ein Sicherheitsdatenblatt. Wissen, wo es liegt, und vor neuen Arbeiten lesen."),
    ("Sicherheit", "Verschüttetes sofort aufnehmen",
     "Verschüttete Chemikalien sofort mit geeignetem Bindemittel aufnehmen – Rutschgefahr und Gefahr für Haut und Augen."),
    ("Sicherheit", "Chemikalien getrennt lagern",
     "Säuren, Laugen und cyanidhaltige Stoffe getrennt lagern. Vor allem Cyanid nie neben Säure."),
    ("Sicherheit", "Gehörschutz am Ultraschall",
     "Ultraschallanlagen und Gebläse können laut sein. Gehörschutz tragen, wo es vorgeschrieben ist."),
    ("Sicherheit", "Allein an der Linie?",
     "Arbeiten mit Cyanid oder bei Wartung möglichst nicht allein. Kollegen Bescheid geben, wo man arbeitet."),

    # ── Qualität ──
    ("Qualität", "Prüfplan an die Anlage",
     "Welche Messung wie oft – den Prüfplan gut sichtbar an die Anlage hängen. Dann weiß jede Schicht, was zu tun ist."),
    ("Qualität", "Messwerte sofort eintragen",
     "Messwerte direkt nach der Messung eintragen, nicht am Schichtende aus dem Gedächtnis."),
    ("Qualität", "Grenzwerte vor Augen",
     "Zu jeder Messung die Grenzwerte danebenschreiben. So fällt eine Abweichung sofort auf."),
    ("Qualität", "Fehler offen ansprechen",
     "Ein gemeldeter Fehler ist gut – ein versteckter wird teuer. Auffälligkeiten sofort sagen, auch wenn man nicht sicher ist."),
    ("Qualität", "Coil-Kennzeichnung",
     "Jedes Coil eindeutig kennzeichnen: Material, Auftrag, Datum, Schicht. So bleibt jede Rolle rückverfolgbar."),
    ("Qualität", "Trendkurven statt Einzelwerte",
     "Messwerte als Kurve betrachten. Ein langsam steigender Wert zeigt Probleme früher als ein einzelner Ausreißer."),

    # ── Ergänzung ──
    ("Fehlersuche", "Fehler kommt und geht",
     "Taucht ein Fehler nur zeitweise auf, mit dem Schichtbuch vergleichen: Uhrzeit, Coil, Material, Badzugaben, Stillstände. "
     "Oft passt er zu einem bestimmten Ereignis."),
    ("Fehlersuche", "Haftungstest an mehreren Stellen",
     "Haftung nicht nur in der Bandmitte prüfen, sondern auch an Rand und Stanzkante. Manche Fehler zeigen sich nur dort."),
    ("Fehlersuche", "Dunkle Stellen in Bohrungen",
     "Dunkles Nickel in Löchern und Innenkanten (niedrige Stromdichte) deutet auf Fremdmetalle wie Kupfer oder Zink im Nickel hin."),
    ("Fehlersuche", "Grüne oder blaue Flecken",
     "Grünliche oder bläuliche Flecken sind meist angetrocknete Nickel- oder Kupfersalze. Spülen nach dem Nickel und vor dem Trockner prüfen."),
    ("Fehlersuche", "Weiße Flecken auf Zinn",
     "Weiße Beläge auf Zinn kommen oft von Salzresten aus schlechter Endspülung oder hartem Wasser. VE-Wasser und Leitwert prüfen."),
    ("Fehlersuche", "Mikroskop und Querschliff",
     "Bei hartnäckigen Fehlern hilft ein Querschliff im Labor: Er zeigt, welche Schicht wie dick ist und wo die Trennung liegt."),
    ("Wartung", "Anodensäcke tauschen, nicht flicken",
     "Beschädigte Anodensäcke austauschen. Geflickte Säcke lassen trotzdem Schlamm durch."),
    ("Wartung", "Absaugung prüfen",
     "Absaugungen verlieren durch Ablagerungen an Leistung. Regelmäßig prüfen lassen, besonders im Cyanid- und Ammoniakbereich."),
    ("Wartung", "Gleichrichter kühlen",
     "Gleichrichter brauchen Kühlung. Verstopfte Lüfter oder Filter führen zu Ausfällen – sauber halten."),
    ("Wartung", "Sensoren kalibrieren",
     "pH-, Leitwert- und Füllstandssensoren an der Anlage regelmäßig kalibrieren. Ein falscher Sensor steuert die Dosierung falsch."),
    ("Zinn", "pH- bzw. Säurewert stabil",
     "Zu wenig Säure im Zinnbad fördert die Bildung von Zinnschlamm. Säuregehalt regelmäßig titrieren."),
    ("Zinn", "Anoden aus reinem Zinn",
     "Nur Anoden in der vom Lieferanten vorgegebenen Reinheit einsetzen. Verunreinigte Anoden bringen Fremdmetalle ins Bad."),
    ("Zinn", "Lagerzeit verzinnter Ware",
     "Zinn verliert mit langer Lagerung an Lötbarkeit. Ältere Ware vor dem Versand prüfen, wenn der Kunde lötet."),
    ("Gold", "Hull-Zelle auch beim Gold",
     "Bei Problemen hilft auch beim Gold ein Hull-Zellen-Blech: Es zeigt Farbe und Abscheidung über den ganzen Stromdichtebereich."),
    ("Gold", "Goldgehalt nicht zu tief",
     "Ein zu niedriger Goldgehalt führt zu Anbrennen und schlechter Farbe. Nicht „auf Sparflamme“ fahren – den Sollwert halten."),
    ("Palladium", "pH nach Stillstand",
     "Nach dem Wochenende ist im ammoniakalischen Palladiumbad oft Ammoniak verdunstet. Vor dem Start pH prüfen und korrigieren."),
    ("Palladium", "Palladium-Bilanz",
     "Wie beim Gold: eingesetztes und abgeschiedenes Palladium vergleichen. Große Unterschiede zeigen Ausschleppung oder zu dicke Schichten."),
    ("Band & Strom", "Kontaktrollen nach Materialwechsel",
     "CuNi2Si und CuSn6 haben unterschiedliche Oberflächen und Härte. Nach einem Wechsel die Kontaktrollen auf Abrieb und Belag prüfen."),
    ("Band & Strom", "Strommessung prüfen",
     "Auch die Stromanzeige des Gleichrichters kann falsch messen. Gelegentlich mit einer Zangenmessung vergleichen."),
    ("Spülen", "Spülen nicht überspringen",
     "Auch bei Zeitdruck keine Spüle umgehen oder trocken laufen lassen. Verschleppung zeigt sich oft erst Tage später."),
    ("Spülen", "Spülwasser-Qualität messen",
     "Die Qualität des VE-Wassers selbst (Leitwert am Zulauf) regelmäßig prüfen – wenn der Zulauf schlecht ist, hilft kein Spülen."),
    ("Grundmaterial", "CuSn6 und CuNi2Si getrennt lagern",
     "Coils der beiden Legierungen getrennt und gut beschriftet lagern. Verwechslungen fallen sonst erst nach dem Beschichten auf."),
]


# ── 300 weitere Tipps (Aziz 12.12.2026): Mechanik, Labor & Analytik, Fehlersuche, Wartung, Qualität, Team, Kosten ──
TIPPS += [
    ("Grundmaterial", "Härte und Zustand auf dem Lieferschein",
     "CuNi2Si und CuSn6 gibt es in verschiedenen Festigkeitszuständen. Steht auf dem Lieferschein ein anderer Zustand als sonst, kann sich auch die Oberfläche anders verhalten – Erstmuster genauer anschauen."),
    ("Grundmaterial", "Oberflächenbeschaffenheit beim Wareneingang",
     "Beim Wareneingang kurz prüfen: Flecken, Anlauffarben, Kratzer, Ölreste. Was schon am Rohband zu sehen ist, wird nach dem Beschichten meist deutlicher."),
    ("Grundmaterial", "Kantenqualität des Spaltbandes",
     "Gespaltene Bänder können Grate an den Kanten haben. Grate reißen Partikel ab und bauen Strom an der Kante auf – bei Gratbildung den Lieferanten informieren."),
    ("Grundmaterial", "Säbel und Planheit",
     "Ein Band mit Säbelform oder Wellen läuft schief durch die Anlage und kommt den Anoden näher. Krumme Coils melden, bevor sie Brandstellen verursachen."),
    ("Grundmaterial", "CuNi2Si nach Lagerung erst testen",
     "CuNi2Si-Coils, die lange im Lager waren, vor der Serie mit ein paar Metern Musterband testen. Die Oxidschicht ist dann oft dicker und braucht mehr Aktivierung."),
    ("Grundmaterial", "CuSn6 und Zinn im Aktivator",
     "Aus CuSn6 löst sich im sauren Aktivator neben Kupfer auch etwas Zinn. Über lange Zeit reichern sich beide an – ein Grund mehr für regelmäßige Erneuerung."),
    ("Grundmaterial", "Kalte Coils nicht sofort verarbeiten",
     "Kommen Coils im Winter aus einem kalten Lager, kann sich Kondenswasser bilden. Coils vor dem Verarbeiten auf Hallentemperatur kommen lassen – sonst gibt es Flecken und Anlaufen."),
    ("Grundmaterial", "Coilverpackung schützt",
     "Verpackung und Trockenmittel erst kurz vor dem Einsetzen entfernen. Offene Coils nehmen Feuchtigkeit und Staub aus der Halle auf."),
    ("Grundmaterial", "Chargennummer mitführen",
     "Die Chargennummer des Grundmaterials gehört zur Coil-Kennzeichnung. Bei Reklamationen lässt sich so prüfen, ob eine bestimmte Materialcharge betroffen ist."),
    ("Grundmaterial", "Unterschiedliche Leitfähigkeit",
     "CuNi2Si und CuSn6 leiten Strom schlechter als reines Kupfer. Bei sehr dünnen Bändern und hohen Strömen kann sich das Band erwärmen – bei auffälliger Verfärbung den Strom pro Kontakt prüfen."),
    ("Grundmaterial", "Biegeradius kennen",
     "Der Kunde biegt die Teile später. Wer den kleinsten Biegeradius kennt, kann bei Biegeproben genau diesen nachstellen – realistischer als irgendein Test."),
    ("Grundmaterial", "Stanzöl auf Teilen",
     "Bei vorgestanzten Bändern sitzt Stanzöl in Löchern und an Kanten. Dort reicht die Reinigung manchmal nicht – Haftung gezielt an Stanzkanten prüfen."),
    ("Grundmaterial", "Neue Werkstofflieferanten",
     "Kommt CuNi2Si oder CuSn6 von einem neuen Lieferanten, mit einer Probe-Rolle anfangen. Gleiche Norm heißt nicht immer gleiche Oberfläche."),
    ("Grundmaterial", "Fingerabdrücke auf Rohband",
     "Fingerabdrücke auf dem Rohband ätzen mit der Zeit leicht an und sind dann schwer zu entfernen. Rohband nur mit Handschuhen anfassen."),
    ("Grundmaterial", "Musterbank mit Rohmaterial",
     "Von jeder neuen Materialcharge ein Stück unbeschichtetes Band aufheben. Bei späteren Problemen kann man das Rohmaterial untersuchen lassen."),
    ("Band & Strom", "Spleißstelle sauber setzen",
     "Eine schlechte Spleiß- oder Schweißstelle kann reißen oder an Rollen hängen bleiben. Spleiß gerade, sauber und ohne Grat setzen."),
    ("Band & Strom", "Spleiß im Bad nicht stehen lassen",
     "Bleibt die Linie mit der Spleißstelle in einem Bad stehen, gibt es dort Fehler. Spleiß markieren und bei Stillstand wissen, wo er ist."),
    ("Band & Strom", "Vorlaufband nutzen",
     "Beim Einfädeln ein Vorlaufband verwenden, statt teures Material zu opfern. Das Vorlaufband nach Gebrauch aufbewahren und wiederverwenden."),
    ("Band & Strom", "Aufwickeln mit Zwischenlage",
     "Wo vorgesehen, Papier- oder Folienzwischenlage beim Aufwickeln einlegen. Sie schützt die frische Schicht vor Kratzern und Abdrücken."),
    ("Band & Strom", "Wickelspannung am Aufwickler",
     "Zu hohe Wickelspannung drückt Abdrücke in die Schicht, zu niedrige lässt das Coil teleskopieren. Einstellung je Material und Banddicke festlegen."),
    ("Band & Strom", "Teleskop-Coils vermeiden",
     "Ein seitlich verschobenes Coil beschädigt Kanten beim Transport. Kantenführung am Aufwickler prüfen und Coils sauber stapeln."),
    ("Band & Strom", "Führungsrollen leichtgängig",
     "Schwergängige Führungsrollen ziehen am Band und verursachen Kratzer. Rollen sollen sich mit der Hand leicht drehen lassen."),
    ("Band & Strom", "Kontaktrollen-Belag entfernen",
     "Auf Kontaktrollen setzen sich Metall und Salze ab. Der Belag erhöht den Übergangswiderstand – Rollen nach Plan reinigen."),
    ("Band & Strom", "Kontaktfläche zum Band",
     "Je kleiner die Auflage der Kontaktrolle, desto höher der Strom pro Fläche – das kann das Band an der Kontaktstelle verfärben. Anpressung und Auflage gleichmäßig halten."),
    ("Band & Strom", "Spannung je Zelle notieren",
     "Neben dem Strom auch die Spannung je Zelle aufschreiben. Steigt die Spannung bei gleichem Strom, stimmt etwas mit Anoden, Kontakten oder Bad nicht."),
    ("Band & Strom", "Polung nie verwechseln",
     "Nach Arbeiten an Kabeln oder Gleichrichtern die Polung prüfen. Falsch gepolt löst sich die Schicht auf, statt zu wachsen."),
    ("Band & Strom", "Strom stufenweise erhöhen",
     "Beim Anfahren den Strom nicht schlagartig auf den Sollwert drehen, sondern mit der Geschwindigkeit steigern. Das schont Bad und Schicht."),
    ("Band & Strom", "Geschwindigkeit messen",
     "Die angezeigte Bandgeschwindigkeit kann von der echten abweichen. Gelegentlich mit Meterzähler und Stoppuhr nachprüfen."),
    ("Band & Strom", "Einfädelplan an der Anlage",
     "Eine Skizze, wie das Band durch alle Rollen und Bäder geführt wird, spart beim Einfädeln Zeit und Fehler – besonders für neue Kollegen."),
    ("Band & Strom", "Banddicke und Durchhang",
     "Dünne Bänder hängen zwischen den Rollen stärker durch. Dadurch ändert sich der Abstand zu den Anoden – Bandzug an die Dicke anpassen."),
    ("Band & Strom", "Ober- und Unterseite unterschiedlich?",
     "Viele Linien haben getrennte Ströme für Ober- und Unterseite. Wenn eine Seite zu dünn ist, gezielt nur diese Seite anpassen."),
    ("Band & Strom", "Erdschluss-Überwachung",
     "Isolationsfehler zwischen Anlage und Erde führen zu Streuströmen. Meldet die Überwachung einen Fehler, sofort der Elektrik Bescheid geben."),
    ("Band & Strom", "Bandriss vorbeugen",
     "Bandrisse passieren oft an Spleißstellen, Kantenrissen oder bei zu hoher Spannung. Kantenrisse am Coil frühzeitig herausschneiden."),
    ("Band & Strom", "Nach Bandriss",
     "Nach einem Bandriss alle Bäder auf Bandreste prüfen, bevor neu eingefädelt wird. Ein Stück Band im Bad verursacht Kurzschluss."),
    ("Band & Strom", "Gleichrichter-Fehlerspeicher",
     "Viele Gleichrichter speichern Störungen. Bei unerklärlichen Fehlern den Fehlerspeicher auslesen lassen – oft steht die Uhrzeit drin."),
    ("Band & Strom", "Strom pro Breite merken",
     "Für jeden Artikel den Strom pro Zentimeter Bandbreite notieren. So lässt sich bei neuen Breiten schnell ein Startwert rechnen."),
    ("Band & Strom", "Luftmesser richtig einstellen",
     "Luftmesser nach den Bädern verringern die Ausschleppung. Richtig eingestellt sparen sie Chemie, falsch eingestellt verblasen sie Lösung auf Nachbarwannen."),
    ("Band & Strom", "Abquetschrollen-Druck",
     "Abquetschrollen sollen das Band gleichmäßig abstreifen. Ungleicher Druck lässt auf einer Seite mehr Lösung durch – Streifen und Verschleppung."),
    ("Band & Strom", "Rollenbezüge prüfen",
     "Gummi- oder Kunststoffbezüge auf Rollen quellen in manchen Chemikalien auf oder werden rissig. Beschädigte Bezüge tauschen."),
    ("Band & Strom", "Meterzähler pro Coil",
     "Die gelaufenen Meter pro Coil aufschreiben. Bei Fehlern lässt sich so genau sagen, bei welchem Meter das Problem anfing."),
    ("Spülen", "Spülzeit reicht nicht bei hoher Geschwindigkeit",
     "Bei schnellerer Linie ist das Band kürzer in jeder Spüle. Wird die Geschwindigkeit dauerhaft erhöht, prüfen, ob die Spülwirkung noch reicht."),
    ("Spülen", "Gegenstromprinzip",
     "In Kaskaden fließt das Wasser entgegen der Bandrichtung: frisches Wasser kommt in die letzte Spüle. Falsch angeschlossene Kaskaden spülen schlecht."),
    ("Spülen", "Überlauf frei halten",
     "Verstopfte Überläufe lassen Spülen überlaufen oder stehen. Überläufe bei der Reinigung mitprüfen."),
    ("Spülen", "Spülen nach Wochenende erneuern",
     "Spülwasser, das übers Wochenende steht, kann verkeimen oder sich anreichern. Vor dem Start kurz frisch durchlaufen lassen."),
    ("Spülen", "Sprühen und Tauchen kombinieren",
     "Eine Tauchspüle mit anschließender Sprühspüle spült besser als zwei gleiche Tauchspülen. Die Sprühdüsen müssen dafür frei sein."),
    ("Spülen", "Wasser nicht zu kalt",
     "Sehr kaltes Spülwasser im Winter spült schlechter und kann heiße Lösungen auf dem Band schockartig abkühlen. Wo möglich temperieren."),
    ("Spülen", "Leitwert zwischen Stationen",
     "Den Leitwert nicht nur in der Endspüle messen, sondern auch in den Spülen vor den Edelmetallbädern. Dort kostet Verschleppung am meisten."),
    ("Spülen", "Spritzwasser auf dem Boden",
     "Ständig nasse Böden an einer Spüle zeigen Leckagen oder falsch eingestellte Düsen. Ursache beheben – Rutschgefahr und Chemieverlust."),
    ("Spülen", "Spülen nach Gold-Stripper getrennt",
     "Spülwasser nach dem cyanidischen Stripper kommt in die Cyanid-Abwasserbehandlung, nicht ins normale Abwasser."),
    ("Spülen", "VE-Anlage überwachen",
     "Die VE-Wasseranlage hat Grenzwerte und Wartungsintervalle. Fällt sie aus, merkt man es an Flecken – vorher die Anzeige im Blick haben."),
    ("Spülen", "Totwasser vermeiden",
     "Ecken ohne Strömung in Spülen sammeln Schmutz. Zulauf und Ablauf so anordnen, dass das ganze Becken durchströmt wird."),
    ("Spülen", "Spritzdüsen nicht verdrehen",
     "Beim Reinigen werden Düsen leicht verdreht. Nach der Reinigung prüfen, ob alle Düsen wieder aufs Band zeigen."),
    ("Spülen", "Wasserverbrauch erfassen",
     "Wasserzähler je Spülgruppe zeigen, wo am meisten verbraucht wird. Plötzlich mehr Verbrauch kann eine Leckage oder offenen Hahn bedeuten."),
    ("Spülen", "Rückführung prüfen",
     "Wird Spülwasser in ein Bad zurückgeführt, darauf achten, dass keine fremden Stoffe mitkommen. Nur Spülen direkt nach demselben Bad zurückführen."),
    ("Vorbehandlung", "Reinigertemperatur am Bandaustritt",
     "Die Badtemperatur wird oft an einer Stelle gemessen. Gelegentlich auch nahe dem Bandaustritt messen – dort kann es kühler sein."),
    ("Vorbehandlung", "Ansatz genau nach Rezept",
     "Beim Neuansatz von Reiniger Mengen abwiegen und dokumentieren. „Ungefähr“ angesetzte Bäder sind später schwer zu korrigieren."),
    ("Vorbehandlung", "Silikat-Reste",
     "Manche Reiniger enthalten Silikate. Werden sie schlecht abgespült, können sie die Haftung stören. Spülen nach dem Reiniger nicht vernachlässigen."),
    ("Vorbehandlung", "Beize nicht zu lange",
     "Wo gebeizt wird: zu lange Beizzeit greift das Grundmaterial an und raut auf. Bei langsamer Linie die Beizwirkung im Blick behalten."),
    ("Vorbehandlung", "Reinigungsstufen nicht verwechseln",
     "Jede Stufe hat ihre Aufgabe: Grobentfettung, Feinentfettung, Aktivierung. Nachdosieren immer mit dem richtigen Produkt für die richtige Wanne."),
    ("Vorbehandlung", "Ölige Coilenden",
     "Die ersten und letzten Meter eines Coils sind oft öliger oder verschmutzter. Diese Bereiche genauer beobachten."),
    ("Vorbehandlung", "Reiniger nicht mischen",
     "Reiniger verschiedener Hersteller nicht mischen. Sie können sich gegenseitig unwirksam machen."),
    ("Vorbehandlung", "Badalter dokumentieren",
     "Datum des letzten Ansatzes an die Wanne schreiben. So sieht jeder, wie alt der Reiniger ist."),
    ("Vorbehandlung", "Fett-Test mit Teststift",
     "Neben dem Wasserbruchtest gibt es Teststifte oder Tinten für die Oberflächenspannung. Sie zeigen schnell, ob eine Oberfläche fettfrei ist."),
    ("Vorbehandlung", "Pumpen im Reiniger",
     "Öl und Schaum können Pumpen im Reiniger zusetzen. Pumpendruck und Fördermenge regelmäßig kontrollieren."),
    ("Vorbehandlung", "Schmutzeintrag aus der Halle",
     "Staub von Gabelstaplern oder Schleifarbeiten landet auf offenen Wannen und Coils. Wannen abdecken und Schleifarbeiten nicht neben der Linie."),
    ("Vorbehandlung", "Verschleppung von Reiniger ins Nickel",
     "Kommt Reiniger bis ins Nickel, ändert sich dort der pH und es bilden sich Hydroxide. Gute Spüle und Aktivierung schützen das Nickel."),
    ("Vorbehandlung", "Bei Haftungsfehler erst hier",
     "Über die Hälfte aller Haftungsfehler hat ihre Ursache in der Vorbehandlung. Bei Abplatzern zuerst Reiniger, Spüle und Aktivator prüfen."),
    ("Vorbehandlung", "Vorbehandlung als Erstes starten",
     "Nach Stillstand die Vorbehandlungsbäder zuerst auf Temperatur bringen – sie brauchen oft am längsten."),
    ("Vorbehandlung", "Grobentfettung entlastet",
     "Eine gute Grobentfettung vorne verlängert die Lebensdauer der Feinentfettung. Beide Stufen gleich ernst nehmen."),
    ("U-Cleaner", "Temperatur und Ultraschall",
     "Ultraschall wirkt in warmer Reinigerlösung meist besser, aber nicht beliebig heiß. Die Temperatur aus dem Datenblatt einhalten."),
    ("U-Cleaner", "Entgasen nach Neuansatz",
     "Frisch angesetzte Lösung enthält gelöste Luft, die den Ultraschall dämpft. Nach dem Ansatz einige Zeit mit Ultraschall laufen lassen, bevor produziert wird."),
    ("U-Cleaner", "Schwinger nicht trocken laufen lassen",
     "Ultraschall nie bei leerer oder halbleerer Wanne einschalten – das kann die Schwinger zerstören."),
    ("U-Cleaner", "Band nicht zu nah",
     "Läuft das Band zu dicht an den Schwingern, gibt es ungleichmäßige Reinigung und im Extremfall Oberflächenschäden. Abstand nach Vorgabe halten."),
    ("U-Cleaner", "Partikel im Ultraschallbad",
     "Ultraschall löst Partikel vom Band, die dann im Bad schweben. Filtration im Ultraschallbad verhindert, dass sie wieder aufs Band kommen."),
    ("U-Cleaner", "Leistungsanzeige notieren",
     "Die Leistungsanzeige der Generatoren regelmäßig aufschreiben. Ein schleichender Rückgang zeigt alternde Schwinger."),
    ("U-Cleaner", "Ultraschall nach Wartung testen",
     "Nach jeder Arbeit an der Wanne mit dem Folientest prüfen, ob alle Schwinger wieder arbeiten."),
    ("E-Cleaner", "Stromdichte im E-Cleaner",
     "Zu wenig Strom reinigt schlecht, zu viel kann das Band anlaufen lassen oder Schaum bilden. Stromdichte aus dem Datenblatt einstellen."),
    ("E-Cleaner", "Kathodisch oder anodisch?",
     "Kathodisch entsteht mehr Gas und eine kräftige Reinigung, aber Metallverunreinigungen können sich abscheiden. Anodisch bleibt die Oberfläche sauberer, kann aber anlaufen. Die vorgegebene Schaltung einhalten."),
    ("E-Cleaner", "Metallbelag auf dem Band",
     "Ein dünner dunkler Film nach dem kathodischen E-Cleaner kann von abgeschiedenen Fremdmetallen kommen. Dann ist das Bad oft verbraucht."),
    ("E-Cleaner", "Leitfähigkeit des Reinigers",
     "Sinkt die Leitfähigkeit des E-Cleaners, steigt die Spannung. Leitfähigkeit oder Konzentration regelmäßig kontrollieren."),
    ("E-Cleaner", "Elektrodenabstand",
     "Verbogene oder verschobene Elektroden verursachen ungleiche Reinigung. Abstand nach Wartung prüfen."),
    ("E-Cleaner", "Abdeckung wegen Gas",
     "Im E-Cleaner entstehen Wasserstoff und Sauerstoff. Absaugung muss laufen, keine Funken in der Nähe."),
    ("E-Cleaner", "Erst Tauch-, dann E-Cleaner",
     "Der E-Cleaner arbeitet am besten auf vorgereinigter Oberfläche. Ist die Vorentfettung schwach, wird der E-Cleaner schnell überlastet."),
    ("E-Cleaner", "Badtemperatur im E-Cleaner",
     "Auch der E-Cleaner hat ein Temperaturfenster. Zu kalt reinigt er schlechter, zu heiß verdunstet viel Wasser."),
    ("E-Cleaner", "Verschmutzte Kontakte",
     "Der E-Cleaner braucht guten Stromkontakt zum Band. Verschmutzte Kontaktrollen machen die Reinigung ungleich."),
    ("E-Cleaner", "E-Cleaner nach Ah wechseln",
     "Neben der Zeit gibt auch der Ah-Zähler einen guten Hinweis, wann der E-Cleaner erschöpft ist."),
    ("Nickelaktivator", "Sichtkontrolle nach dem Aktivator",
     "Nach einer guten Aktivierung ist die Oberfläche gleichmäßig hell und wird vom Wasser vollständig benetzt. Flecken oder Abperlen sind Warnzeichen."),
    ("Nickelaktivator", "Kein Antrocknen vor dem Nickel",
     "Zwischen Aktivator und Nickel darf das Band nicht antrocknen. Bei Stillstand das Band feucht halten oder die Stelle markieren."),
    ("Nickelaktivator", "Aktivator nicht verdünnen lassen",
     "Spülwasser, das in den Aktivator getragen wird, verdünnt ihn. Abquetschrollen vor dem Aktivator sauber halten."),
    ("Nickelaktivator", "Eisen im Aktivator",
     "Steigt der Eisengehalt im Aktivator, gelangt Eisen ins Nickel. Eisenquellen finden: Stahlteile, Rost von Gestellen."),
    ("Nickelaktivator", "Aktivatorwanne reinigen",
     "Beim Wechsel Bodenschlamm und Beläge entfernen. Alter Schlamm verunreinigt den frischen Ansatz sofort."),
    ("Nickelaktivator", "Frische für CuSn6",
     "Auch auf CuSn6 hängt die Haftung am Aktivator. Wechselt die Haftung zwischen guten und schlechten Coils, die Aktivatorkonzentration verfolgen."),
    ("Nickelaktivator", "Dämpfe absaugen",
     "Saure Aktivatoren geben Dämpfe ab. Absaugung prüfen – Korrosion an Rollen und Gestell zeigt zu schwache Absaugung."),
    ("Nickelaktivator", "Nachschärfen dokumentieren",
     "Jede Säurezugabe mit Menge und Uhrzeit notieren. So lässt sich der Verbrauch je Schicht verfolgen."),
    ("Nickel (12 Bäder)", "pH-Messung bei richtiger Temperatur",
     "pH-Werte hängen von der Temperatur ab. Proben bei der Temperatur messen, die das Datenblatt angibt, oder mit Temperaturausgleich."),
    ("Nickel (12 Bäder)", "pH steigt beim Betrieb",
     "In vielen Nickelbädern steigt der pH durch den Betrieb langsam an. Regelmäßig messen und mit der vorgegebenen Säure korrigieren."),
    ("Nickel (12 Bäder)", "Borsäure als Puffer",
     "In klassischen Nickelbädern puffert Borsäure den pH an der Oberfläche. Fehlt sie, brennt die Schicht schneller an. Gehalt analysieren."),
    ("Nickel (12 Bäder)", "Borsäure-Kristalle",
     "Bei zu kalter Temperatur kann Borsäure auskristallisieren – an Wannenwänden oder Heizern. Temperatur halten, auch bei Stillstand."),
    ("Nickel (12 Bäder)", "Nickel-Anoden im Sack",
     "Anodensäcke halten Anodenschlamm zurück. Ein gerissener Sack lässt Schlamm ins Bad und gibt Rauigkeit."),
    ("Nickel (12 Bäder)", "Sulfamat oder Watts?",
     "Nickelbäder gibt es auf Sulfamat- oder Sulfatbasis (Watts). Beide haben andere Regeln für Chlorid, Temperatur und Zusätze – immer das eigene Datenblatt nehmen."),
    ("Nickel (12 Bäder)", "Sulfamat nicht überhitzen",
     "Sulfamat-Nickelbäder können sich bei zu hoher Temperatur und niedrigem pH zersetzen. Temperatur nach oben begrenzen."),
    ("Nickel (12 Bäder)", "Innere Spannung messen",
     "Die Spannung in der Nickelschicht lässt sich mit Messstreifen bestimmen. Steigt sie, drohen Risse beim Biegen."),
    ("Nickel (12 Bäder)", "Aktivkohle-Behandlung",
     "Aktivkohle entfernt organische Verunreinigungen, aber auch Netzmittel und Zusätze. Danach alles nach Vorgabe neu dosieren."),
    ("Nickel (12 Bäder)", "Selektiv reinigen mit Dummy-Blech",
     "Bei Kupfer- oder Zinkverunreinigung ein Wellblech bei niedriger Stromdichte einsetzen. Die Fremdmetalle scheiden sich bevorzugt dort ab."),
    ("Nickel (12 Bäder)", "Dummy-Blech regelmäßig wechseln",
     "Ein voll belegtes Dummy-Blech wirkt nicht mehr. Blech herausnehmen, ansehen und tauschen, wenn es dunkel belegt ist."),
    ("Nickel (12 Bäder)", "Pumpe saugt Luft",
     "Eine Pumpe, die Luft ansaugt, bringt feine Bläschen ins Bad – sie setzen sich als Pits auf dem Band ab. Saugseite und Dichtungen prüfen."),
    ("Nickel (12 Bäder)", "Filtration mehrfach pro Stunde",
     "Das ganze Badvolumen sollte mehrmals pro Stunde durch den Filter laufen. Filterleistung mit dem Badvolumen vergleichen."),
    ("Nickel (12 Bäder)", "Nickelmenge in der Spüle",
     "Wie viel Nickel in der Standspüle ankommt, zeigt die Ausschleppung. Luftmesser und Abquetschrollen verringern sie."),
    ("Nickel (12 Bäder)", "Zellen gleich einstellen",
     "Wenn 12 Zellen gleich arbeiten sollen, müssen Strom, Temperatur und Badzusammensetzung überall gleich sein. Abweichungen zwischen Zellen aufschreiben."),
    ("Nickel (12 Bäder)", "Erste Zellen sind wichtiger",
     "Die ersten Nickelzellen legen die Grundschicht auf das aktivierte Band. Dort sind Sauberkeit und richtige Stromdichte für die Haftung besonders wichtig."),
    ("Nickel (12 Bäder)", "Anoden nachfüllen nach Plan",
     "Anodenkörbe regelmäßig nachfüllen, nicht erst wenn die Spannung steigt. Ein fester Tag pro Woche hilft."),
    ("Nickel (12 Bäder)", "Nickelpellets sauber lagern",
     "Anodenmaterial trocken und abgedeckt lagern. Verschmutzte Pellets bringen Staub und Öl ins Bad."),
    ("Nickel (12 Bäder)", "Matte Stellen im Nickel",
     "Matte Flecken in einer sonst halbglänzenden Schicht deuten auf fehlende Zusätze, organische Verunreinigung oder schlechte Anströmung."),
    ("Nickel (12 Bäder)", "Nickel zu dünn trotz Strom",
     "Stimmt der Strom, aber das Nickel ist zu dünn, kann die Stromausbeute gesunken sein – oft durch zu niedrigen pH oder Verunreinigung."),
    ("Nickel (12 Bäder)", "Badvolumen kennen",
     "Für richtige Zugaben muss man das Volumen jeder Wanne kennen. Volumen an jede Wanne schreiben."),
    ("Nickel (12 Bäder)", "Zusätze nicht direkt aufs Band",
     "Zusätze langsam an einer Stelle mit guter Umwälzung zugeben, nicht direkt neben dem Band. Sonst gibt es Flecken."),
    ("Nickel (12 Bäder)", "Härte nach Kundenvorgabe",
     "Manche Kunden geben Härte oder Duktilität des Nickels vor. Dann gehören Härte- oder Biegeprüfungen in den Prüfplan."),
    ("Nickel (12 Bäder)", "Nickel und Lötbarkeit",
     "Bei Zinn auf Nickel bestimmt die Nickeloberfläche die Haftung des Zinns. Passives oder verunreinigtes Nickel gibt schlechtes Zinn."),
    ("Nickel (12 Bäder)", "Hull-Zelle richtig lesen",
     "Auf dem Hull-Zellen-Blech zeigen links die hohe und rechts die niedrige Stromdichte. Ein gutes Bad ist über den genutzten Bereich gleichmäßig."),
    ("Nickel (12 Bäder)", "Wasserqualität beim Auffüllen",
     "Nickelbäder nur mit VE-Wasser auffüllen. Stadtwasser bringt Kalk und Chlorid ins Bad."),
    ("Nickel (12 Bäder)", "Anodenfläche zu Kathodenfläche",
     "Das Verhältnis von Anoden- zu Bandfläche beeinflusst, wie gut sich die Anoden lösen. Zu kleine Anodenfläche führt zu Passivierung."),
    ("Nickel (12 Bäder)", "Nickel nicht nachts abkühlen lassen",
     "Wo möglich, die Nickelbäder bei kurzen Stillständen warm halten. Ständiges Aufheizen und Abkühlen kostet Energie und fördert Ausfällungen."),
    ("Palladium-Strike", "Strike-Wirkung messen",
     "Ein Strike ist sehr dünn. Ob er arbeitet, zeigt vor allem der Haftungstest der folgenden Palladiumschicht."),
    ("Palladium", "Palladium-Nickel-Legierung",
     "Bei PdNi-Schichten bestimmt die Badzusammensetzung den Nickelanteil der Schicht. Verschiebt sich das Verhältnis im Bad, verschiebt es sich in der Schicht."),
    ("Palladium", "Legierung messen",
     "Mit XRF lässt sich auch der Palladiumanteil in PdNi messen. Steht er im Prüfplan, regelmäßig mitmessen."),
    ("Palladium", "Ammoniak nachdosieren",
     "Ammoniakalische Palladiumbäder verlieren Ammoniak durch Verdunstung. pH regelmäßig messen und nach Vorgabe korrigieren."),
    ("Palladium", "Pd-Bad nicht zu warm",
     "Höhere Temperatur verdampft mehr Ammoniak und verändert die Schicht. Temperatur im Fenster halten."),
    ("Palladium", "Pd-Bad abdecken",
     "Abdeckungen verringern Ammoniakverlust und Geruch. Abdeckungen nach Arbeiten wieder auflegen."),
    ("Palladium", "Palladium und Wasserstoff im Lager",
     "Frisch beschichtete Teile mit Pd können eingelagerten Wasserstoff langsam abgeben. Falls der Kunde Prüfungen nach Lagerung macht, Muster ebenfalls lagern und prüfen."),
    ("Palladium", "Pd-Konzentration analysieren",
     "Den Palladiumgehalt regelmäßig analysieren und nach Ah nachdosieren. Zu wenig Palladium macht die Schicht dunkel und rau."),
    ("Palladium", "Pd-Spüle als Sparspüle",
     "Die erste Spüle nach dem Palladium enthält ausgeschlepptes Metall. Als Standspüle führen und zur Rückgewinnung geben."),
    ("Palladium", "Anoden im Palladium",
     "Palladiumbäder arbeiten meist mit unlöslichen Anoden. Deren Zustand bestimmt die Stromverteilung – Anoden regelmäßig ansehen."),
    ("Palladium", "Haftung Pd–Au",
     "Die Goldschicht auf Palladium haftet nur gut, wenn das Palladium frisch und aktiv ist. Kurze Wege und ein funktionierender Goldaktivator sind wichtig."),
    ("Palladium", "Mikroporen prüfen",
     "Bei dünnen Pd-Schichten zeigt ein Porositätstest, ob die Schicht geschlossen ist. Bei Korrosionsreklamationen einer der ersten Tests."),
    ("Palladium", "Pd-Schicht gleichmäßig",
     "XRF-Messungen an mehreren Stellen zeigen, ob das Palladium über die Breite gleich dick ist. Dünne Stellen sind meist am Rand oder in Vertiefungen."),
    ("Goldaktivator", "Goldaktivator nicht verschleppen",
     "Aktivatorsäure im Goldbad verändert pH und Abscheidung. Spüle zwischen Aktivator und Gold sauber halten."),
    ("Goldaktivator", "Konzentration messen",
     "Auch der Goldaktivator verbraucht sich. Regelmäßig titrieren und nach Vorgabe nachschärfen."),
    ("Goldaktivator", "Aktivator nach Stillstand",
     "Nach längerem Stillstand den Goldaktivator prüfen, bevor wieder vergoldet wird. Verdunstung und Verunreinigung verändern ihn."),
    ("Goldaktivator", "Sichtprüfung",
     "Trübung oder Bodensatz im Goldaktivator sind ein Zeichen, dass er gewechselt werden sollte."),
    ("Goldaktivator", "Kurzer Weg zum Gold",
     "Je kürzer die Zeit zwischen Aktivator, Spüle und Gold, desto besser die Haftung. Bei Stillstand das betroffene Bandstück markieren."),
    ("Goldaktivator", "Sauberes Wasser davor",
     "VE-Wasser in der Spüle vor dem Goldaktivator verhindert, dass Kalk und Chlorid mitgeschleppt werden."),
    ("Gold", "Hartgold enthält Kobalt oder Nickel",
     "Hartgold für Kontakte enthält eine kleine Menge Kobalt oder Nickel. Diese Härtebildner müssen im Sollbereich bleiben, sonst wird das Gold zu weich oder spröde."),
    ("Gold", "Härtebildner analysieren",
     "Kobalt- bzw. Nickelgehalt im Goldbad regelmäßig analysieren lassen. Er wird mitverbraucht und muss nachdosiert werden."),
    ("Gold", "Goldschicht nicht reiben",
     "Frisches Gold ist empfindlich gegen Reibung. Kontakt mit Rollen und Führungen nach dem Gold so gering wie möglich halten."),
    ("Gold", "Selektivgold und Maske",
     "Bei selektiver Vergoldung bestimmen Masken oder Spritzdüsen die Goldfläche. Verschleiß an Masken zeigt sich als ausgefranster Goldrand."),
    ("Gold", "Goldrand messen",
     "Die Lage der Goldkante gehört bei Selektivgold in den Prüfplan. Mit Lupe oder Messmikroskop prüfen."),
    ("Gold", "Gold nach Spüle sofort trocknen",
     "Wassertropfen auf Gold hinterlassen Ringe. Trockner und Luftmesser direkt nach der letzten Spüle müssen gut arbeiten."),
    ("Gold", "pH-Elektrode für Gold",
     "pH-Elektroden altern in Goldbädern. Regelmäßig mit Pufferlösung kalibrieren und rechtzeitig tauschen."),
    ("Gold", "Goldbad-Volumen halten",
     "Verdunstung konzentriert das Goldbad auf. Badstand mit VE-Wasser auffüllen, sonst ändern sich alle Konzentrationen."),
    ("Gold", "Goldflecken nach Lagerung",
     "Dunkle Flecken auf Gold nach Lagerung können von Nickeldiffusion durch Poren oder von Spülresten kommen. Porosität und Endspüle prüfen."),
    ("Gold", "Abgeschiedenes Gold rechnen",
     "Goldverbrauch pro Coil = Fläche × Dicke × Dichte. Wer das einmal ausrechnet, sieht, wie viel jeder Zehntelmikrometer kostet."),
    ("Gold", "Organische Abbauprodukte",
     "Mit der Zeit sammeln sich organische Stoffe im Goldbad. Sie zeigen sich als Farbänderung. Reinigung nur nach Vorgabe des Lieferanten."),
    ("Gold", "Zu hohe Härte",
     "Ist das Gold zu hart, kann es beim Biegen reißen. Härtebildner und Stromdichte prüfen."),
    ("Gold", "Steckzyklen beim Kunden",
     "Der Kunde prüft oft, wie viele Steckvorgänge die Goldschicht aushält. Dafür sind Dicke, Härte und Nickelunterlage gemeinsam wichtig."),
    ("Gold", "Gold-Anoden nicht vertauschen",
     "Unlösliche Anoden im Gold sind auf das Bad abgestimmt. Ersatz nur gleicher Art einbauen."),
    ("Gold", "Goldkonzentration nicht zu hoch",
     "Mehr Gold im Bad als nötig erhöht den Ausschleppverlust. Konzentration im Sollbereich halten, nicht „auf Vorrat“ dosieren."),
    ("Gold", "Sicherer Umgang mit Kaliumgoldcyanid",
     "Das Goldsalz zum Nachdosieren ist cyanidhaltig und giftig. Nur mit Schutzausrüstung und nach Betriebsanweisung handhaben."),
    ("Gold", "Gold-Inventur",
     "Goldsalz-Bestand regelmäßig zählen und mit dem Dosierbuch vergleichen. Unterschiede sofort klären."),
    ("Gold", "Zu dünnes Gold beim Anfahren",
     "Beim Anfahren erreichen Temperatur und Strom im Gold oft zuletzt ihren Sollwert. Erste Meter extra messen."),
    ("Gold", "Gold auf Nickel ohne Palladium",
     "Liegt Gold direkt auf Nickel, ist die Haftung vom Zustand des Nickels abhängig. Passives Nickel gibt schlecht haftendes Gold."),
    ("Gold", "Hull-Zelle fotografieren",
     "Hull-Zellen-Bleche aus dem Goldbad mit Datum fotografieren. Farbänderungen über Wochen lassen sich so vergleichen."),
    ("Gold", "Gold und Fingerabdruck-Test",
     "Ein Fingerabdruck auf Gold wird oft erst Tage später sichtbar. Darum ist das Handschuhgebot beim Gold besonders streng."),
    ("Gold", "Goldfläche und Schichtdicke dokumentieren",
     "Für jeden Artikel Goldfläche und Dicke im Schichtbuch festhalten. Grundlage für Kosten und Reklamationsbearbeitung."),
    ("Gold-Stripper", "Stripper-Temperatur",
     "Die Strippgeschwindigkeit hängt stark von der Temperatur ab. Temperatur im Fenster halten, damit die Wirkung gleich bleibt."),
    ("Gold-Stripper", "Gestripptes Gold ist wertvoll",
     "Die Stripperlösung enthält das abgelöste Gold. Sie wird nicht entsorgt, sondern zur Goldrückgewinnung gegeben."),
    ("Gold-Stripper", "Notfallplan kennen",
     "Jeder, der am Stripper arbeitet, muss wissen: Wo ist der Notfallkoffer, wer ist Ersthelfer, welche Nummer wird gewählt."),
    ("Gold-Stripper", "pH des Strippers",
     "Cyanidische Lösungen müssen alkalisch bleiben. Fällt der pH, kann Blausäuregas entstehen – pH regelmäßig prüfen und nach Vorgabe einstellen."),
    ("Gold-Stripper", "Keine Säureflaschen in der Nähe",
     "Säuren haben neben dem Stripper nichts zu suchen. Nachdosierbehälter für Säure woanders lagern."),
    ("Gold-Stripper", "Spritzschutz am Stripper",
     "Spritzschutz und Abdeckung verhindern, dass cyanidhaltige Tropfen auf Nachbarbereiche gelangen."),
    ("Gold-Stripper", "Stripper nur wo nötig",
     "Jedes Strippen kostet Zeit, Chemie und Gold-Rückgewinnung. Je genauer die Selektivvergoldung, desto weniger muss gestrippt werden."),
    ("Gold-Stripper", "Lösungswechsel mit Plan",
     "Den Stripperwechsel planen und nur mit zwei Personen und voller Schutzausrüstung durchführen."),
    ("Zinnaktivator", "Aktivator vor dem Zinn ist kurz",
     "Der Zinnaktivator soll nur die Oberfläche aktivieren. Zu lange Einwirkung greift das Nickel an."),
    ("Zinnaktivator", "Spüle davor alkalifrei",
     "Alkalische Reste aus dem Strippbereich neutralisieren den Zinnaktivator und sind wegen Cyanid gefährlich. Die Spülen dazwischen gründlich halten."),
    ("Zinnaktivator", "Badstand prüfen",
     "Sinkt der Badstand im Zinnaktivator, taucht das Band nicht mehr vollständig ein. Badstand jede Schicht prüfen."),
    ("Zinnaktivator", "Aktivator und Zinn aus einer Hand",
     "Viele Lieferanten stimmen Aktivator und Zinnbad aufeinander ab. Nicht Produkte verschiedener Systeme mischen."),
    ("Zinnaktivator", "Haftung des Zinns prüfen",
     "Schlechte Zinnhaftung zeigt sich beim Biegen oder Klebebandtest. Dann zuerst Zinnaktivator und Spüle davor prüfen."),
    ("Zinnaktivator", "Aktivator nicht zu kalt",
     "Im Winter kann ein Aktivator ohne Heizung stark abkühlen. Wirkung lässt nach – Temperatur aufschreiben."),
    ("Zinn", "Whisker kennen",
     "Zinnwhisker sind feine Metallhärchen, die aus Zinnschichten wachsen und Kurzschlüsse verursachen können. Nickel als Sperrschicht und Mattzinn verringern das Risiko."),
    ("Zinn", "Mattzinn statt Glanzzinn",
     "Für Kontakte wird meist Mattzinn verlangt, weil es weniger organische Einschlüsse und weniger Whiskerneigung hat. Glanzzinn nur nach Kundenvorgabe."),
    ("Zinn", "Zinn(IV) vermeiden",
     "Zinn(II) oxidiert durch Luft zu Zinn(IV), das als Schlamm ausfällt. Weniger Lufteintrag (keine stark sprudelnde Umwälzung) schont das Bad."),
    ("Zinn", "Antioxidans nachdosieren",
     "Viele Zinnbäder enthalten Zusätze gegen Oxidation. Werden sie nicht nachdosiert, steigt der Zinnschlamm schnell."),
    ("Zinn", "Zinnanoden im Sack",
     "Auch Zinnanoden gehören in Anodensäcke, damit Schlamm nicht aufs Band kommt. Säcke regelmäßig auf Risse prüfen."),
    ("Zinn", "Zinnanoden passivieren",
     "Bei zu hoher Anodenstromdichte bildet sich ein Belag auf den Zinnanoden und die Spannung steigt. Ausreichend Anodenfläche einsetzen."),
    ("Zinn", "Zinnverbrauch nach Ah",
     "Zinn wird über die Anoden nachgeliefert. Anodenverbrauch und Zinngehalt im Bad gemeinsam verfolgen."),
    ("Zinn", "Weiße Flecken nach dem Trocknen",
     "Weiße Flecken auf Zinn kommen oft von Salzresten. Endspüle mit VE-Wasser und guter Trocknung verhindern sie."),
    ("Zinn", "Zinn an der Luft",
     "Frisches Zinn bildet schnell eine dünne Oxidschicht. Das ist normal – zu dicke Oxide durch Feuchte und Wärme beim Lagern verschlechtern aber die Lötbarkeit."),
    ("Zinn", "Zinndicke an der Einpresszone",
     "Bei Einpresskontakten ist die Zinndicke oft eng toleriert. Zu viel Zinn erhöht die Einpresskraft, zu wenig verschlechtert den Kontakt."),
    ("Zinn", "Lötbarkeit nach Alterung",
     "Kunden prüfen Lötbarkeit oft nach künstlicher Alterung (Dampf). Muster sollten diesen Test auch nach einigen Wochen Lagerung bestehen."),
    ("Zinn", "Zinn-Kupfer-Phasen beim Reflow",
     "Beim Umschmelzen wächst an der Grenzfläche eine intermetallische Schicht. Zu viel Hitze lässt sie zu dick werden – Reflow-Profil einhalten."),
    ("Zinn", "Zinnbad sauber filtern",
     "Feine Filter halten Zinnschlamm zurück. Ein voller Filter lässt Partikel durch und gibt raue Stellen."),
    ("Zinn", "Glänzende Ränder bei Mattzinn",
     "Glänzende Bereiche am Rand deuten oft auf zu hohe Stromdichte oder zu hohe Zusatzkonzentration hin."),
    ("Zinn", "Zinnbad nicht verdünnen",
     "Zu viel Spülwasser im Zinnbad senkt Zinn- und Säurekonzentration. Abquetschrollen davor sauber und richtig eingestellt halten."),
    ("Zinn", "Temperatur im Sommer",
     "Im Sommer kann das Zinnbad ohne Kühlung über den Sollwert steigen. Kühlung rechtzeitig prüfen."),
    ("Zinn", "Zinn auf Rückstellmuster",
     "Von verzinnten Aufträgen Rückstellmuster trocken lagern. Bei Lötreklamationen kann man so vergleichen."),
    ("Zinn", "Nachtauchlösung nicht verschleppen",
     "Nach einer Schutz-Nachtauchlösung muss gut gespült und getrocknet werden. Rückstände können die Lötbarkeit stören."),
    ("Zinn", "Zinn-Hull-Zelle",
     "Auch beim Zinn zeigt die Hull-Zelle, ob Zusätze und Stromdichte passen: gleichmäßig hellgrau ist gut, dunkle oder glänzende Zonen nicht."),
    ("Zinn", "Zinnbad nicht mit Nickel verunreinigen",
     "Nickel, das ins Zinnbad verschleppt wird, verändert die Schicht. Spülen zwischen Nickel und Zinn gründlich halten."),
    ("Labor & Analytik", "Probe richtig ziehen",
     "Proben immer an derselben Stelle, bei laufender Umwälzung und mit sauberem Gefäß nehmen. Eine schlechte Probe ergibt eine falsche Korrektur."),
    ("Labor & Analytik", "Probengefäß beschriften",
     "Jede Probe sofort mit Bad, Datum und Uhrzeit beschriften. Unbeschriftete Proben sind wertlos."),
    ("Labor & Analytik", "Probe abkühlen lassen",
     "Heiße Proben vor der Titration oder pH-Messung auf die vorgegebene Temperatur bringen. Sonst stimmen die Werte nicht."),
    ("Labor & Analytik", "Bürette und Pipette sauber",
     "Verschmutzte Glasgeräte verfälschen Titrationen. Nach jeder Analyse mit VE-Wasser spülen."),
    ("Labor & Analytik", "Titrierlösungen haben ein Ablaufdatum",
     "Maßlösungen verändern sich mit der Zeit. Ablaufdatum beachten und Titer regelmäßig prüfen."),
    ("Labor & Analytik", "Doppelbestimmung bei Zweifel",
     "Sieht ein Analysenwert ungewöhnlich aus, die Analyse wiederholen, bevor nachdosiert wird. Ein Ablesefehler kann teuer werden."),
    ("Labor & Analytik", "pH-Meter kalibrieren",
     "pH-Meter täglich oder vor jeder Messreihe mit zwei Pufferlösungen kalibrieren. Elektrode feucht aufbewahren."),
    ("Labor & Analytik", "Pufferlösungen frisch",
     "Offene Pufferlösungen verändern sich. Für die Kalibrierung immer frische Portion nehmen, nicht in die Vorratsflasche zurückgießen."),
    ("Labor & Analytik", "XRF-Messfleck richtig setzen",
     "Der Messfleck muss vollständig auf der Messfläche liegen – nicht auf Kante oder Loch. Sonst misst das Gerät zu wenig."),
    ("Labor & Analytik", "Messprogramm passend wählen",
     "Für Ni/Pd/Au oder Ni/Sn braucht das XRF das richtige Programm. Mit falschem Programm sind die Werte unbrauchbar."),
    ("Labor & Analytik", "Analysen als Kurve",
     "Analysenwerte jedes Bades in eine Tabelle oder Grafik eintragen. Ein Trend zeigt Probleme Tage vor dem ersten Fehler."),
    ("Labor & Analytik", "Externes Labor für Spuren",
     "Fremdmetalle in kleinen Mengen lassen sich oft nur im Fachlabor bestimmen. Regelmäßig eine Probe einschicken lohnt sich."),
    ("Labor & Analytik", "Lieferanten-Service nutzen",
     "Viele Chemielieferanten analysieren Badproben kostenlos oder günstig. Das Angebot regelmäßig nutzen."),
    ("Labor & Analytik", "Oberflächenspannung messen",
     "Für Netzmittel in Nickel- und anderen Bädern gibt die Oberflächenspannung einen schnellen Zahlenwert. Ergebnis ins Schichtbuch."),
    ("Labor & Analytik", "Dichte als Zusatzwert",
     "Die Dichte einer Lösung ist schnell gemessen und zeigt grobe Konzentrationsänderungen. Gute Ergänzung zur Titration."),
    ("Labor & Analytik", "Hull-Zelle immer gleich",
     "Hull-Zellen-Tests nur vergleichbar, wenn Strom, Zeit, Temperatur und Blech immer gleich sind. Eine feste Arbeitsanweisung hilft."),
    ("Labor & Analytik", "Querschliff für Schichtaufbau",
     "Ein Querschliff zeigt jede Schicht unter dem Mikroskop. Gut für Reklamationen und zur Überprüfung des XRF."),
    ("Labor & Analytik", "Haftungstests einheitlich",
     "Klebebandtest, Biegetest und Wärmetest immer gleich durchführen. Nur dann lassen sich Ergebnisse verschiedener Schichten vergleichen."),
    ("Labor & Analytik", "Laborbuch führen",
     "Alle Analysen mit Datum, Wert, Bearbeiter und Korrektur notieren. Das Laborbuch ist das Gedächtnis der Anlage."),
    ("Fehlersuche", "Fehlerbild genau beschreiben",
     "Statt „Schicht schlecht“ besser: wo (Rand, Mitte, Seite), wie (Fleck, Streifen, Abplatzer), seit wann, welche Schicht. Das halbiert die Suchzeit."),
    ("Fehlersuche", "Lupe und Mikroskop zuerst",
     "Viele Fehler erkennt man unter der Lupe: Pits haben runde Ränder, Partikel sitzen in Knospen, Kratzer laufen in Bandrichtung."),
    ("Fehlersuche", "Welche Schicht ist betroffen?",
     "Bei einem Fehler zuerst klären, ob er in Nickel, Palladium, Gold oder Zinn liegt. Dann gezielt an dieser Station suchen."),
    ("Fehlersuche", "Fehler im Abstand",
     "Wiederholt sich ein Fehler in festem Abstand, passt der Abstand meist zum Umfang einer Rolle. Rollenumfang = Durchmesser × 3,14."),
    ("Fehlersuche", "Schichtweise abtragen",
     "Im Labor kann man Schichten nacheinander ablösen und schauen, wo der Fehler beginnt. So findet man die verursachende Station."),
    ("Fehlersuche", "Fehler nur bei einem Coil",
     "Tritt ein Fehler nur bei einem Coil auf, liegt die Ursache eher im Material oder in der Vorbehandlung dieses Coils."),
    ("Fehlersuche", "Fehler bei allen Coils",
     "Haben alle Coils denselben Fehler, liegt die Ursache in der Anlage oder einem Bad."),
    ("Fehlersuche", "Fehler nach Wartung",
     "Tritt ein Fehler direkt nach einer Wartung auf, zuerst prüfen: Anoden richtig eingesetzt? Blenden an Ort? Düsen ausgerichtet? Polung richtig?"),
    ("Fehlersuche", "Fehler nach Badwechsel",
     "Nach einem Neuansatz kann ein Bad zu frisch sein (fehlende Einarbeitung) oder falsch angesetzt. Ansatzprotokoll und Hull-Zelle prüfen."),
    ("Fehlersuche", "Fehler bei Temperaturwechsel",
     "Morgens nach kalter Nacht oder an heißen Tagen auftretende Fehler deuten auf Temperaturprobleme in Bädern oder Spülen hin."),
    ("Fehlersuche", "Abplatzer nach Wärme",
     "Platzt die Schicht erst nach Erwärmung (z. B. beim Kunden), deutet das auf eingeschlossenen Wasserstoff oder schwache Haftung hin. Wärmetest im Labor nachstellen."),
    ("Fehlersuche", "Blasen nach Tagen",
     "Blasen, die erst nach Lagerung erscheinen, kommen oft von eingeschlossener Lösung oder Gas unter der Schicht. Vorbehandlung und Aktivierung prüfen."),
    ("Fehlersuche", "Verfärbte Kanten",
     "Dunkle oder bunte Kanten kommen von zu hoher Stromdichte oder von Lösung, die an der Kante antrocknet. Blenden und Spülung prüfen."),
    ("Fehlersuche", "Kratzer in Laufrichtung",
     "Kratzer längs zum Band kommen von Rollen, Führungen oder Abstreifern. Bandweg abfahren und jede Kontaktstelle prüfen."),
    ("Fehlersuche", "Druckstellen",
     "Regelmäßige Druckstellen entstehen an Rollen mit Belag oder Fremdkörpern. Rollen reinigen und Bezüge prüfen."),
    ("Fehlersuche", "Schicht zu dick an einer Seite",
     "Ist eine Bandseite dauerhaft dicker, liegt das Band schief oder ein Anodenkorb ist näher. Bandlauf und Anoden prüfen."),
    ("Fehlersuche", "Schicht schwankt im Coil",
     "Schwankt die Dicke entlang des Coils, schwankt der Strom oder die Geschwindigkeit. Aufzeichnungen von Gleichrichter und Antrieb ansehen."),
    ("Fehlersuche", "Nebel auf dem Gold",
     "Ein milchiger Schleier auf Gold kommt oft von schlechter Endspülung oder Rückständen aus dem Goldbad. Leitwert der Spülen prüfen."),
    ("Fehlersuche", "Gold zu rot oder zu blass",
     "Abweichende Goldfarbe zeigt meist ein Problem im Goldbad: Härtebildner, pH, Temperatur oder Verunreinigung. Analyse machen."),
    ("Fehlersuche", "Zinn mit dunklen Punkten",
     "Dunkle Punkte im Zinn sind oft eingebaute Partikel oder Zinnschlamm. Filter und Anodensäcke prüfen."),
    ("Fehlersuche", "Zinn schlecht benetzbar",
     "Perlt beim Löttest das Lot ab, sind Oxide, organische Reste oder Kupferdiffusion möglich. Lagerbedingungen und Nickeldicke prüfen."),
    ("Fehlersuche", "Fehler nur bei hoher Geschwindigkeit",
     "Wird ein Fehler bei schnellerer Linie schlimmer, reichen Verweilzeit, Spülung oder Stromdichte-Fenster nicht mehr aus."),
    ("Fehlersuche", "Fehler nur bei langsamer Geschwindigkeit",
     "Bei sehr langsamer Linie kann das Band in Aktivatoren zu lange liegen oder zwischen Stationen antrocknen."),
    ("Fehlersuche", "Fehler beim Anfahren",
     "Fehler nur in den ersten Metern nach dem Start deuten auf Bäder, die noch nicht im Sollbereich sind, oder auf angetrocknete Stellen."),
    ("Fehlersuche", "Mehrere Fehler auf einmal",
     "Treten mehrere verschiedene Fehler gleichzeitig auf, ist oft eine gemeinsame Ursache dahinter – z. B. Ausfall der VE-Anlage oder eines Gleichrichters."),
    ("Fehlersuche", "Kundenmuster mit eigenem Muster vergleichen",
     "Bei Reklamation das Kundenteil mit dem eigenen Rückstellmuster vergleichen. Ist das Rückstellmuster gut, ist der Schaden vielleicht erst später entstanden."),
    ("Fehlersuche", "Nicht zu früh aufhören",
     "Wenn der Fehler nach einer Korrektur verschwindet, die Ursache trotzdem notieren und prüfen, ob sie wirklich behoben ist."),
    ("Fehlersuche", "Fehlerkatalog mit Fotos",
     "Ein Ordner mit Fotos typischer Fehler und ihren Ursachen hilft allen Schichten. Jeden gelösten Fehler ergänzen."),
    ("Fehlersuche", "Technik früh holen",
     "Bei unbekannten Fehlern lieber früh die Technik oder den Chemielieferanten anrufen, als lange zu probieren."),
    ("Wartung", "Heizstäbe auf Isolationsfehler",
     "Defekte Heizstäbe können Strom ins Bad leiten. Bei Fehlerstrom-Auslösungen an Heizungen diese von der Elektrik prüfen lassen."),
    ("Wartung", "Wannen auf Risse",
     "Kunststoffwannen altern und können Risse bekommen. Bei Stillstand Wannen und Schweißnähte ansehen."),
    ("Wartung", "Auffangwannen leer halten",
     "Auffangwannen unter den Bädern müssen leer und sauber sein, damit eine Leckage sofort auffällt."),
    ("Wartung", "Dosierpumpen kalibrieren",
     "Dosierpumpen fördern mit der Zeit weniger. Fördermenge regelmäßig mit einem Messzylinder nachprüfen."),
    ("Wartung", "Schläuche tauschen",
     "Dosier- und Filterschläuche werden spröde. Nach Plan tauschen, bevor sie platzen."),
    ("Wartung", "Absaugklappen prüfen",
     "Verstellte oder verklebte Absaugklappen saugen an der falschen Stelle. Einstellung nach Reinigung kontrollieren."),
    ("Wartung", "Kühlwasser für Gleichrichter",
     "Wassergekühlte Gleichrichter brauchen sauberes Kühlwasser. Durchfluss und Temperatur überwachen."),
    ("Wartung", "Lager von Rollen schmieren",
     "Rollenlager außerhalb der Bäder nach Plan schmieren, damit sie leichtgängig bleiben – aber kein Fett in die Bäder bringen."),
    ("Wartung", "Antrieb und Kette",
     "Antriebsketten und Riemen auf Spannung und Verschleiß prüfen. Ein ruckelnder Antrieb gibt Querstreifen."),
    ("Wartung", "Sensoren reinigen",
     "pH- und Leitwertsonden in der Anlage setzen sich mit Belägen zu. Reinigen und kalibrieren nach Plan."),
    ("Wartung", "Not-Aus testen",
     "Not-Aus-Schalter regelmäßig auf Funktion prüfen. Im Ernstfall muss die Linie sofort stehen."),
    ("Wartung", "Wartungsbuch führen",
     "Jede Wartung mit Datum, Arbeit und Name eintragen. So weiß jeder, was zuletzt gemacht wurde."),
    ("Wartung", "Wartungsfenster nutzen",
     "Feiertage und Betriebsferien für große Arbeiten einplanen: Wannenreinigung, Anodenwechsel, Pumpenrevision."),
    ("Wartung", "Verschleißteile beobachten",
     "Teile, die oft kaputtgehen, in einer Liste sammeln. Vielleicht gibt es eine bessere Ausführung oder einen anderen Lieferanten."),
    ("Qualität", "Messstellen festlegen",
     "Für jeden Artikel festlegen, wo genau gemessen wird. Wer an verschiedenen Stellen misst, bekommt verschiedene Werte."),
    ("Qualität", "Messhäufigkeit nach Risiko",
     "Bei neuen Artikeln, nach Wechseln und bei engen Toleranzen öfter messen. Bei stabilen Läufen reicht der normale Takt."),
    ("Qualität", "Prüfprotokoll zum Coil",
     "Jedes Coil bekommt sein Prüfprotokoll mit Schichtdicken und Haftung. Bei Rückfragen des Kunden ist alles da."),
    ("Qualität", "Erstmusterfreigabe dokumentieren",
     "Wer hat das Erstmuster freigegeben, wann und mit welchen Werten? Das gehört ins Protokoll."),
    ("Qualität", "Sperren statt hoffen",
     "Ist ein Coil zweifelhaft, sperren und klären. Ein gesperrtes Coil ist billiger als eine Reklamation beim Kunden."),
    ("Qualität", "Sperrkennzeichnung eindeutig",
     "Gesperrte Coils deutlich kennzeichnen (z. B. rote Karte) und getrennt lagern, damit sie nicht versehentlich verschickt werden."),
    ("Qualität", "Kundenzeichnung kennen",
     "Die wichtigsten Anforderungen der Zeichnung (Schichtdicken, Bereiche, Prüfungen) sollten an der Anlage aushängen."),
    ("Qualität", "Toleranzen nicht ausreizen",
     "Wer immer am unteren Grenzwert fährt, rutscht bei kleinen Schwankungen unter das Minimum. Sicherheitsabstand einplanen."),
    ("Qualität", "Prüfmittel prüfen",
     "Auch Messschieber, Lupen und Thermometer brauchen regelmäßige Prüfung. Prüfplaketten beachten."),
    ("Qualität", "Reklamation als Chance",
     "Jede Reklamation zeigt eine Lücke im Prozess. Ursache finden und Maßnahme festlegen, damit sie nicht wieder passiert."),
    ("Qualität", "8D-Bericht verständlich",
     "Bei Reklamationen fordern Kunden oft einen 8D-Bericht. Die Infos aus dem Schichtbuch sind dafür die wichtigste Grundlage."),
    ("Qualität", "Auditbereit sein",
     "Schichtbuch, Prüfprotokolle und Wartungsbuch aktuell halten. Dann ist jedes Kundenaudit entspannt."),
    ("Qualität", "Optik bei gutem Licht",
     "Sichtprüfungen bei guter, gleichmäßiger Beleuchtung machen. Unter schlechtem Licht übersieht man Flecken."),
    ("Qualität", "Grenzmuster für Optik",
     "Für optische Fehler Grenzmuster festlegen: Was ist noch gut, was nicht? So entscheidet jede Schicht gleich."),
    ("Qualität", "Verpackung gehört zur Qualität",
     "Eine gute Schicht kann durch falsche Verpackung verdorben werden. Verpackungsvorgaben des Kunden genau einhalten."),
    ("Sicherheit", "Persönliche Schutzausrüstung",
     "Schutzbrille, Handschuhe und Schürze sind bei allen Arbeiten an Bädern Pflicht – auch bei „nur kurz“ nachdosieren."),
    ("Sicherheit", "Richtige Handschuhe",
     "Nicht jeder Handschuh hält jede Chemikalie aus. Die vorgeschriebenen Handschuhe aus der Betriebsanweisung nutzen und bei Beschädigung tauschen."),
    ("Sicherheit", "Gesicht schützen beim Nachdosieren",
     "Beim Zugeben konzentrierter Chemikalien Gesichtsschutz tragen. Spritzer ins Gesicht sind die häufigste schwere Verletzung."),
    ("Sicherheit", "Erste Hilfe kennen",
     "Wissen, wo Augenspülflasche, Notdusche und Erste-Hilfe-Kasten sind. Bei Augenkontakt sofort lange spülen."),
    ("Sicherheit", "Leckage melden",
     "Jede Leckage, auch klein, sofort melden. Kleine Tropfstellen werden schnell zu großen Schäden."),
    ("Sicherheit", "Abwasser nicht verdünnen",
     "Abwasser darf nicht mit Frischwasser verdünnt werden, um Grenzwerte einzuhalten. Abwasserbehandlung richtig betreiben."),
    ("Sicherheit", "Abfälle trennen",
     "Edelmetallhaltige Abfälle, Filterkerzen, Schlämme und normale Abfälle getrennt sammeln. Edelmetall ist Geld, Schlamm ist Sondermüll."),
    ("Sicherheit", "Gefahrstoffschrank",
     "Chemikalien nach Gebrauch zurück in den Gefahrstoffschrank. Offene Behälter an der Linie sind eine Unfallquelle."),
    ("Sicherheit", "Arbeiten in Wannen",
     "Das Betreten oder Hineinbeugen in leere Wannen ist gefährlich (Dämpfe, Restchemie). Nur mit Freigabe, Lüftung und Sicherungsposten."),
    ("Sicherheit", "Elektrik nur durch Fachleute",
     "Arbeiten an Gleichrichtern und Stromschienen nur durch Elektrofachkräfte. Auch kleine Reparaturen nicht selbst machen."),
    ("Sicherheit", "Unterweisung jedes Jahr",
     "Die jährliche Sicherheitsunterweisung ernst nehmen. Neue Chemikalien oder Verfahren brauchen eine eigene Einweisung."),
    ("Schicht & Team", "Übergabe am Bad",
     "Die Schichtübergabe direkt an der Anlage machen, nicht im Pausenraum. So kann man Auffälliges gleich zeigen."),
    ("Schicht & Team", "Offene Punkte aufschreiben",
     "Was nicht fertig wurde, klar ins Schichtbuch: „Filter Nickel 5 noch tauschen“. Die nächste Schicht weiß dann Bescheid."),
    ("Schicht & Team", "Neue Kollegen begleiten",
     "Neue Mitarbeiter die ersten Wochen mit erfahrenen Kollegen arbeiten lassen. Jede Station einmal zeigen und erklären."),
    ("Schicht & Team", "Wissen teilen",
     "Wer einen Trick gefunden hat, der hilft, sollte ihn den anderen Schichten zeigen – oder ins Schichtbuch schreiben."),
    ("Schicht & Team", "Kurze Schichtbesprechung",
     "Fünf Minuten zu Schichtbeginn: Was steht an, welche Artikel laufen, was war gestern auffällig."),
    ("Schicht & Team", "Gleiche Arbeitsweise in allen Schichten",
     "Alle Schichten sollten nach denselben Anweisungen arbeiten. Unterschiede zwischen Schichten führen zu Schwankungen in der Qualität."),
    ("Schicht & Team", "Arbeitsanweisungen aktuell",
     "Veraltete Anweisungen an der Anlage sind gefährlich. Nach jeder Änderung die Aushänge tauschen."),
    ("Kosten & Sparen", "Ausschleppung kostet am meisten",
     "Der größte Teil des Chemieverbrauchs geht oft durch Ausschleppung verloren, nicht durch die Schicht. Gute Abquetschrollen und Luftmesser sparen Geld."),
    ("Kosten & Sparen", "Edelmetall auf Minimum",
     "Gold- und Palladiumdicke nah am Mindestwert fahren, mit Sicherheitsabstand. Jeder Zehntelmikrometer mehr kostet bei großen Mengen viel."),
    ("Kosten & Sparen", "Ausschuss zählen",
     "Ausschuss in Metern und Euro erfassen. Wer die Zahl kennt, sieht, wo sich Verbesserung lohnt."),
    ("Kosten & Sparen", "Energie bei Stillstand",
     "Bei längeren Stillständen Heizungen nach Plan absenken, Absaugung und Pumpen wo erlaubt reduzieren. Das spart viel Strom."),
    ("Kosten & Sparen", "Badlebensdauer verlängern",
     "Gute Filtration, saubere Spülen und regelmäßige Analyse verlängern die Lebensdauer der Bäder. Jeder Neuansatz ist teuer."),
    ("Kosten & Sparen", "Rüstzeiten verkürzen",
     "Einstellwerte für jeden Artikel aufschreiben. Beim Artikelwechsel muss dann nicht neu probiert werden."),
    ("Kosten & Sparen", "Rückgewinnung lohnt sich",
     "Edelmetall aus Spülen, Strippern, Filtern und Proben gehört in die Rückgewinnung. Das summiert sich über das Jahr."),
    ("Kosten & Sparen", "Verbesserungsvorschläge",
     "Ideen aus der Schicht sind oft die besten. Vorschläge sammeln und ausprobieren – viele kleine Verbesserungen sparen am meisten."),
]

# Sicherheit beim cyanidischen Gold-Stripper – steht jeden Tag in der Rubrik

# ── 197 Vertiefungs-Tipps (Aziz 24.12.2026: „noch mehr, aber nur wirklich nützliche“) ──
# Mit Rechenbeispielen, Schnelltests und klaren Entscheidungen, nichts doppelt zu den Tipps oben.
VERTIEFUNG = [
    # ── Band & Strom ──
    ("Band & Strom", "Benetzte Fläche richtig rechnen",
     "Ein 30 mm breites Vollband hat pro Meter auf beiden Seiten zusammen 6 dm². Sind 40 % ausgestanzt, bleiben nur 3,6 dm². "
     "Wer mit dem Vollband rechnet, fährt fast die 1,7-fache Stromdichte und wundert sich über Anbrennungen."),
    ("Band & Strom", "Rechenbeispiel Nickel für die Linie",
     "12 Zellen mit je 1 m aktiver Länge sind 12 m. Bei 6 m/min bleibt das Band 2 Minuten im Nickel. Bei 5 A/dm² ergibt das "
     "rund 2 µm (5 × 0,2 µm × 2 min). Eigene Zellenlänge einsetzen, dann passt die Rechnung für euch."),
    ("Band & Strom", "Das Band selbst ist ein Widerstand",
     "CuSn6 leitet nur etwa ein Drittel so gut wie CuNi2Si (rund 9 statt 25 MS/m). Bei 30 × 0,2 mm und 50 A fallen auf CuSn6 "
     "etwa 0,9 V pro Meter ab, auf CuNi2Si etwa 0,3 V. Deshalb braucht CuSn6 bei gleichem Strom mehr Spannung, ohne dass ein "
     "Fehler vorliegt."),
    ("Band & Strom", "Dünnes Band kann heiß werden",
     "50 A in einem CuSn6-Band von 30 × 0,2 mm erzeugen rund 45 Watt Wärme pro Meter. Im Bad ist das egal, an der Luft "
     "zwischen Kontaktrolle und Bad trocknet die Oberfläche an. Freie Strecke kurz halten und den Strom auf mehr Kontakte "
     "verteilen."),
    ("Band & Strom", "Eine ausgefallene Zelle rechnen",
     "Fällt eine von 12 gleich belasteten Nickelzellen aus, fehlen rund 8 % Schicht. Die übrigen 11 müssten je etwa 9 % mehr "
     "Strom fahren. Das geht nur, solange sie unter der erlaubten Stromdichte bleiben. Sonst das Band langsamer fahren."),
    ("Band & Strom", "Tempo 10 % hoch heißt nicht Strom 10 % hoch, wenn das Bad am Limit ist",
     "Kurz unter der Anbrenngrenze bringt mehr Strom nur Wasserstoff und raue Kanten. Vor jeder Tempoerhöhung prüfen, wie "
     "weit die am stärksten belastete Zelle noch von ihrer Grenze entfernt ist. Diese eine Zelle bestimmt das Tempo der "
     "Linie."),
    ("Band & Strom", "Kontaktwiderstand mit Millivolt finden",
     "Bei laufendem Strom den Spannungsabfall zwischen Stromschiene und Kontaktrolle messen lassen. 1 Milliohm zu viel macht "
     "bei 300 A schon 0,3 V und 90 Watt Wärme. Gleiche Messstellen an allen Zellen vergleichen, der Ausreißer ist die "
     "schlechte Verbindung. Nur durch Elektrofachkraft."),
    ("Band & Strom", "Spannung hoch oder Spannung runter?",
     "Höhere Spannung bei gleichem Strom: schlechter Kontakt, passive Anode, kaltes Bad oder zu wenig Leitsalz. Niedrigere "
     "Spannung bei gleichem Strom: Nebenschluss, Anode zu nah oder Bad zu warm. Die Richtung halbiert die Fehlersuche."),
    ("Band & Strom", "Band zwischen den Zellen wirkt bipolar",
     "Haben benachbarte Zellen sehr unterschiedliche Spannungen, kann das Band an einer Stelle kurz zur Anode werden. "
     "Frisches Nickel wird dort passiv und die nächste Lage haftet schlecht. Zeichen dafür: Nickel blättert von Nickel ab, "
     "wie Glimmer. Ströme benachbarter Zellen nicht grundlos stark unterschiedlich einstellen."),
    ("Band & Strom", "Mit Strom ins Edelmetallbad",
     "Gold und Palladium können sich auf unedlerem Nickel auch ohne Strom abscheiden. Diese Tauchschicht haftet schlecht und "
     "bringt Nickel ins Bad. Darum muss schon beim Eintauchen Strom anliegen, auch beim Anfahren und beim Spleiß."),
    ("Band & Strom", "Lichtbogen erkennen",
     "Kleine Schmelzperlen oder dunkle Punkte mit Krater kommen vom Funken an der Kontaktrolle, nicht vom Bad. Ursache sind "
     "Druck, Belag oder ein springendes Band. Badkorrekturen helfen dann nicht, sie verschlechtern nur ein gesundes Bad."),
    ("Band & Strom", "Restlänge auf dem Coil ausrechnen",
     "Länge in Metern = 0,785 × (D² − d²) ÷ Dicke ÷ 1000, alles in mm. Beispiel: außen 1000, Kern 400, Band 0,2 plus Papier "
     "0,05 ergibt rund 2640 m. Bei 10 m/min sind das etwa 4,4 Stunden bis zum Wechsel."),
    ("Band & Strom", "Speicher vor dem Spleiß durchrechnen",
     "Speicherlänge geteilt durch Bandgeschwindigkeit ist die Zeit für den Spleiß. 30 m bei 10 m/min sind genau 3 Minuten. "
     "Dauert euer Spleiß länger, vorher das Tempo senken und die Ströme mitnehmen, statt das Band in den Bädern stehen zu "
     "lassen."),
    ("Band & Strom", "Bandzug in Newton pro mm²",
     "Der Zug muss zum Querschnitt passen. 60 N auf 30 × 0,2 mm sind 10 N/mm², auf 30 × 0,1 mm schon 20 N/mm². Bei "
     "gestanztem Band zählt nur der schmalste Steg, dort steigt die Belastung am schnellsten."),
    ("Band & Strom", "Rollenabdruck am Abstand erkennen",
     "Wiederholt sich ein Fehler, Abstand messen und mit dem Rollenumfang vergleichen: 80 mm Durchmesser = 251 mm, 100 mm = "
     "314 mm, 150 mm = 471 mm, 200 mm = 628 mm. Eine Liste aller Rollendurchmesser an der Anlage spart langes Suchen."),
    ("Band & Strom", "Zwei Rampen statt einer",
     "Beim Anfahren erst das Band auf Kriechgang bringen, dann den Strom, dann beides gemeinsam hochfahren. Beim Anhalten "
     "umgekehrt: gemeinsam herunter, Strom zuletzt aus. So entstehen weder Brandstellen noch stromlose Strecken."),
    # ── Spülen ──
    ("Spülen", "Was eine zweite Spülstufe bringt",
     "Schleppt das Band 1 Liter pro Stunde ein und laufen 100 Liter Wasser zu, verdünnt eine Spüle etwa 100-fach. Zwei "
     "Stufen im Gegenstrom schaffen mit denselben 100 Litern rund 10.000-fach. Mehr Stufen schlagen immer mehr Wasser."),
    ("Spülen", "Ausschleppung selbst messen",
     "Standspüle frisch ansetzen, Volumen und gefahrene Bandfläche notieren, nach einer Schicht das Metall analysieren. "
     "Metallmenge geteilt durch Badkonzentration und Fläche ergibt die Ausschleppung in Milliliter pro m². Danach sieht man, "
     "ob neue Abquetschrollen wirklich etwas bringen."),
    ("Spülen", "Nicht nur den Leitwert der letzten Spüle ansehen",
     "Der Leitwert zeigt Salze und Säuren, aber keine Öle, Tenside oder organischen Zusätze. Flecken trotz gutem Leitwert? "
     "Dann die Spülprobe schütteln: Bleibt Schaum stehen, werden Tenside verschleppt."),
    ("Spülen", "Leitwert ohne Band als Nullpunkt",
     "Den Leitwert jeder Spüle einmal mit laufendem Wasser, aber ohne Band aufschreiben. Ist dieser Wert schon hoch, liegt "
     "es am Wasser oder an der Regeneration der VE-Anlage. Steigt er erst mit Band, ist es Verschleppung."),
    ("Spülen", "Saure Spüle nach alkalischem Reiniger",
     "Alkalische Filme lassen sich mit reinem Wasser nur zäh abspülen, vor allem in Stanzecken. Eine schwach saure "
     "Zwischenspüle nach Vorgabe des Lieferanten neutralisiert sie schneller. Niemals im Bereich der cyanidischen Station."),
    ("Spülen", "Die Innenseite der Stanzkontur spült am schlechtesten",
     "Umgebogene Laschen und enge Schlitze halten Lösung zurück wie ein Schwamm. Zur Kontrolle ein Stück Band nach der "
     "letzten Spüle abschneiden, in wenig VE-Wasser legen und den Leitwert messen. Gutes und schlechtes Band unterscheiden "
     "sich deutlich."),
    ("Spülen", "Düse von schräg unten",
     "Sprühwasser senkrecht auf ein gestanztes Band schießt durch die Löcher, ohne die Kanten zu treffen. Düsen leicht gegen "
     "die Laufrichtung anstellen und beide Seiten versetzt anordnen. So wird der Film vom Band geschoben statt mitgenommen."),
    ("Spülen", "Standspüle hat ein Verfallsdatum",
     "Eine Sparspüle sammelt nicht nur Edelmetall, sondern auch Fremdmetalle und Abbauprodukte. Vor der Rückführung ins Bad "
     "immer auf Kupfer, Nickel und Eisen prüfen. Ist sie belastet, gehört sie in die Rückgewinnung und nicht ins Bad."),
    ("Spülen", "Spülwasser im Winter",
     "Kaltes Stadtwasser spült zäher und nimmt Borsäure schlechter auf. Tauchen im Winter weiße Kristalle hinter dem Nickel "
     "auf, zuerst die Spültemperatur messen und nicht das Nickelbad ändern."),
    # ── Vorbehandlung ──
    ("Vorbehandlung", "Fettfrei prüfen nach dem sauren Schritt",
     "Der Wasserbruchtest direkt nach dem alkalischen Reiniger kann täuschen, weil Tensidreste den Wasserfilm halten. "
     "Aussagekräftiger ist er nach Spüle und Aktivator. Reißt der Film erst dort auf, war das Band nie wirklich sauber."),
    ("Vorbehandlung", "Reiniger oder Aktivator schuld?",
     "Ein Stück Band von Hand gründlich entfetten, ein zweites Stück normal nehmen und beide durch die Linie laufen lassen. "
     "Haftet nur das handgereinigte Stück, liegt es an der Reinigung. Platzen beide ab, bei Aktivator oder Nickel suchen."),
    ("Vorbehandlung", "Neues Stanzöl erst im Becherglas testen",
     "Ein Tropfen des neuen Öls auf ein Blech, einen Tag warten, dann mit dem eigenen Reiniger bei Betriebstemperatur "
     "reinigen und den Wasserfilm ansehen. Chlorierte, geschwefelte oder silikonhaltige Öle gehen oft viel schwerer herunter "
     "als das alte."),
    ("Vorbehandlung", "Silikon ist der Albtraum jeder Haftung",
     "Silikonspray, manche Handcremes und Dichtmassen hinterlassen einen Film, den normale Reiniger kaum lösen. An der Linie "
     "und in der Stanzerei silikonfreie Produkte vorschreiben. Typisches Bild: runde Fehlstellen ohne Partikel in der Mitte."),
    ("Vorbehandlung", "Freie und gesamte Alkalität vergleichen",
     "Ist die freie Alkalität niedrig, die gesamte aber hoch, hat der Reiniger Öl und Kohlensäure aufgenommen. Nachdosieren "
     "bringt dann kaum noch etwas. Das Verhältnis der beiden Werte zeigt besser als das Datum, wann ein Neuansatz fällig "
     "ist."),
    ("Vorbehandlung", "Abstand Stanzen bis Galvanik",
     "Stanzöl verharzt mit der Zeit und lässt sich nach Wochen schwerer entfernen als am ersten Tag. Stanzdatum auf den "
     "Coilzettel schreiben und ältere Coils am Anfang der Schicht prüfen, solange der Reiniger frisch beobachtet wird."),
    ("Vorbehandlung", "Heißes Alkali und Kupferlegierungen",
     "Zu lange Kontaktzeit im heißen Reiniger lässt CuNi2Si und CuSn6 anlaufen. Bei Bandstillstand hilft kein Strom mehr. "
     "Diese Meter markieren und getrennt prüfen, auch wenn sie nach dem Aktivator wieder hell aussehen."),
    ("Vorbehandlung", "Schmutzige Mitte, saubere Ränder",
     "Ist die Bandmitte schlechter gereinigt, fehlt meist die Anströmung, weil Düsen verstopft sind oder das Band an einer "
     "Stütze anliegt. Sind die Ränder schlechter, kommt der Schmutz oft vom Ölfilm auf dem Bad. Das Muster zeigt die Stelle."),
    # ── U-Cleaner ──
    ("U-Cleaner", "Folientest vergleichbar machen",
     "Immer gleiche Folie, gleiche Tiefe, gleiche Zeit, zum Beispiel 30 Sekunden. Folie mit Datum und Position ins "
     "Schichtbuch kleben. Der Vergleich mit dem letzten Monat zeigt schleichenden Leistungsverlust. Danach Folienreste aus "
     "dem Bad holen, Aluminium löst sich im alkalischen Reiniger auf."),
    ("U-Cleaner", "Schatten im Ultraschall",
     "Führungen, Gitter und Halter zwischen Schwinger und Band werfen einen Schallschatten. Nach jedem Umbau prüfen, ob "
     "etwas im Weg steht. Ein schlecht gereinigter Längsstreifen, der immer an derselben Stelle liegt, ist das typische "
     "Zeichen."),
    ("U-Cleaner", "Ultraschall und dünne Stege",
     "Feine Laschen können im Ultraschall mitschwingen und sich verbiegen oder ermüden. Bei neuen, filigranen Artikeln Teile "
     "vor und nach dem U-Cleaner unter der Lupe vergleichen, bevor die ganze Rolle läuft."),
    ("U-Cleaner", "Tenside bestimmen die Temperatur",
     "Viele nichtionische Tenside werden oberhalb ihres Trübungspunkts unlöslich und schwimmen auf. Wird der heiße Reiniger "
     "plötzlich trüb oder fettig, kann er einfach zu warm sein. Nach dem Abkühlen wird er wieder klar."),
    ("U-Cleaner", "Erst Strömung, dann Schall",
     "Starke Umwälzung direkt vor dem Schwinger bringt Luftblasen in das Schallfeld und schwächt es. Die Pumpe so führen, "
     "dass die Lösung ausgetauscht wird, ohne dass Blasen vor den Schwingern ziehen."),
    ("U-Cleaner", "Ablösen heißt noch nicht abtransportieren",
     "Ultraschall löst Schmutz vom Band, wegtragen müssen ihn Filter und Überlauf. Kommt das Band sauber aus dem Bad, wird "
     "aber nach kurzer Zeit fleckig, ist oft die Filtration das Problem und nicht der Schall."),
    # ── E-Cleaner ──
    ("E-Cleaner", "Letzter Schritt möglichst anodisch, wenn das Datenblatt es erlaubt",
     "Kathodisch gelöste Metalle können sich als Schmutzfilm auf dem Band absetzen. Ein kurzer anodischer Abschluss löst "
     "diesen Film wieder. Bei Kupferlegierungen aber nur kurz, sonst läuft das Band an. Zeit und Strom vom Lieferanten "
     "festlegen lassen."),
    ("E-Cleaner", "Wasserstoffmenge ausrechnen",
     "Pro 1000 Amperestunden entstehen an der Kathode rund 420 Normliter Wasserstoff, in der warmen Halle noch etwas mehr. "
     "Ab 4 % in der Luft ist das Gemisch zündfähig. Fällt die Absaugung aus, muss deshalb der Gleichrichter aus."),
    ("E-Cleaner", "Schaumdecke kann knallen",
     "Eine dichte Schaumdecke auf dem E-Cleaner hält Wasserstoff und Sauerstoff fest. Ein Funke an der Kontaktrolle reicht "
     "dann für eine Verpuffung. Tenside passend zum E-Cleaner wählen, nie Reiniger aus dem Tauchbad einfüllen."),
    ("E-Cleaner", "Dunkler Film sofort nach dem E-Cleaner",
     "Mit weißem, feuchtem Tuch abwischen. Färbt es sich schwarz, liegt loser Belag auf dem Band, oft aus gelösten Metallen "
     "oder angegriffenem Grundmaterial. Bleibt das Tuch sauber, ist es eher eine feste Oxidschicht und Sache des Aktivators."),
    ("E-Cleaner", "Strom aus als Test",
     "Platzt die Schicht ab, einige Meter ohne E-Cleaner-Strom fahren und die Haftung vergleichen. Haftet es ohne Strom "
     "besser, kommt der Fehler aus dieser Station: falsche Polung, zu viel Strom oder Metalle im Bad. Diese Meter danach "
     "aussondern."),
    ("E-Cleaner", "Edelstahl-Elektroden im Blick",
     "Anodisch betriebene Edelstahlplatten können Eisen und Chrom abgeben, vor allem wenn Chlorid im Bad ist. Raue, dünne "
     "Platten rechtzeitig tauschen. Chrom ist besonders unangenehm, weil es im Nickel schon in kleinen Mengen Abplatzer "
     "macht."),
    ("E-Cleaner", "Reiniger mit hartem Wasser",
     "Hartes Wasser bindet Bestandteile des Reinigers und bildet einen Belag auf Band und Elektroden. Beim Ansatz und beim "
     "Nachfüllen die vom Lieferanten verlangte Wasserqualität nehmen. Weißer, fester Belag auf den Platten ist das sichtbare "
     "Zeichen."),
    # ── Nickelaktivator ──
    ("Nickelaktivator", "Nageltest auf Kupfer",
     "Einen blanken Stahlnagel eine Minute in eine Probe des sauren Aktivators im Becherglas halten. Wird er kupferfarben, "
     "ist gelöstes Kupfer drin. Das ersetzt keine Analyse, zeigt aber am Wochenende schnell, ob der Aktivator belastet ist. "
     "Nie den Nagel in die Wanne halten."),
    ("Nickelaktivator", "Zeit bis zum Nickel ausrechnen",
     "Liegt zwischen Aktivator und erster Nickelzelle 1 m, sind das bei 10 m/min 6 Sekunden, bei 2 m/min schon 30 Sekunden. "
     "Langsames Fahren ist hier das größere Risiko. Bei Kriechgang das Band mit VE-Wasser feucht halten."),
    ("Nickelaktivator", "Erste Nickelzelle hilft mit",
     "Ein guter Start gelingt mit sofortigem Strom beim Eintauchen und nicht mit einer stromlosen Strecke im Nickelbad. Ist "
     "die erste Zelle ausgefallen, startet das Band passiv in Zelle zwei. Dann lieber anhalten als weiterfahren."),
    ("Nickelaktivator", "Fluorid im Aktivator",
     "Manche Aktivatoren für siliziumhaltige Legierungen enthalten Fluorid. Das greift Titan und Glas an und ist giftig für "
     "Haut und Knochen. Vor dem Einsatz klären: Materialien der Wanne, passende Handschuhe und Calciumgluconat-Gel "
     "griffbereit."),
    ("Nickelaktivator", "Oxidierende Aktivatoren verhalten sich anders",
     "Aktivatoren mit Persulfat oder Peroxid tragen Metall ab und verbrauchen sich auch ohne Band. Kupfer beschleunigt den "
     "Zerfall. Behälter nie dicht verschließen, weil Sauerstoff entsteht und sich Druck aufbaut."),
    ("Nickelaktivator", "Abtrag mit der Waage messen",
     "Ein sauberes Blech mit bekannter Fläche wiegen, so lange tauchen wie das Band in der Linie, spülen, trocknen, wieder "
     "wiegen. 1 µm Abtrag sind bei Kupferlegierungen rund 90 mg pro dm². So erkennt man, ob der Aktivator zu schwach oder zu "
     "scharf ist."),
    ("Nickelaktivator", "Mehr Säure löst nicht jedes Problem",
     "Nicht Säuremangel, sondern gelöstes Metall bremst einen alten Aktivator oft. Wird er nach dem Nachschärfen nur für "
     "wenige Stunden besser, ist Neuansatz billiger als weiter zuzugeben und Ausschuss zu fahren."),
    # ── Nickel (12 Bäder) ──
    ("Nickel (12 Bäder)", "Zusatzmenge richtig ausrechnen",
     "Fehlende Gramm pro Liter × Badvolumen in Litern ÷ 1000 = Kilogramm. Fehlen 5 g/l Borsäure in 1000 Litern, sind das 5 "
     "kg. Bei Konzentraten durch den Gehalt teilen: 5 g/l Nickel aus einem Konzentrat mit 180 g/l brauchen rund 28 Liter."),
    ("Nickel (12 Bäder)", "Korrektur in zwei Hälften",
     "Erst die halbe Menge zugeben, gut umwälzen, neu messen, dann den Rest. Zu viel lässt sich fast nie herausholen, zu "
     "wenig jederzeit ergänzen. Das gilt besonders für Glanzbildner, Netzmittel und Säure."),
    ("Nickel (12 Bäder)", "Sulfamat: 5 Grad machen den Unterschied",
     "Bei Sulfamat-Nickel nimmt die Zersetzung über 60 °C stark zu. Versuche mit pH 4 zeigen von 65 auf 70 °C ungefähr die "
     "240-fache Geschwindigkeit. Das entstehende Ammonium lässt sich praktisch nicht entfernen. Übertemperatur muss deshalb "
     "die Heizung sicher abschalten."),
    ("Nickel (12 Bäder)", "Heizstab ist heißer als das Bad",
     "Das Thermometer zeigt 55 °C, direkt am Heizer können es viel mehr sein. Ohne Umwälzung zersetzt sich Sulfamat genau "
     "dort. Heizung mit Pumpe und Füllstand verriegeln: keine Strömung, keine Heizung."),
    ("Nickel (12 Bäder)", "pH mit Nickelcarbonat anheben",
     "Zum Anheben des pH eignet sich Nickelcarbonat, weil es kein fremdes Metall einbringt. Es löst sich langsam und gehört "
     "in einen Rührbehälter mit Filter, nie direkt ins Bad. Natronlauge fällt an der Eintropfstelle Nickelhydroxid aus und "
     "macht die Schicht rau."),
    ("Nickel (12 Bäder)", "Blinder pH-Anstieg sagt etwas aus",
     "Steigt der pH plötzlich schneller als sonst, entsteht mehr Wasserstoff als üblich. Dann zuerst Stromausbeute, "
     "Temperatur und Stromdichte prüfen und nicht nur Säure zugeben. Der Säureverbrauch pro Amperestunde ist ein guter "
     "Kennwert."),
    ("Nickel (12 Bäder)", "Fällt der pH, die Anoden ansehen",
     "Im normalen Betrieb steigt der pH im Nickelbad. Fällt er, arbeiten Anoden oft nicht mehr löslich, sondern entwickeln "
     "Sauerstoff. Dabei entsteht Säure. Anodenkörbe füllen, Chlorid oder Bromid messen und Kontakte prüfen."),
    ("Nickel (12 Bäder)", "Welche Zelle macht den Fehler?",
     "Zellen einzeln nacheinander stromlos schalten und jeweils ein markiertes Bandstück prüfen. Verschwindet der Fehler bei "
     "Zelle 7, liegt er dort. Bei 12 Zellen erst Gruppen von 6, dann 3 abschalten: nach vier Versuchen ist die Zelle "
     "gefunden. Schichtdicke dabei als Ausschuss einplanen."),
    ("Nickel (12 Bäder)", "Nickel blättert von Nickel",
     "Liegt unter dem Abplatzer wieder Nickel, war nicht die Vorbehandlung schuld. Der Strom war zwischendurch weg oder "
     "umgepolt, oder das Band ist zwischen zwei Zellen angetrocknet. Gleichrichter-Protokoll und Kontaktrollen dieser Zellen "
     "prüfen."),
    ("Nickel (12 Bäder)", "Dummy bei zwei Stromdichten",
     "Kupfer geht bevorzugt bei sehr kleiner Stromdichte heraus, oft um 0,2 bis 0,5 A/dm². Zink braucht meist etwas mehr. "
     "Ein gewelltes Blech bietet beide Bereiche zugleich. Danach mit der Hull-Zelle prüfen, ob die dunkle Zone verschwunden "
     "ist."),
    ("Nickel (12 Bäder)", "Dummy bewerten statt nur fahren",
     "Vor und nach dem Selektivreinigen Kupfer analysieren und die Amperestunden dazuschreiben. Sinkt der Wert nicht, kommt "
     "weiter Kupfer nach: ein Stück Band in der Wanne, blanke Stromschiene über dem Bad oder schlechte Spüle."),
    ("Nickel (12 Bäder)", "Stromschiene tropft Kupfer",
     "Grüne Salze an Kupferschienen über der Wanne fallen irgendwann ins Bad. Schienen beschichten oder abdecken und Beläge "
     "bei Stillstand trocken abnehmen, nie mit dem Schlauch in die Wanne spülen."),
    ("Nickel (12 Bäder)", "Chrom ist der heimlichste Feind",
     "Schon wenige Milligramm sechswertiges Chrom pro Liter können Nickel abplatzen lassen. Es kommt aus geliehenen Pumpen, "
     "Körben oder Schläuchen, die vorher im Chrombad waren. Fremde Geräte nie ungeprüft ins Nickel hängen."),
    ("Nickel (12 Bäder)", "Netzmittel passend zur Bewegung",
     "Für luftbewegte Bäder gibt es andere Netzmittel als für mechanisch bewegte. Das falsche schäumt stark oder wirkt nicht "
     "gegen Pits. Beim Umbau der Badbewegung immer das Netzmittel mit dem Lieferanten abstimmen."),
    ("Nickel (12 Bäder)", "Pits oben, Rauigkeit unten",
     "Knospen auf der nach oben zeigenden Bandseite entstehen durch absinkende Partikel: Filter und Anodensäcke prüfen. Pits "
     "an nach unten zeigenden Flächen entstehen durch hängende Gasblasen: Anströmung und Netzmittel prüfen."),
    ("Nickel (12 Bäder)", "Neuen Anodensack auskochen",
     "Neue Säcke enthalten Schlichte und Appretur, die im Bad Schaum und Pits machen. Vor dem Einsatz nach Vorgabe "
     "auswaschen, mit VE-Wasser spülen und in verdünnter Badlösung einweichen. Danach erst einhängen."),
    ("Nickel (12 Bäder)", "Korb nicht nur oben füllen",
     "Nickelpellets verkeilen sich und bilden Hohlräume, die von oben nicht zu sehen sind. Körbe beim Nachfüllen mit einem "
     "Kunststoffstab vorsichtig verdichten. Ein Loch im Korb zeigt sich als dünner Streifen auf gleicher Bandhöhe."),
    ("Nickel (12 Bäder)", "Titankorb ohne Nickel ist in Gefahr",
     "Ist der Korb leer, geht der Strom über das blanke Titan. Das isoliert erst und kann bei hoher Spannung durchbrechen "
     "und sich auflösen. Steigende Spannung bei leeren Körben also nie mit mehr Volt überfahren."),
    ("Nickel (12 Bäder)", "Biegedehnung ausrechnen",
     "Dehnung außen = Dicke ÷ (2 × Innenradius + Dicke). Biegt der Kunde 0,2 mm Band um einen Radius von 0,2 mm, sind das 33 "
     "%. Glanznickel reißt da fast sicher. Bei engen Radien duktiles Nickel wählen und die Biegung schon beim Muster "
     "nachstellen."),
    ("Nickel (12 Bäder)", "Riss bis ins Grundmaterial?",
     "Nach der Biegeprobe unter dem Mikroskop schauen: Sieht man in den Rissen Kupferrot, geht der Riss durchs Nickel, und "
     "dort beginnt später die Korrosion. Feine Risse nur in der Deckschicht sind anders zu bewerten. Kundengrenze gilt."),
    ("Nickel (12 Bäder)", "Schwefel im Nickel und Wärme",
     "Glanzbildner bauen Schwefel in die Schicht ein. Beim starken Erwärmen kann solches Nickel spröde werden. Für Bänder, "
     "die geschweißt, reflowt oder heiß eingesetzt werden, schwefelarmes Mattnickel mit dem Kunden klären."),
    ("Nickel (12 Bäder)", "Aktivkohle hat eine Aufnahmegrenze",
     "Bleibt eine Kohlepatrone zu lange im Kreislauf, nimmt sie nichts mehr auf und kann feinen Kohlestaub abgeben. "
     "Einsatzdatum auf das Gehäuse schreiben und immer eine feine Filterstufe dahinter setzen."),
    ("Nickel (12 Bäder)", "Badvolumen nach Verschlammung neu bestimmen",
     "Schlamm, Einbauten und falscher Füllstand machen das echte Volumen kleiner als auf dem Schild. Bei bekannter Zugabe "
     "den Anstieg messen: 5 kg Salz, Anstieg 6 g/l, dann sind es rund 830 Liter. Genau diese Zahl für Dosierungen nehmen."),
    # ── Palladium-Strike ──
    ("Palladium-Strike", "Strike heißt wenig Metall und viel Strom",
     "Ein Strike hat bewusst wenig Palladium, damit das Nickel nicht ohne Strom überzogen wird. Beim Wiederansatz deshalb "
     "nie einfach das Hauptbad einfüllen. Metallgehalt und Zeit aus dem Datenblatt nehmen."),
    ("Palladium-Strike", "Wann der Strike wieder an sollte",
     "Vorher Grenzen festlegen: zum Beispiel ein Abplatzer bei der Biegeprobe, ein neuer Artikel mit engem Biegeradius oder "
     "ein längerer Weg nach dem Nickel. Dann entscheidet nicht jede Schicht anders."),
    ("Palladium-Strike", "Leere Strike-Wanne als Falle",
     "Läuft das Band durch eine abgeschaltete, leere Station, trocknet Nickel dort an der Luft an und wird passiv. "
     "Feuchthalten mit VE-Wasser oder schwach sauer nach Vorgabe. Diese Strecke in Sekunden ausrechnen und im Schichtbuch "
     "vermerken."),
    # ── Palladium ──
    ("Palladium", "Palladium in Gramm rechnen",
     "1 Amperestunde scheidet bei voller Ausbeute knapp 2 g Palladium ab. 1 µm auf 1 m² sind 12 g. Mit beiden Zahlen lässt "
     "sich in einer Minute prüfen, ob Dosierung, Strom und gemessene Schicht zusammenpassen."),
    ("Palladium", "Faustregel Palladium: knapp 0,3 µm pro Minute",
     "Bei 1 A/dm² und voller Ausbeute wachsen rund 0,28 µm pro Minute. Liegt der Messwert deutlich darunter, geht Strom in "
     "Wasserstoff. Der steckt dann auch in der Schicht und macht Risse wahrscheinlicher."),
    ("Palladium", "Risse erst nach Stunden",
     "Palladium nimmt Wasserstoff auf und gibt ihn später wieder ab. Dabei schrumpft die Schicht. Biegeprobe und Mikroskop "
     "deshalb nicht nur direkt nach der Linie, sondern bei neuen Einstellungen auch am nächsten Tag machen."),
    ("Palladium", "Kupfer und Ammoniak vertragen sich nicht",
     "Ammoniakalische Bäder lösen Kupfer. Offene Stellen im Nickel, blanke Schnittkanten oder ein stehendes Band bringen "
     "dort Kupfer ins Palladium. Bei Bandstillstand Band herausheben oder Wanne ablassen, wie die Betriebsanweisung es "
     "vorgibt."),
    ("Palladium", "Chlorid wandert ins Palladium",
     "Viele Palladiumbäder vertragen fremde Salze nur begrenzt. Nach Wechsel des Aktivators oder des Ammoniaksalzes darauf "
     "achten, ob sich Farbe oder Spannung der Schicht ändern. Den Wechsel mit Datum ins Schichtbuch schreiben."),
    ("Palladium", "Kristalle am Beckenrand sind bares Geld",
     "Salzkrusten an Palladiumwannen, Pumpen und Anoden enthalten Edelmetall. Mit wenig VE-Wasser lösen und in den "
     "Edelmetallkreislauf geben, nie mit dem Schlauch in den Boden spülen."),
    ("Palladium", "PdNi-Dicke hängt an der Legierung",
     "Das XRF rechnet mit einer angenommenen Dichte. Verschiebt sich der Nickelanteil, stimmt auch die angezeigte Dicke "
     "nicht mehr. Bei PdNi immer Dicke und Zusammensetzung zusammen messen und dokumentieren."),
    ("Palladium", "Nickel unter PdNi misst sich schwer",
     "Das XRF sieht Nickel aus der Legierung und aus der Sperrschicht zugleich. Ohne passendes Messprogramm werden beide "
     "Schichten falsch verteilt. Einmal pro Artikel mit einem Querschliff gegenprüfen."),
    ("Palladium", "Gelöster Filter statt gelöstes Problem",
     "Ammoniakalische Bäder greifen manche Kleber und Kunststoffe von Filterkerzen an. Das gibt organische Verunreinigung "
     "ohne sichtbaren Grund. Nur Filter mit Freigabe für das Bad verwenden und neue Kerzen vorspülen."),
    # ── Goldaktivator ──
    ("Goldaktivator", "Test mit und ohne Verzögerung",
     "Ein Muster normal fahren, ein zweites nach dem Goldaktivator bewusst eine Minute an der Luft lassen. Platzt nur das "
     "zweite ab, ist die Zeit bis zum Gold kritisch. So kennt ihr die echte Reserve bei Bandstillstand."),
    ("Goldaktivator", "Nickel im Goldaktivator verfolgen",
     "Ist die Palladiumschicht löchrig oder zu dünn, löst der Aktivator Nickel darunter heraus. Steigt der Nickelgehalt "
     "schneller als sonst, ist das ein Hinweis auf ein Problem beim Palladium, nicht beim Aktivator."),
    ("Goldaktivator", "Cyanid ist in der Nähe",
     "Der Goldaktivator ist sauer, das Goldbad enthält Goldcyanid und der Stripper Cyanid. Eimer, Pumpen, Schläuche und "
     "Messbecher müssen je Bereich fest zugeordnet und farblich markiert sein. Ein vertauschter Eimer kann Blausäure "
     "freisetzen."),
    ("Goldaktivator", "Metallfreie Säure verwenden",
     "Billige technische Säure kann Eisen, Blei oder Kupfer mitbringen. Vor dem Goldbad lohnt sich die reinere Qualität. Die "
     "Mehrkosten sind klein gegen eine Reinigung des Goldbads."),
    # ── Gold ──
    ("Gold", "Gold in Gramm ausrechnen",
     "1 µm Gold auf 1 m² sind rund 19 g. 0,1 µm zu viel auf einem 10 mm breiten Streifen über 1000 m kosten also etwa 19 g "
     "Gold. Diese Rechnung mit dem Tagespreis neben das Messgerät hängen."),
    ("Gold", "Streuung kostet mehr als der Mittelwert",
     "Wer 0,8 µm Mindestdicke garantiert und ±0,15 µm streut, muss im Mittel 0,95 µm fahren. Mit ±0,05 µm reichen 0,85 µm. "
     "Das spart rund 10 % Gold, ohne eine einzige Stelle zu dünn zu machen."),
    ("Gold", "Stromausbeute beim Gold selbst bestimmen",
     "Blech wiegen, mit bekanntem Strom und bekannter Zeit vergolden, wieder wiegen. 1 Amperestunde ergäbe bei 100 % etwa "
     "7,35 g Gold. Kommen 2,6 g heraus, sind es 35 %. Monatlich gemacht zeigt der Wert früh, wenn das Bad altert."),
    ("Gold", "Goldsalz richtig umrechnen",
     "Kaliumgoldcyanid enthält rund 68 % Gold. Für 100 g Gold im Bad braucht man also etwa 146 g Salz. Immer das Zertifikat "
     "der Charge nehmen und zu zweit abwiegen und unterschreiben."),
    ("Gold", "Ausbeute fällt über Tage, erholt sich nach Pause",
     "Steigt der nötige Strom über Tage, obwohl Gold, Kobalt, pH und Temperatur stimmen, und ist nach einem Ruhetag alles "
     "wieder gut, kann gelöstes Gas oder Goldbelag auf den Anoden mitspielen. Anoden ansehen und den Verlauf notieren, bevor "
     "man Chemie zugibt."),
    ("Gold", "Kobalt: zwei Zahlen gehören zusammen",
     "Steigt der pH, wird meist weniger Kobalt eingebaut und die Schicht weicher. Nur Kobalt nachzudosieren überdeckt das. "
     "Bei falscher Härte erst pH messen, dann Kobalt analysieren, dann entscheiden."),
    ("Gold", "Blei macht Gold schlecht, schon in Spuren",
     "Kleine Mengen Blei stören die Abscheidung bei niedriger Stromdichte und machen das Gold dunkel. Quellen sind Bleilot, "
     "alte Rohre, Messingteile und unreine Säure. Bei dunklen, stromschwachen Bereichen Blei mit analysieren lassen."),
    ("Gold", "Goldspritzer außerhalb der Zone messen",
     "Mit dem XRF gezielt auch dort messen, wo kein Gold sein soll. 0,03 µm auf der großen Restfläche können mehr Gold "
     "verbrauchen als die Kontaktzone selbst. Das ist oft der schnellste Weg zum Sparen."),
    ("Gold", "Maske und Dichtung nach Metern tauschen",
     "Eine verschlissene Maske macht den Goldrand unscharf, bevor man sie undicht sieht. Randbreite über die gelaufenen "
     "Meter auftragen. Daraus ergibt sich der richtige Tauschzeitpunkt, statt auf den ersten Ausschuss zu warten."),
    ("Gold", "Anoden trocken lagern reicht nicht",
     "Platiniertes Titan verliert seine Schicht durch Kratzer, falsche Polung und Fluorid. Vor dem Einbau unter der Lupe "
     "ansehen. Graue, matte Stellen sind blankes Titan und leiten kaum noch."),
    ("Gold", "Farbe unter gleichem Licht vergleichen",
     "Goldfarbe wirkt unter Hallenlicht anders als im Büro. Grenzmuster in dunkler Schachtel aufheben und immer unter "
     "derselben Lampe vergleichen. Muster einmal im Jahr erneuern, weil auch sie sich verändern."),
    ("Gold", "Gold löst sich im Zinn",
     "Beim Löten geht Gold ins Lot über. Wird der Goldanteil in der Lötstelle zu hoch, wird sie spröde. Als grobe Grenze "
     "gelten 3 Gewichtsprozent. Soll eine vergoldete Zone gelötet werden, muss das Gold dort dünn sein. Mit dem Kunden "
     "klären."),
    ("Gold", "Goldfilter nicht wegwerfen",
     "Filterkerzen, Wischtücher, Handschuhe und Harze aus dem Goldbereich enthalten messbar Gold. Getrennt sammeln, "
     "beschriften und in die Scheideanstalt geben. Behälter mit cyanidhaltigem Material nie mit saurem Abfall mischen."),
    # ── Gold-Stripper ──
    ("Gold-Stripper", "Nickel als Warnzeichen im Stripper",
     "Steigt der Nickel- oder Kupfergehalt im Stripper, wird die Unterschicht angegriffen. Dann sind Zeit, Temperatur oder "
     "Strom zu hoch. Nickel und Gold gemeinsam analysieren, das Verhältnis sagt mehr als der Goldwert allein."),
    ("Gold-Stripper", "Strippzeit bei Tempoänderung",
     "Läuft das Band langsamer, bleibt es länger im Stripper und die Unterschicht leidet. Läuft es schneller, bleibt Gold "
     "stehen. Die Station muss in jede Rezeptänderung mit eingerechnet werden."),
    ("Gold-Stripper", "Zone vor und nach dem Strippen messen",
     "Mit dem XRF an derselben Stelle vor und nach dem Stripper messen. Die Differenz ist die Stripprate. Fällt sie, nähert "
     "sich die Lösung dem Wechsel. Zugleich sieht man, ob die Kontaktzone unbeabsichtigt Gold verliert."),
    ("Gold-Stripper", "Blausäure warnt nicht verlässlich",
     "Den Geruch nach Bittermandel können viele Menschen nicht wahrnehmen, er taugt nicht als Warnung. Es zählt nur das "
     "Gaswarngerät. Bei Alarm: sofort raus, andere warnen, Notruf, niemals allein zurückgehen."),
    ("Gold-Stripper", "Erste Hilfe ohne Selbstgefährdung",
     "Verletzte nur mit passendem Atemschutz bergen. Keine Mund-zu-Mund-Beatmung, benetzte Kleidung ausziehen, Haut mit viel "
     "Wasser spülen. Beim Notruf sofort Cyanid sagen, damit der Rettungsdienst das Gegenmittel mitbringt. Vorgehen mit dem "
     "Betriebsarzt festlegen."),
    ("Gold-Stripper", "pH-Messgerät überwacht die Gefahr",
     "Unterhalb von etwa pH 10 bis 11 geht Cyanid zunehmend als Blausäure in die Luft. Deshalb muss der Bereich stark "
     "alkalisch bleiben. Fällt der pH, ist das ein Alarm und keine normale Badkorrektur. Betriebsanweisung befolgen und "
     "Vorgesetzte holen."),
    ("Gold-Stripper", "Entgiftung nur nach festem Ablauf",
     "Bei der Entgiftung mit Chlorbleichlauge kann giftiges Chlorcyan entstehen, wenn der pH zu niedrig ist. Darum sind pH- "
     "Überwachung und richtige Reihenfolge Pflicht. Niemals von Hand abkürzen."),
    # ── Zinnaktivator ──
    ("Zinnaktivator", "Nickel nach Lagerung ist schwieriger",
     "Wurde vernickeltes Band zwischengelagert, ist die Oxidschicht dicker als im direkten Durchlauf. Für solches Band ein "
     "eigenes Rezept mit Biege- und Löttest festlegen, statt den normalen Aktivator stärker zu machen."),
    ("Zinnaktivator", "Test auf passives Nickel",
     "Lässt sich verzinntes Band beim Löten stellenweise gut benetzen und zieht sich das Lot wieder zurück, war das Nickel "
     "darunter passiv. Das Zinn sieht dabei völlig normal aus. Ursache also vor dem Zinnbad suchen."),
    ("Zinnaktivator", "Säuretropfen aus dem Goldbereich",
     "Der Zinnaktivator sitzt hinter der cyanidischen Station. Hier muss die Trennung durch Spülen, Spritzschutz und "
     "getrennte Absaugung und Abläufe jeden Tag stimmen. Ein verstopfter Ablauf reicht, damit sich beides mischt."),
    ("Zinnaktivator", "Rückstrom beim Umpumpen vermeiden",
     "Beim Ansetzen eines Aktivators hängt oft ein Schlauch in der Lösung. Fällt der Druck, kann er zurücksaugen. Freien "
     "Auslauf über dem Badspiegel lassen oder Rückflussverhinderer einbauen."),
    # ── Zinn ──
    ("Zinn", "Zinn in Gramm rechnen",
     "1 Amperestunde ergibt bei voller Ausbeute etwa 2,2 g Zinn. 1 µm auf 1 m² sind 7,3 g. Verbrauchen die Anoden deutlich "
     "mehr als das Band aufnimmt, geht Zinn über Ausschleppung und Schlamm verloren."),
    ("Zinn", "Gesamtzinn und Zinn(II) unterscheiden",
     "Eine Titration erfasst oft nur Zinn(II). Den Gesamtgehalt liefert zum Beispiel die AAS oder das XRF. Die Differenz ist "
     "Zinn(IV), also verlorenes Metall und künftiger Schlamm. Wächst sie, kommt irgendwo Luft hinein."),
    ("Zinn", "Luft kommt meist von der Pumpe",
     "Zieht die Pumpe des Zinnbads über Dichtung oder Wirbel Luft, oxidiert das Bad rund um die Uhr. Rücklauf unter dem "
     "Badspiegel enden lassen und nie frei hineinplätschern lassen. Das spart oft mehr Zinn als jedes Antioxidans."),
    ("Zinn", "Zinnanoden im Stillstand schwarz",
     "Ist Kupfer im Bad, scheidet es sich ohne Strom auf den Zinnanoden als dunkler Film ab. Schwarze Anoden am Montag sind "
     "also ein Hinweis auf Kupfer. Anoden reinigen, Bad analysieren und die Quelle suchen."),
    ("Zinn", "Stromloses Zinnbad greift Kupfer an",
     "Steht Band ohne Strom im Zinnbad, lösen sich an offenen Stellen Kupfer und Nickel. Diese Meter sind schlecht lötbar "
     "und das Bad nimmt Fremdmetall auf. Beim Stillstand Band herausfahren oder den vorgegebenen Haltestrom nutzen."),
    ("Zinn", "Mattzinn richtig messen",
     "Raues Mattzinn streut beim XRF von Punkt zu Punkt mehr als glattes Gold. Einzelwerte sagen wenig. Mindestens fünf "
     "Punkte pro Stelle mitteln und die Streuung mit aufschreiben."),
    ("Zinn", "Kohlenstoff im Zinn verrät Whisker- und Lötprobleme",
     "Viel eingebaute Organik macht Zinn härter, spannungsreicher und schlechter lötbar. Nach langer Badlaufzeit den "
     "Kohlenstoff der Schicht im Labor bestimmen lassen, nicht nur das Bad. Fragt den Lieferanten nach seinem Grenzwert."),
    ("Zinn", "Zinnpest oder nur Oxid?",
     "Grauer Zinnstaub nach kalter Lagerung wird gern Zinnpest genannt. Bei dünnen Schichten ist es fast immer Abrieb, Oxid "
     "oder Feuchte. Erst wischen und unter dem Mikroskop ansehen, dann die Lagerung prüfen."),
    ("Zinn", "Druck macht Whisker",
     "Whisker wachsen bevorzugt dort, wo Zinn unter Druck steht: Biegungen, Klemmstellen, Kratzer. Beim Prüfen nach Lagerung "
     "deshalb genau diese Stellen ansehen und nicht die glatte Fläche."),
    ("Zinn", "Steckkraft hängt an der freien Zinndicke",
     "Dickes weiches Zinn erhöht die Steckkraft, zu dünnes verschlechtert die Lötbarkeit. Klagt der Kunde über schwergängige "
     "Stecker, Zinndicke und Glanzgrad der letzten Chargen vergleichen, bevor man das Bad ändert."),
    ("Zinn", "Zinn wächst mit dem Nickel zusammen",
     "Auch auf Nickel bildet sich mit Zeit und Wärme eine Zwischenschicht, nur langsamer als auf Kupfer. Nach langer heißer "
     "Lagerung bleibt deshalb weniger lötbares Zinn übrig, als das XRF insgesamt anzeigt."),
    ("Zinn", "Tensidreste machen gelbes Zinn",
     "Verfärbt sich Zinn erst im Trockner oder beim Kunden im Ofen gelblich, sind es oft Badreste. Ein Muster zusätzlich in "
     "warmem VE-Wasser spülen, beide erwärmen und vergleichen. Bleibt das gespülte hell, ist es die Endspüle."),
    # ── Sicherheit ──
    ("Sicherheit", "Chlorbleichlauge und Säure ergeben Chlorgas",
     "Bleichlauge aus der Entgiftung, manche Sanitärreiniger und jede Säure müssen streng getrennt bleiben. Auch Lappen und "
     "Eimer nicht gemischt verwenden. Bei stechendem Geruch nicht nachsehen, sondern raus und Alarm geben."),
    ("Sicherheit", "Fluoride brauchen eigenes Gel",
     "Kontakt mit Flusssäure oder sauren Fluoriden tut anfangs oft kaum weh und zerstört trotzdem tiefes Gewebe. Sofort "
     "spülen, Calciumgluconat-Gel auftragen und zum Arzt, auch bei kleinen Flecken. Vorher klären, ob ein Produkt an der "
     "Linie Fluorid enthält."),
    ("Sicherheit", "Nickel nicht einatmen",
     "Lösliche Nickelsalze können beim Einatmen Krebs erzeugen. Sprühnebel über den Bädern und Staub beim Einwiegen sind "
     "deshalb das eigentliche Risiko. Absaugung an, beim Umgang mit Pulver passender Atemschutz, trockene Krusten feucht "
     "aufnehmen statt fegen."),
    ("Sicherheit", "Borsäure staubarm zugeben",
     "Borsäure gilt als fortpflanzungsgefährdend. Beim Zugeben Staub vermeiden, Handschuhe und Atemschutz nach "
     "Betriebsanweisung tragen. Schwangere dürfen solche Arbeiten nicht machen und sollten früh Bescheid geben."),
    ("Sicherheit", "Handschuh hat eine Durchbruchzeit",
     "Auch ein dichter Handschuh lässt Chemie nach einer bestimmten Zeit durch. Diese Zeit steht beim Hersteller für jede "
     "Chemikalie. Dünne Einweghandschuhe sind Spritzschutz: nach dem Spritzer sofort wechseln."),
    ("Sicherheit", "Feste Farbe für jeden Eimer",
     "Für Cyanid, Säure, Lauge und Edelmetall je eine feste Farbe für Eimer, Pumpe, Schlauch und Trichter. Farbcode als Bild "
     "an jede Station hängen. So passieren Verwechslungen auch nachts und bei neuen Kollegen nicht."),
    ("Sicherheit", "Erst freischalten, dann greifen",
     "Beim Reinigen von Kontaktrollen und Einfädeln reicht Strom aus am Bedienpult nicht. Gleichrichter und Antrieb gegen "
     "Wiedereinschalten sichern, am besten mit eigenem Schloss. Nur wer das Schloss angebracht hat, nimmt es ab."),
    ("Sicherheit", "Wasser im Schuh ist ein Notfall",
     "Läuft Säure oder Lauge in Stiefel oder Handschuh, brennt es oft erst spät. Sofort ausziehen und mindestens 10 Minuten "
     "spülen, dann Arzt oder Ersthelfer. Hosenbeine über den Stiefeln tragen, nicht darin."),
    ("Sicherheit", "Schnittgefahr am laufenden Band",
     "Dünnes Band schneidet wie ein Messer, besonders an Spaltkanten und am Coilanfang. Schnittschutzhandschuhe beim Umgang "
     "mit trockenem Band, aber niemals in der Nähe drehender Rollen, wo sie eingezogen werden können."),
    ("Sicherheit", "Umreifungsband unter Spannung",
     "Beim Öffnen springt das Coil auf. Seitlich stehen, Schutzbrille tragen, das äußere Bandende vorher sichern und erst "
     "dann schneiden. Schmale, hohe Coils zusätzlich gegen Kippen sichern."),
    # ── Qualität ──
    ("Qualität", "Messunsicherheit gehört zur Grenze",
     "Verlangt der Kunde mindestens 0,8 µm und streut das Messgerät ±0,03 µm, ist ein Messwert von 0,81 µm noch kein "
     "sicheres Gut. Interne Eingriffsgrenze festlegen, die diese Unsicherheit schon enthält."),
    ("Qualität", "Cpk in einem Satz",
     "Abstand vom Mittelwert zur nächsten Grenze geteilt durch drei Standardabweichungen. Mittel 1,0 µm, Grenze 0,8 µm, "
     "Standardabweichung 0,04 µm ergibt 1,67. Unter 1,33 lieber erst die Streuung senken, bevor man dicker beschichtet."),
    ("Qualität", "Eingreifen nach Regeln",
     "Sieben Werte hintereinander auf einer Seite des Mittelwerts oder sieben Werte, die stetig steigen, sind kein Zufall. "
     "Dann nach der Ursache suchen, auch wenn alles noch in der Toleranz liegt."),
    ("Qualität", "Muster von Anfang, Mitte und Ende",
     "Nur der Coilanfang sagt nichts über Drift im Lauf. Je ein Stück von Anfang, Mitte und Ende aufheben und mit "
     "Meterangabe beschriften. Bei einer Reklamation lässt sich der betroffene Bereich eng eingrenzen."),
    ("Qualität", "Zwei Leute messen dasselbe Teil",
     "Einmal im Quartal messen zwei Kollegen dieselben zehn Teile, ohne die Werte des anderen zu sehen. Weichen sie stärker "
     "ab als ein Zehntel der Toleranz, liegt das Problem beim Messen und nicht im Bad."),
    ("Qualität", "Fehlerstelle am Coil markieren",
     "Ein Fähnchen am Coilrand mit Meterzahl und Fehlerart spart dem Nächsten das Umspulen. Beim Kunden darf kein "
     "ungekennzeichneter Spleiß ankommen, wenn er im Stanz- oder Montageautomaten Schaden macht."),
    ("Qualität", "Reaktionsplan neben den Prüfplan",
     "Ein Prüfplan sagt, was gemessen wird. Der Reaktionsplan sagt, was bei einer Abweichung passiert: Band sperren ab "
     "letzter guter Messung, wen anrufen, was prüfen. Eine halbe Seite pro Station genügt."),
    # ── Grundmaterial ──
    ("Grundmaterial", "CuNi2Si verfälscht die Nickelmessung",
     "Im Grundmaterial stecken rund 2 % Nickel, die das XRF mitsieht. Deshalb unbeschichtetes Band derselben Legierung als "
     "Grundwert einmessen. Mit reinem Kupfer als Grundwert wird die Nickelschicht zu dick angezeigt."),
    ("Grundmaterial", "CuSn6 verfälscht die Zinnmessung",
     "CuSn6 enthält rund 6 % Zinn. Bei dünnen Zinnschichten wird dieses Signal leicht der Schicht zugerechnet. Je Legierung "
     "ein eigenes Messprogramm anlegen und beim Materialwechsel wirklich umschalten."),
    ("Grundmaterial", "Schwarzer Belag nach dem Beizen von CuNi2Si",
     "Die Beize löst Kupfer schneller als die feinen Nickelsilizid-Teilchen. Die bleiben als dunkler, wischbarer Belag "
     "zurück, und darauf haftet Nickel schlecht. Wischtest mit weißem Tuch machen. Länger beizen macht es oft schlimmer, "
     "eine passende Nachbehandlung hilft."),
    ("Grundmaterial", "Materialverwechslung schnell erkennen",
     "CuSn6 leitet Strom viel schlechter als CuNi2Si. Mit einem Wirbelstrom-Leitfähigkeitsmesser sind etwa 9 gegen rund 25 "
     "MS/m sofort zu unterscheiden, bei dünnem Band Mindestdicke des Geräts beachten. Das XRF sieht den Unterschied am Zinn."),
    ("Grundmaterial", "Rückwärts vom Fehler zum Coil",
     "Tritt ein Haftungsfehler nur bei einem Coil auf, zuerst Rohband desselben Coils unbeschichtet sichern. Ohne dieses "
     "Stück kann weder der Bandhersteller noch ein Labor die Ursache klären. Mindestens einen Meter trocken verpacken."),
    ("Grundmaterial", "Klebebandtest am Rohband",
     "Klaren Klebestreifen auf das rohe Band drücken, abziehen und auf weißes Papier kleben. Graue oder schwarze Spuren "
     "zeigen Walzabrieb, Oxid oder Staub, bevor das Material überhaupt in der Linie ist."),
    ("Grundmaterial", "Walzrichtung bei der Biegeprobe",
     "Parallel zur Walzrichtung gebogen reißt Band leichter als quer dazu. Biegeproben immer mit Angabe der Richtung "
     "dokumentieren. Sonst vergleicht man zwei Coils, die in Wahrheit gleich gut sind."),
    ("Grundmaterial", "Wärme löst Federkraft",
     "Phosphorbronze verliert bei dauerhaft über etwa 100 °C spürbar Federspannung, CuNi2Si hält mehr aus. Beim Trocknen "
     "kurze Zeiten einhalten und bei Stillstand Trockner abschalten, damit nicht einzelne Meter weich werden."),
    # ── Fehlersuche ──
    ("Fehlersuche", "Fünf Fragen vor der ersten Änderung",
     "Seit wann? Welche Artikel? Welche Bandseite und Position? Dauernd oder in Abständen? Was wurde vorher geändert? Wer "
     "diese fünf Antworten aufschreibt, findet die Station meistens, bevor die erste Chemie zugegeben wird."),
    ("Fehlersuche", "Fehler mit Stopp-Muster einfrieren",
     "Band anhalten, an jeder Station mit wasserfestem Stift markieren, wieder anfahren und die markierten Stücke "
     "nebeneinanderlegen. Man sieht genau, nach welcher Station der Fehler zum ersten Mal auftritt."),
    ("Fehlersuche", "Abplatzer von beiden Seiten ansehen",
     "Nicht nur das Band prüfen, sondern auch die Unterseite des abgelösten Stücks. Kupferfarben unten: Riss im "
     "Grundmaterial oder Oxid. Metallisch blank: oft fehlende Aktivierung. Dunkel: Belag aus der Vorbehandlung."),
    ("Fehlersuche", "Magnet trennt Nickel von Rest",
     "Ein abgelöstes Schichtstück mit dem Magneten prüfen. Wird es angezogen, ist Nickel dabei und die Trennung liegt unter "
     "oder im Nickel. Wird es nicht angezogen, hat sich nur Palladium, Gold oder Zinn gelöst. Dauert fünf Sekunden."),
    ("Fehlersuche", "Becherglas gegen Linie",
     "Frisches Bad vom Lieferanten im Becherglas mit eurem Band beschichten und daneben euer Bad mit demselben Band. Ist nur "
     "euer Bad schlecht, liegt es an der Chemie. Sind beide schlecht, liegt es an Band oder Vorbehandlung."),
    ("Fehlersuche", "Fleck wischen, spülen, erwärmen",
     "Geht der Fleck mit VE-Wasser weg, ist es Salz aus der Spüle. Geht er nur mit Alkohol weg, ist es Organik. Bleibt er, "
     "ist er in der Schicht oder darunter. Diese Reihenfolge klärt die meisten Fleckenfälle ohne Labor."),
    ("Fehlersuche", "Punkt mit oder ohne Kern",
     "Unter dem Mikroskop: Krater mit glattem Boden kommt von einer Gasblase, Krater mit Fremdkörper von Schmutz, Hügel von "
     "einem eingebauten Partikel. Erst danach entscheiden, ob Netzmittel oder Filter dran ist."),
    ("Fehlersuche", "Pause bringt Besserung?",
     "Ist der Fehler nach dem Wochenende weg und kommt nach Stunden wieder, hängt er am Betrieb: Temperatur, Gasblasen, "
     "Filterdruck. Ist er direkt am Montag da und verschwindet dann, hängt er am Stillstand: Bodensatz, Belag, abgekühltes "
     "Bad."),
    ("Fehlersuche", "Fehler wandert mit oder bleibt stehen",
     "Zwei Gleichrichter oder zwei Kontaktrollen tauschen. Wandert der Fehler mit, ist das Bauteil schuld. Bleibt er an der "
     "Zelle, liegt es an Bad, Anode oder Strömung. Ein Tausch ersetzt lange Diskussionen."),
    ("Fehlersuche", "Dünn an einer Stelle, dick an der anderen",
     "Stimmt der Mittelwert, ist die Strommenge richtig und nur die Verteilung falsch: Blende, Anode, Bandlage. Ist überall "
     "gleich viel zu wenig, fehlt Strom, Zeit oder Ausbeute. Diese Trennung zuerst machen."),
    ("Fehlersuche", "Haftung schlecht nur nach Tempowechsel",
     "Läuft das Band langsam, wächst die Zeit an der Luft. Läuft es schnell, fehlt Zeit in Reiniger und Aktivator. Beide "
     "Richtungen als Muster fahren, dann ist klar, welche Seite des Fensters zu eng ist."),
    ("Fehlersuche", "Rauigkeit mit Filterpapier beweisen",
     "Einen Liter Badprobe durch weißes Filterpapier laufen lassen und trocknen. Schwarze Körnchen sind meist Anodenschlamm "
     "oder Kohle, magnetische sind Eisen oder Nickel, weiße oft Borsäure oder Kalk. Papier mit Datum aufheben."),
    ("Fehlersuche", "Fehlermeldung vom Kunden übersetzen",
     "Der Kunde schreibt „Schicht löst sich“, gemeint ist vielleicht Abrieb oder ein Fleck. Vor der Suche immer Foto, Teile "
     "und Chargennummer anfordern und fragen, was vorher damit gemacht wurde: gestanzt, gebogen, gelötet, gelagert?"),
    ("Fehlersuche", "Wenn zwei Werte gleichzeitig weglaufen",
     "Sinken alle Konzentrationen im gleichen Verhältnis, ist Wasser ins Bad gekommen. Steigen alle, ist Wasser verdunstet. "
     "Fällt nur ein Wert, wird genau dieser Stoff verbraucht oder ausgefällt. Vor jeder Dosierung diesen Vergleich machen."),
    # ── Wartung ──
    ("Wartung", "Druckdifferenz statt Datum",
     "Filterkerzen nach dem Druckunterschied vor und hinter dem Filter wechseln, nicht stur nach Kalender. Steigt der Druck "
     "ungewöhnlich schnell, liefert jemand Partikel nach. Fällt er plötzlich, ist eine Kerze gerissen oder sitzt schief."),
    ("Wartung", "Umwälzung nachrechnen",
     "Badvolumen × gewünschte Umwälzungen pro Stunde ergibt die nötige Pumpenleistung. 1000 Liter bei 5 Umwälzungen sind "
     "5000 l/h. Die Zahl auf dem Typenschild gilt aber ohne Gegendruck, mit vollem Filter bleibt oft viel weniger."),
    ("Wartung", "Heizleistung prüfen",
     "1000 Liter um 10 Grad zu erwärmen braucht rund 12 kWh. Ein Heizer mit 12 kW schafft das also in etwa einer Stunde, mit "
     "Verlusten etwas länger. Dauert es doppelt so lange, sind Belag oder ein defekter Stab wahrscheinlich."),
    ("Wartung", "Pumpe klingt nach Kies",
     "Prasseln in der Pumpe ist Kavitation: verstopfter Saugkorb, zu heißes Bad, geschlossener Schieber oder zu niedriger "
     "Badstand. Dauert das an, frisst es das Laufrad an und bringt feine Partikel ins Bad."),
    ("Wartung", "Nach der Wartung ein Freigabelauf",
     "Nach Arbeiten an Rollen, Anoden oder Pumpen erst Vorlaufband fahren und Schichtdicke, Haftung und Aussehen prüfen. "
     "Freigabe mit Unterschrift und Uhrzeit. Viele Fehler entstehen in den ersten Metern nach einer gut gemeinten Reparatur."),
    ("Wartung", "Nie Fett dort, wo Band läuft",
     "Schmierfett von Lagern wandert über Rollen auf das Band. Sparsam schmieren, Überschuss abwischen und nach dem "
     "Schmieren einige Meter Vorlaufband fahren. Nur silikonfreie Fette zulassen."),
    ("Wartung", "Kontaktrollen nicht mit Schmirgel zerkratzen",
     "Tiefe Kratzer füllen sich mit Metall und drücken sich ins Band. Feines Vlies oder das freigegebene Mittel nehmen, "
     "längs zur Drehrichtung arbeiten und den Abrieb vollständig entfernen, bevor er ins Bad fällt."),
    ("Wartung", "Ersatz-pH-Elektrode ist auch gealtert",
     "Elektroden altern auch in der Schublade. Kaufdatum notieren, nass in der vorgeschriebenen Lösung lagern und nie in VE- "
     "Wasser. Vor dem Einbau kalibrieren, eine träge Elektrode gleich aussortieren."),
    ("Wartung", "Teile zählen vor und nach der Arbeit",
     "Schrauben, Muttern und Werkzeug vor Arbeiten über Bädern zählen und danach noch einmal. Eine Stahlmutter im Nickel "
     "löst sich über Wochen auf und kostet mehr als die zwei Minuten Zählen."),
    # ── Labor & Analytik ──
    ("Labor & Analytik", "pH 0,3 daneben ist doppelt so sauer",
     "Der pH ist logarithmisch: 0,3 Einheiten Unterschied bedeuten rund die doppelte Menge freier Säure, 1,0 das Zehnfache. "
     "Ein Messfehler von 0,2 ist im Nickel- oder Goldbad also nicht klein."),
    ("Labor & Analytik", "Hull-Zelle in A/dm² ablesen",
     "Bei der 267-ml-Zelle gilt ungefähr: Strom × (5,1 − 5,24 × log Abstand in cm von der starken Kante). Bei 1 A sind das "
     "bei 1 cm rund 5,1, bei 2 cm 3,5 und bei 5 cm 1,4 A/dm². So lässt sich der Fehlerbereich in echte Anlagenwerte "
     "übersetzen."),
    ("Labor & Analytik", "Hull-Blech biegen für die Spannung",
     "Das Blech am Ende mit hoher Stromdichte umbiegen. Splittert das Nickel dort, ist die Schicht spröde oder "
     "spannungsreich. Dieser Zusatzschritt dauert Sekunden und zeigt mehr als das Aussehen allein."),
    ("Labor & Analytik", "Hull-Zelle bei Bandbewegung",
     "Eine ruhende Hull-Zelle brennt viel früher an als das schnell angeströmte Band. Die Werte also nie direkt übertragen, "
     "sondern mit einem guten Referenzblech unter gleichen Bedingungen vergleichen. Badbewegung immer gleich einstellen."),
    ("Labor & Analytik", "Zusatz erst in der Hull-Zelle probieren",
     "Vor der Zugabe ins Bad die gleiche Menge in 267 ml testen. 1 ml/l entspricht 0,27 ml in der Zelle. Mit einer kleinen "
     "Spritze oder Pipette dosieren. Das Bad bekommt erst dann etwas, wenn das Blech besser wurde."),
    ("Labor & Analytik", "XRF: Messzeit vervierfachen halbiert die Streuung",
     "Statt 10 Sekunden einmal 40 Sekunden messen, und die zufällige Streuung sinkt etwa auf die Hälfte. Bei dünnem Gold "
     "lohnt das. Ein falscher Kalibrierstandard wird dadurch aber nicht richtig."),
    ("Labor & Analytik", "XRF-Standard passend zur Schicht",
     "Der Standard muss Dicke, Reihenfolge und Grundmaterial eurer Schicht ähneln. Ein Goldstandard auf Nickel prüft nicht, "
     "ob Gold auf Palladium auf Nickel stimmt. Nach jedem Röhren- oder Programmwechsel neu prüfen."),
    ("Labor & Analytik", "Analysenfehler vor Badkorrektur ausschließen",
     "Weicht ein Wert plötzlich stark ab, gleiche Probe noch einmal und eine alte Rückstellprobe mitmessen. Ist auch die "
     "alte Probe falsch, liegt es an Titrierlösung oder Gerät. Das verhindert die teuerste Sorte Badkorrektur."),
    ("Labor & Analytik", "Kristalle in der Probe verfälschen",
     "Kühlt eine Nickelprobe ab, kann Borsäure auskristallisieren. Bei 20 °C lösen sich nur rund 50 g/l in Wasser, warm "
     "deutlich mehr. Vor dem Titrieren wieder erwärmen und mischen, sonst misst man zu wenig Borsäure."),
    # ── Schicht & Team ──
    ("Schicht & Team", "Drei Sätze für die Übergabe",
     "Was läuft gerade nicht normal? Was habe ich verändert und warum? Worauf musst du in den nächsten zwei Stunden achten? "
     "Wer diese drei Sätze sagt und aufschreibt, vergisst kaum noch etwas Wichtiges."),
    ("Schicht & Team", "Zurück auf den alten Wert",
     "Zu jeder Änderung den alten Wert dazuschreiben. Bringt sie nach der vereinbarten Zeit nichts, wird sie zurückgestellt. "
     "Sonst stapeln sich über Wochen Änderungen, deren Grund keiner mehr kennt."),
    ("Schicht & Team", "Einspringer-Karte je Station",
     "Eine laminierte Karte mit fünf Punkten: Sollwerte, häufigster Fehler, erste Reaktion, Gefahren, Telefonnummer. Damit "
     "kann ein Kollege aushelfen, ohne raten zu müssen. BandG kann dabei die Tipps der Station liefern."),
    ("Schicht & Team", "Wer darf was ändern?",
     "Klar festlegen, welche Werte die Schicht selbst ändern darf und ab wann die Technik gefragt wird. Zum Beispiel Strom "
     "um 5 % ja, pH-Korrektur im Goldbad nein. Das schützt Bad und Mitarbeiter."),
    ("Schicht & Team", "Einmal im Monat die beste Panne",
     "Jede Schicht erzählt einen Fehler, den sie gefunden hat, und wie. Fünf Minuten reichen. Der Fall kommt mit Foto in den "
     "Fehlerkatalog, so lernt auch die Nachtschicht mit."),
    ("Schicht & Team", "Vier Augen bei teuren Zugaben",
     "Goldsalz, Palladium und große Säuremengen immer zu zweit: Einer rechnet, der andere prüft Behälter, Einheit und Komma. "
     "Ein verrutschtes Komma im Goldbad ist einer der teuersten Fehler an der Linie."),
    # ── Kosten & Sparen ──
    ("Kosten & Sparen", "1 Volt weniger spart echtes Geld",
     "Ein Gleichrichter mit 500 A spart pro Volt 0,5 kW. Bei 6000 Betriebsstunden sind das 3000 kWh im Jahr, je Zelle. "
     "Saubere Kontakte und richtiger Anodenabstand zahlen sich also direkt aus."),
    ("Kosten & Sparen", "Verdunstung kostet mehr als Wärmeverlust",
     "Ein Liter verdunstetes Wasser nimmt rund 0,65 kWh mit. Schwimmkugeln oder Abdeckungen auf warmen Bädern sparen deshalb "
     "viel, vor allem nachts. Vorher prüfen, dass Kugeln nicht ins Band oder in die Pumpe geraten."),
    ("Kosten & Sparen", "Goldverlust in der Spüle beziffern",
     "Beispiel: 20 ml Ausschleppung pro m² bei 8 g/l Gold sind 0,16 g Gold pro m². Bei 500 m² im Monat sind das 80 g. Mit "
     "euren Zahlen gerechnet ist sofort klar, ob sich bessere Abquetschrollen lohnen."),
    ("Kosten & Sparen", "Ausschuss an der teuersten Stelle vermeiden",
     "Ein Meter Ausschuss nach dem Nickel kostet wenig, nach dem Gold viel. Darum Haftung und Nickeldicke möglichst vor dem "
     "Edelmetall prüfen. Schlechtes Band darf kein Palladium oder Gold mehr sehen."),
    ("Kosten & Sparen", "Anfahrmeter zählen",
     "Vier Wochen lang notieren, wie viele Meter nach jedem Start bis zur ersten guten Messung laufen. Meist fallen ein oder "
     "zwei Artikel stark auf. Dort lohnt ein festes Startrezept am meisten."),
    ("Kosten & Sparen", "Badwechsel nach Kosten je Meter",
     "Ein Neuansatz wirkt teuer, verteilt sich aber auf viele Kilometer Band. Den Ausschuss der letzten Tage vor dem Wechsel "
     "dagegenrechnen. Oft wäre der Wechsel eine Woche früher billiger gewesen."),
]


def _gemischt(liste):
    """Reihum aus jeder Station ein Tipp – so kommt beim Blättern (Zeitung und BandG) jedes Mal ein anderes Thema."""
    gruppen = {}
    for t in liste:
        gruppen.setdefault(t[0], []).append(t)
    return [g[i] for i in range(max(map(len, gruppen.values()))) for g in gruppen.values() if i < len(g)]


GRUNDTIPPS = TIPPS
VERTIEFUNG = _gemischt(VERTIEFUNG)
TIPPS = VERTIEFUNG + GRUNDTIPPS      # neue zuerst, damit sie auch in BandG gleich drankommen
_START = 739974                      # 24.12.2026 (date.toordinal()): ab hier beginnt der Tipp des Tages mit den neuen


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
    tipp = TIPPS[(tag - _START) % len(TIPPS)]
    station = LINIE[tag % len(LINIE)]
    return tipp, station, PRUEFLISTE.get(station[0], []), TIPPS[(tag + 1 - _START) % len(TIPPS)]


# ──────────────────────────────────────────────────────────────────────
#  NEUES & AUSSERGEWÖHNLICHES – Techniken und Ideen, die es in der Galvanotechnik gibt
#  und die man bei uns prüfen könnte (Aziz 11.12.2026)
#  (Titel, Was ist das?, Was könnte es uns bringen?, Art: Praxis / Neu / Forschung)
#  Allgemeine Übersicht – vor einer Einführung immer mit Lieferanten und Technik klären.
# ──────────────────────────────────────────────────────────────────────
INNOVATIONEN = [
    ("Inline-Schichtdickenmessung am Band",
     "Röntgenfluoreszenz-Messköpfe (XRF), die direkt an der laufenden Linie die Schichtdicke messen – nicht nur am Muster.",
     "Zu dünn oder zu dick fällt sofort auf, nicht erst bei der Prüfung. Beim Gold spart das bares Geld.", "Praxis"),
    ("Automatische Dosierung nach Amperestunden",
     "Dosierpumpen, die Zusätze und Metall automatisch nach dem Ah-Zähler nachgeben.",
     "Gleichmäßigere Bäder, weniger Handarbeit, keine vergessene Nachdosierung über das Wochenende.", "Praxis"),
    ("Automatische Badanalyse (Autotitrator)",
     "Geräte, die Proben selbst ziehen und Metallgehalt, Säure oder pH in festen Abständen bestimmen.",
     "Mehr Messwerte pro Tag, Trends werden früher sichtbar, weniger Laborarbeit.", "Praxis"),
    ("Kamera-Prüfung der Oberfläche mit KI",
     "Kameras über dem Band nehmen jede Stelle auf, eine Software erkennt Flecken, Kratzer oder Pits automatisch.",
     "Fehler werden erkannt, während das Band läuft – mit Meterangabe auf dem Coil.", "Neu"),
    ("Puls- und Pulsumkehr-Abscheidung",
     "Der Strom wird in kurzen Pulsen oder mit kurzen Umpolungen gegeben statt als gleichmäßiger Gleichstrom.",
     "Kann Schichten dichter und gleichmäßiger machen und Edelmetall sparen – braucht passende Gleichrichter und Bäder.", "Neu"),
    ("Leitwertgesteuerte Spülen",
     "Ein Leitwert-Sensor in der Spüle öffnet das Frischwasser nur, wenn die Spüle es wirklich braucht.",
     "Spart Wasser und Abwasser und hält die Spülqualität trotzdem konstant.", "Praxis"),
    ("Goldrückgewinnung aus der Sparspüle",
     "Elektrolysezellen oder Ionentauscher holen gelöstes Gold aus der Standspüle direkt an der Linie zurück.",
     "Ausgeschlepptes Gold geht nicht verloren – oft rechnet sich das schnell.", "Praxis"),
    ("Verdunster für Nickel-Rückführung",
     "Ein Verdunster oder Vakuumverdampfer konzentriert das Spülwasser nach dem Nickel, das Konzentrat geht zurück ins Bad.",
     "Weniger Nickel im Abwasser, weniger Chemieverbrauch.", "Praxis"),
    ("Ultrafiltration für den Reiniger",
     "Membranen trennen Öl und Schmutz aus dem alkalischen Reiniger, die Reinigerlösung läuft zurück.",
     "Reiniger hält deutlich länger, gleichmäßigere Entfettung – weniger Haftungsprobleme.", "Praxis"),
    ("Cyanidfreie Gold-Stripper",
     "Einige Lieferanten bieten Stripper ohne Cyanid an.",
     "Weniger Gefahr für die Mitarbeiter und einfacheres Abwasser – ob es für unsere Teile passt, muss getestet werden.", "Neu"),
    ("Cyanidfreie Goldbäder",
     "Goldbäder auf Sulfit- oder anderer Basis ohne freies Cyanid gibt es für bestimmte Anwendungen.",
     "Mehr Sicherheit. Für Hartgold-Kontakte aber nicht immer geeignet – Lieferant fragen.", "Neu"),
    ("Silber statt Gold für Hochstrom",
     "In der E-Mobilität werden Hochstromkontakte oft versilbert statt vergoldet.",
     "Falls Kunden nach Hochstromkontakten fragen: Silber ist ein eigenes Thema mit eigener Linie oder Station.", "Neu"),
    ("Dispersionsschichten",
     "Feine Teilchen (z. B. Graphit oder Kunststoff) werden mit in die Metallschicht eingebaut.",
     "Gleitfähige, verschleißfeste Kontaktflächen – z. B. Silber-Graphit. Eher Spezialanwendung.", "Forschung"),
    ("Dünneres Gold dank besserer Zwischenschicht",
     "Mit Palladium-Nickel als Unterlage reicht bei vielen Kontakten ein sehr dünner Goldflash.",
     "Weniger Goldverbrauch bei gleichen Kontakteigenschaften – wird bei Steckverbindern oft genutzt.", "Praxis"),
    ("Laser für selektive Bereiche",
     "Laser können Masken entfernen oder Bereiche gezielt vorbereiten, damit nur dort beschichtet wird.",
     "Sehr genaue Goldflächen und weniger Edelmetall – teure Technik, für feine Steckverbinder interessant.", "Neu"),
    ("Bürsten- und Radgalvanik",
     "Statt Eintauchen wird die Lösung mit einem Rad oder einer Bürste nur auf einen schmalen Streifen gebracht.",
     "Sehr selektives Gold auf Kontaktstellen – spart Gold gegenüber Streifen- oder Tauchverfahren.", "Praxis"),
    ("Bandkantenregelung",
     "Sensoren erkennen die Bandkante, eine Regelung hält das Band automatisch in der Mitte.",
     "Gleichmäßiger Anodenabstand, weniger Brandstellen und Kantenfehler.", "Praxis"),
    ("Moderne Schaltnetzteil-Gleichrichter",
     "Neue Gleichrichter arbeiten mit höherem Wirkungsgrad und genauerer Stromregelung.",
     "Weniger Stromkosten und Abwärme, genauere Schichtdicken – lohnt sich oft beim Austausch alter Geräte.", "Praxis"),
    ("Energie-Monitoring je Zelle",
     "Strom, Spannung und Energieverbrauch jeder Zelle werden aufgezeichnet und angezeigt.",
     "Man sieht sofort, welche Zelle aus der Reihe fällt, und kann Energiekosten pro Coil berechnen.", "Praxis"),
    ("Wärmerückgewinnung",
     "Wärme aus Abluft, Spülwasser oder Gleichrichtern wird genutzt, um Bäder vorzuwärmen.",
     "Spart Heizenergie – vor allem bei vielen warmen Nickelzellen.", "Praxis"),
    ("Alarm aufs Handy",
     "Füllstand, Temperatur, pH oder Ausfall einer Pumpe lösen eine Nachricht aufs Handy oder an die Leitwarte aus.",
     "Probleme werden auch nachts und am Wochenende früh bemerkt.", "Praxis"),
    ("Vorausschauende Wartung",
     "Sensoren an Pumpen und Motoren messen Schwingungen und Temperatur und melden, wenn ein Lager bald ausfällt.",
     "Pumpenwechsel im geplanten Stillstand statt mitten in der Schicht.", "Neu"),
    ("Lötbarkeitsprüfung im eigenen Haus",
     "Mit einer Benetzungswaage lässt sich die Lötbarkeit von Zinn messbar prüfen.",
     "Schnelle Antwort bei Reklamationen, ohne auf ein externes Labor zu warten.", "Praxis"),
    ("Hull-Zellen-Archiv mit Fotos",
     "Jedes Hull-Zellen-Blech wird fotografiert und mit Datum und Badwerten abgelegt.",
     "Man sieht über Wochen, wie sich ein Bad verändert – auch neue Kollegen lernen schnell.", "Praxis"),
    ("QR-Codes an den Wannen",
     "An jeder Wanne ein QR-Code, der Betriebsanweisung, Sollwerte und Badhistorie auf dem Handy öffnet.",
     "Alle Infos direkt an der Station – passt gut zu unserem BandG-Tool.", "Praxis"),
    ("KI wertet das Schichtbuch aus",
     "Eine KI liest die Einträge im Schichtbuch und sucht Zusammenhänge: Welcher Fehler tritt nach welcher Änderung auf?",
     "Ursachen werden schneller gefunden. Mit Claude lässt sich so eine Auswertung selbst bauen.", "Neu"),
    ("Kurze Schulungsvideos",
     "Einminütige Handyvideos zu Handgriffen: Probenahme, Filterwechsel, Anodenkontrolle.",
     "Neue Mitarbeiter lernen schneller, und alle machen es gleich.", "Praxis"),
    ("Bluetooth-Messgeräte",
     "pH-, Leitwert- und Temperaturmessgeräte, die Werte direkt aufs Handy oder Tablet schicken.",
     "Keine Abschreibfehler mehr, Werte landen sofort im Schichtbuch.", "Praxis"),
    ("Automatischer Ölskimmer",
     "Skimmer oder Bandabscheider nehmen das Öl automatisch von der Reinigeroberfläche ab.",
     "Reiniger bleibt länger sauber, das Band nimmt beim Austritt kein Öl wieder mit.", "Praxis"),
    ("Abluftwäscher",
     "Die Abluft wird gewaschen, bevor sie nach draußen geht – Säure- und Ammoniakdämpfe werden gebunden.",
     "Bessere Luft an der Anlage und weniger Korrosion an Hallendach und Geräten.", "Praxis"),
    ("Anlaufschutz für Zinn",
     "Organische Nachtauchlösungen bilden einen hauchdünnen Schutzfilm auf dem Zinn.",
     "Weniger Verfärbung bei Lagerung und Transport – bessere Lötbarkeit beim Kunden.", "Praxis"),
    ("Inline-Reflow",
     "Das Zinn wird direkt an der Linie kurz aufgeschmolzen.",
     "Glänzendere, dichtere Zinnschicht und weniger Whisker-Risiko – nur wenn der Kunde es verlangt.", "Praxis"),
    ("Edelmetall-Bilanz per Software",
     "Ein Programm verbindet Dosierung, Ah-Zähler und Messwerte und rechnet täglich Gold und Palladium nach.",
     "Verluste werden sofort sichtbar statt erst bei der Inventur.", "Neu"),
    ("Graphen und Kohlenstoffschichten",
     "Forscher testen sehr dünne Kohlenstoffschichten als Korrosions- und Verschleißschutz für Kontakte.",
     "Noch Forschung – zeigt, wohin sich Kontaktbeschichtungen entwickeln könnten.", "Forschung"),
    ("Nickelfreie Sperrschichten",
     "Wegen Nickelallergie und Kosten werden Alternativen zu Nickel als Sperrschicht untersucht.",
     "Für uns aktuell kein Thema, aber gut zu wissen, falls Kunden danach fragen.", "Forschung"),
    ("Digitaler Zwilling der Linie",
     "Ein Computermodell der Anlage rechnet aus, wie sich Geschwindigkeit, Strom und Badwerte auf die Schicht auswirken.",
     "Neue Artikel können vorher am Rechner eingestellt werden – spart Einfahrzeit und Ausschuss.", "Neu"),
]


def tagesprogramm(tag: int):
    """Täglich wechselnde Inhalte (24 Tipps am Tag): Tipp des Tages, je zwei Tipps zu Fehlersuche, Grundmaterial, Wartung,
    Labor, Kosten, Team und Sicherheit (einer aus der Vertiefung, einer aus den Grundtipps), 9 weitere und zwei Neuheiten."""
    haupt = TIPPS[(tag - _START) % len(TIPPS)]

    def aus(station, quelle, versatz=0):
        liste = [t for t in quelle if t[0] == station and t != haupt]
        return liste[(tag + versatz) % len(liste)] if liste else None
    stationen = [n for n, _, a in LINIE if a] + ["Band & Strom", "Spülen"]
    weitere = []
    for i in range(len(stationen)):
        st = stationen[(tag * 3 + i * 5) % len(stationen)]
        t = aus(st, GRUNDTIPPS if i % 2 else VERTIEFUNG, versatz=i) if st != haupt[0] else None
        if t:
            weitere.append(t)
        if len(weitere) == 9:
            break
    aktiv = [x for x in LINIE if x[2]]
    neu = [INNOVATIONEN[(tag * 2) % len(INNOVATIONEN)], INNOVATIONEN[(tag * 2 + 1) % len(INNOVATIONEN)]]
    themen = {"fehler": "Fehlersuche", "material": "Grundmaterial", "wartung": "Wartung", "labor": "Labor & Analytik",
              "kosten": "Kosten & Sparen", "team": "Schicht & Team", "sicherheit": "Sicherheit"}
    programm = {k: aus(st, VERTIEFUNG) for k, st in themen.items()}
    programm["zweite"] = {k: aus(st, GRUNDTIPPS) for k, st in themen.items()}
    return {**programm, "haupt": haupt, "weitere": weitere, "neu": neu,
            "station": aktiv[tag % len(aktiv)], "pruef": PRUEFLISTE.get(aktiv[tag % len(aktiv)][0], [])}
