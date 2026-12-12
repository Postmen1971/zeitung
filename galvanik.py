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
    """Täglich wechselnde Inhalte: mehrere Tipps aus verschiedenen Stationen, Fehlersuche, Grundmaterial,
    Sicherheit, Wartung und zwei Neuheiten."""
    def aus(station, versatz=0):
        liste = [t for t in TIPPS if t[0] == station]
        return liste[(tag + versatz) % len(liste)] if liste else None
    haupt = TIPPS[tag % len(TIPPS)]
    besonders = {"Fehlersuche", "Grundmaterial", "Sicherheit", "Wartung", "Qualität"}
    stationen = [n for n, _, a in LINIE if a] + ["Band & Strom", "Spülen"]
    weitere = []
    for i in range(len(stationen)):
        st = stationen[(tag * 3 + i * 5) % len(stationen)]
        if st == haupt[0] or any(w[0] == st for w in weitere):
            continue
        t = aus(st, versatz=i)
        if t:
            weitere.append(t)
        if len(weitere) == 4:
            break
    aktiv = [x for x in LINIE if x[2]]
    neu = [INNOVATIONEN[(tag * 2) % len(INNOVATIONEN)], INNOVATIONEN[(tag * 2 + 1) % len(INNOVATIONEN)]]
    return {"haupt": haupt, "weitere": weitere, "fehler": aus("Fehlersuche"), "material": aus("Grundmaterial"),
            "sicherheit": aus("Sicherheit"), "wartung": aus("Wartung"), "neu": neu,
            "labor": aus("Labor & Analytik"), "kosten": aus("Kosten & Sparen"), "team": aus("Schicht & Team"),
            "station": aktiv[tag % len(aktiv)], "pruef": PRUEFLISTE.get(aktiv[tag % len(aktiv)][0], [])}
