# -*- coding: utf-8 -*-
"""
Tägliche Ideen für MORGEN-KNALLER (Aziz 08.12.2026):
- Prompt-Tipp des Tages (ChatGPT, Claude, Gemini & Co.)
- App-Idee des Tages – mit fertigem Prompt, mit dem man sie sich von einer KI bauen lässt
- TV-Tipp des Tages: neuer Look für den Fernseher (Launcher, weniger Werbung, Ordnung)
Eigene Einträge einfach unten ergänzen.
"""

# (Titel, Erklärung, Beispiel-Prompt)
PROMPT_TIPPS = [
    ("Sag, wer die KI sein soll",
     "Eine Rolle gibt der Antwort Richtung und Fachsprache. „Du bist …“ am Anfang wirkt bei ChatGPT, Claude und Gemini gleich gut.",
     "Du bist ein erfahrener Elektriker. Erkläre mir einfach, warum mein FI-Schalter manchmal auslöst und was ich selbst prüfen darf."),
    ("Ziel, Zielgruppe, Format",
     "Die drei wichtigsten Angaben: Was willst du erreichen, für wen ist es, und wie soll das Ergebnis aussehen (Liste, Tabelle, kurz)?",
     "Schreib eine Einladung zum Kindergeburtstag (8 Jahre) für die Eltern der Klasse, freundlich, höchstens 6 Sätze, mit Datum und Uhrzeit als Platzhalter."),
    ("Beispiele zeigen statt beschreiben",
     "Ein oder zwei Beispiele, wie es aussehen soll, bringen mehr als lange Erklärungen. Die KI übernimmt Stil und Aufbau.",
     "Formuliere meine Notizen in diesem Stil um: „Montag: Anlage läuft stabil, Nickel pH 4,1 – alles ok.“ Hier meine Notizen: …"),
    ("Erst fragen lassen",
     "Bei größeren Aufgaben die KI zuerst Rückfragen stellen lassen. So fehlt später nichts Wichtiges.",
     "Ich will eine kleine App für unsere Einkaufsliste bauen. Stell mir zuerst bis zu 5 Fragen, bevor du loslegst."),
    ("Schritt für Schritt denken lassen",
     "Bei Rechnungen und kniffligen Fragen hilft die Bitte, den Weg zu zeigen. Fehler fallen dann sofort auf.",
     "Rechne Schritt für Schritt: Lohnt sich ein Balkonkraftwerk mit 800 W bei 35 Cent pro kWh? Zeig jeden Rechenschritt."),
    ("Grenzen klar sagen",
     "Was die KI nicht tun soll, ist genauso wichtig: keine Fachwörter, nichts erfinden, höchstens 100 Wörter.",
     "Erkläre Gamma bei Beamern ohne Fachwörter, höchstens 80 Wörter, und sag ehrlich, wenn etwas umstritten ist."),
    ("Text und Daten mitgeben",
     "Je mehr echtes Material (Text, Tabelle, Foto), desto besser die Antwort. Einfach einfügen und sagen, was damit passieren soll.",
     "Hier ist meine Stromrechnung (Foto). Erkläre mir jede Zeile und sag mir, wo ich sparen kann."),
    ("Weiterfragen statt neu anfangen",
     "Die erste Antwort ist ein Entwurf. „Kürzer“, „freundlicher“, „als Tabelle“ – im selben Chat nachschärfen ist schneller als neu fragen.",
     "Gut, aber mach es halb so lang und schreib es so, dass es meine 8-jährige Tochter versteht."),
    ("Mehrere Varianten verlangen",
     "Drei Vorschläge nebeneinander zeigen, was möglich ist – dann den besten weiter ausbauen.",
     "Gib mir 3 ganz unterschiedliche Namen für mein Bastelprojekt (Briefkasten-Melder) mit je einem Satz, warum."),
    ("Die KI prüfen lassen",
     "Am Ende die eigene Antwort kritisch prüfen lassen: Fehler, fehlende Punkte, Risiken.",
     "Prüf deine letzte Antwort: Was könnte falsch sein, was fehlt, und was sollte ich lieber einen Fachmann fragen?"),
    ("Für Code: genau beschreiben, was passieren soll",
     "Beim Programmieren lieber das Verhalten beschreiben als Technik vorgeben: Was sieht man, was passiert beim Klick, auf welchem Gerät.",
     "Bau mir eine einfache Webseite fürs Handy: oben ein großer Knopf „Brief da?“, darunter die letzten 5 Meldungen mit Uhrzeit."),
    ("Fehlermeldung komplett einfügen",
     "Bei Problemen die ganze Fehlermeldung kopieren, nicht nacherzählen – und dazu sagen, was du vorher gemacht hast.",
     "Ich habe die App neu installiert und bekomme diese Meldung: „…“. Was bedeutet das und was soll ich als Erstes probieren?"),
    ("Projekte und Anweisungen speichern",
     "ChatGPT (eigene GPTs/Projekte), Claude (Projekte) und Gemini (Gems) merken sich feste Anweisungen. Einmal einrichten, immer nutzen.",
     "Lege fest: Antworte mir immer auf Deutsch, einfach erklärt, zuerst die kurze Antwort, dann die Details."),
    ("Sprachmodus nutzen",
     "Mit der Sprachfunktion kann man der KI unterwegs Aufgaben geben oder Ideen erzählen – sie fasst danach alles zusammen.",
     "Ich erzähl dir jetzt meine Idee für eine App, frag nach, wenn etwas unklar ist, und fasse sie am Ende in 5 Punkten zusammen."),
]

# (Titel, Idee, Prompt zum Bauen lassen)
APP_IDEEN = [
    ("Briefkasten-Melder",
     "Ein kleiner Sensor (z. B. ESP32 mit Reed- oder Lichtsensor) im Briefkasten meldet aufs Handy, wenn Post kam.",
     "Bau mir Schritt für Schritt einen Briefkasten-Melder mit einem ESP32 und einem Magnetkontakt, der über Home Assistant eine Handy-Nachricht schickt. Erkläre Material, Verkabelung und Code."),
    ("Familien-Einkaufsliste",
     "Eine gemeinsame Liste fürs Handy, in die alle eintragen können – mit Häkchen und Kategorien.",
     "Bau mir eine einfache Einkaufslisten-Web-App fürs Handy: Einträge hinzufügen, abhaken, nach Kategorien sortieren, ohne Anmeldung, alles in einer HTML-Datei."),
    ("Hausaufgaben-Timer",
     "Ein bunter Timer für Kinder: 20 Minuten lernen, 5 Minuten Pause, mit Sternen als Belohnung.",
     "Bau mir eine kindgerechte Timer-Web-App (Grundschule): 20 Minuten Lernen, 5 Minuten Pause, große Knöpfe, für jede Runde ein Stern."),
    ("Schicht-Rechner",
     "Eine kleine App, die aus Bandgeschwindigkeit und Strom die Schichtdicke schätzt – als Hilfe für die Schicht.",
     "Bau mir einen einfachen Rechner als Web-App: Eingaben Bandgeschwindigkeit (m/min), aktive Badlänge (m), Stromdichte (A/dm²), Stromausbeute (%); Ausgabe geschätzte Schichtdicke in µm für Nickel."),
    ("Stromzähler-Tagebuch",
     "Zählerstand eintragen, die App zeigt den Verbrauch pro Tag und Monat als Diagramm.",
     "Bau mir eine Web-App, in die ich meinen Zählerstand eintrage; sie zeigt den Verbrauch pro Tag und Monat als Balkendiagramm und speichert alles auf dem Handy."),
    ("Haushaltsplan mit Punkten",
     "Wer hat welche Aufgabe? Erledigte Aufgaben bringen Punkte – gut für Kinder.",
     "Bau mir eine Web-App für den Familien-Haushaltsplan: Aufgaben je Person, abhaken bringt Punkte, Wochenübersicht, einfach und bunt."),
    ("Rezept-Sammler",
     "Rezepte per Foto oder Text speichern, nach Zutaten suchen.",
     "Bau mir eine Rezept-App als Web-App: Rezept mit Titel, Zutaten, Schritten und Foto speichern, Suche nach Zutat, alles lokal auf dem Handy."),
    ("Wartungs-Erinnerung",
     "Für Auto, Heizung, Filter: Die App erinnert, wann wieder etwas fällig ist.",
     "Bau mir eine Web-App für Wartungs-Erinnerungen: Gerät, letzter Termin, Intervall in Tagen; die App zeigt rot, was fällig ist."),
    ("Vokabel-Karten",
     "Karteikarten für Deutsch–Türkisch oder Englisch, mit Wiederholung der schwierigen Karten.",
     "Bau mir eine Karteikarten-Web-App Deutsch–Türkisch: Karte umdrehen, gewusst/nicht gewusst, schwierige Karten kommen öfter."),
    ("Fernbedienung fürs Smart Home",
     "Eine eigene Start-Seite fürs Handy mit großen Knöpfen für Licht, Rollladen und Steckdosen.",
     "Bau mir eine Web-Seite mit großen Knöpfen, die über die Home-Assistant-API Licht, Rollladen und Steckdosen schalten. Erkläre, wo ich meinen Token eintrage."),
    ("Pflanzen-Gießplan",
     "Welche Pflanze braucht wann Wasser? Die App zeigt es jeden Morgen.",
     "Bau mir eine kleine Gießplan-Web-App: Pflanzen mit Gießintervall anlegen, jeden Tag sehen, was dran ist, abhaken."),
    ("Paket-Übersicht",
     "Alle Sendungsnummern an einem Ort, mit Link zur Verfolgung.",
     "Bau mir eine Web-App, in der ich Paketnummern mit Absender speichere; ein Klick öffnet die Verfolgung beim passenden Paketdienst."),
]

# (Titel, Text)
TV_TIPPS = [
    ("Eigener Launcher statt Werbe-Startseite",
     "Auf Google TV und Android TV lässt sich ein anderer Startbildschirm (Launcher) installieren, z. B. Projectivy Launcher oder FLauncher. "
     "Dann sieht man nur noch die eigenen Apps – ohne Werbebanner. Bei manchen Geräten muss der Launcher in den Einstellungen als Standard gewählt werden."),
    ("Apple-TV-Look für jedes Gerät",
     "Viele Launcher können große App-Kacheln mit Hintergrundbild zeigen – das wirkt ruhig wie bei Apple TV. Ein dunkles Hintergrundbild und nur 6–8 Apps in der ersten Reihe machen den Unterschied."),
    ("Empfehlungen ausschalten",
     "In den Google-TV-Einstellungen gibt es den „Nur-Apps-Modus“: Dann verschwinden Film-Empfehlungen und Werbung von der Startseite. "
     "Nachteil: Der Google Assistant kann weniger."),
    ("Fire TV aufräumen",
     "Beim Fire TV lassen sich in den Einstellungen unter „Präferenzen“ die automatisch startenden Videos und Werbe-Vorschauen abschalten. "
     "Das spart auch Datenvolumen und macht das Menü schneller."),
    ("Ordnung in den Apps",
     "Selten genutzte Apps deinstallieren oder deaktivieren und die wichtigsten an den Anfang schieben. Weniger Apps = schnelleres Gerät."),
    ("Werbung im ganzen Heimnetz filtern",
     "Ein Pi-hole auf einem Raspberry Pi filtert Werbe-Adressen für alle Geräte im Haus. Achtung: Manche Dienste (z. B. Update-Server) "
     "können dadurch blockiert werden – dann die Adresse in die Ausnahmeliste."),
    ("Bildschirmschoner mit eigenen Fotos",
     "Statt Werbung im Bildschirmschoner: Google Fotos oder ein eigenes Album als Hintergrund – auf vielen Geräten in den Einstellungen unter „Ambient-Modus“."),
    ("Schneller mit einer neuen Box",
     "Ältere Fernseher werden langsam. Ein günstiger Streaming-Stick oder eine Box (z. B. SHIELD, Google TV Streamer) macht ein altes Gerät wieder flott."),
    ("Fernbedienung besser belegen",
     "Viele Boxen erlauben, Tasten neu zu belegen (z. B. mit Button Mapper): eine Taste für die Lieblings-App, eine für den Launcher."),
    ("HDMI-CEC nutzen",
     "Mit HDMI-CEC schaltet die Box Fernseher und Soundbar gleich mit ein und aus – eine Fernbedienung reicht. In den Bild-/Toneinstellungen von Fernseher und Box einschalten."),
]


def heute(liste, tag: int, versatz: int = 0):
    """Eintrag des Tages aus `liste` (tag = date.toordinal())."""
    return liste[(tag + versatz) % len(liste)]
