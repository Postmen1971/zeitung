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
