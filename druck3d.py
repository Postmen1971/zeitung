# -*- coding: utf-8 -*-
"""
3D-Druck mit KI für MORGEN-KNALLER (Aziz 24.12.2026):
„viel mehr 3D-Druck-Projekte von 3D Builds, was mit KI alles hergestellt wurde, jeden Tag mehrere Projekte“

PROJEKTE  – echte Projekte von echten Leuten, jeweils mit Quelle. Nur Angaben, die in der Quelle stehen.
            (Titel, Beschreibung, Wer, Womit, Stand, Link)
            Stand: "Gedruckt" = laut Quelle wirklich gedruckt, "Entwurf" = nur am Bildschirm,
                   "Offen" = Quelle sagt nicht, ob gedruckt wurde
NACHBAU   – fertige Prompts zum Selbermachen (Titel, Erklärung, Prompt)
Neue Einträge einfach unten ergänzen.
"""

CB = "Claude 3D Builds"
CC = "Claude Code"
ZEHN = "https://www.jahanzaib.ai/blog/claude-3d-builds"

PROJEKTE = [
    # ── wirklich gedruckt ──
    ("Okarina in Football-Form", "Ein kleines Blasinstrument in Form eines Footballs, für die eigene Tochter entworfen und zu Hause gedruckt. Es soll sogar gut klingen.",
     "Mike Krieger (Anthropic)", CB, "Gedruckt", "https://x.com/mikeyk/status/2135098026037571710"),
    ("Pelikan auf dem Fahrrad", "Der bekannte KI-Scherztest als echte Figur: rund 16 cm groß und nach Filamentfarben aufgeteilt, passend für die zwei Düsen eines Bambu Lab X2D.",
     "markletree", CB, "Gedruckt", "https://x.com/markletree/status/2135099137729478805"),
    ("Schüchterner Oktopus für den Schreibtisch", "Ein kleines Tischspielzeug mit Elektronik im Inneren. Es war der erste eigene Druck mit eingebauter Elektronik.",
     "dfeinition", CB, "Gedruckt", "https://x.com/dfeinition/status/2135100077215461639"),
    ("Laptop-Ständer für drei Geräte", "Ein Halter für drei Geräte nebeneinander. Er steht fertig gedruckt auf dem Schreibtisch.",
     "0xaneri", CB, "Gedruckt", "https://x.com/0xaneri/status/2135104672897827060"),
    ("Handyhalter, der nur durch Schwerkraft hält", "Sechs verbundene Teile, keine einzige Schraube. Gedruckt aus PLA auf einem Bambu Lab H2S.",
     "vm3jp6u04", CB, "Gedruckt", "https://x.com/vm3jp6u04/status/2135301338250743840"),
    ("Handyhülle fürs iPhone 15", "Aus weichem TPU gedruckt. Ladebuchse, Tasten und Kamera-Ausschnitt passen laut Test.",
     "DraftID", CB, "Gedruckt", "https://draftid.com.au/claude-3d-builds-make-3d-models/"),
    ("Halter für den Sicherungskasten im Geländewagen", "Ein maßgeschneiderter 12-Volt-Halter für den Motorraum eines Land Cruisers, dazu Einsätze für die Werkzeugkiste. Entstanden aus Fotos und Maßen, ohne CAD-Erfahrung.",
     "Overland Travellers", "Claude", "Gedruckt", "https://www.youtube.com/watch?v=KPdi0zscJ1A"),
    ("Öltrichter zum Einschrauben", "Für einen Nissan Rogue gab es keinen passenden Trichter. Also Einfüllstutzen gemessen, von Claude konstruieren lassen und gedruckt.",
     "Dons Review", "Claude + SolidCraft", "Gedruckt", "https://www.youtube.com/watch?v=g08uLC8YAa0"),
    ("Kabelklemme für den Schreibtisch", "Eine kleine Klemme, die Kabel an der Tischkante festhält.",
     "Dons Review", "Claude", "Gedruckt", "https://www.youtube.com/watch?v=T48Eu3sj8_0"),
    ("Gehäuse für den Raspberry Pi 400", "Ein passendes Gehäuse von jemandem, der vorher noch nie mit CAD gearbeitet hat.",
     "Daniel Crosslink", "Claude", "Gedruckt", "https://www.youtube.com/watch?v=ezSMqUh2aXI"),
    ("Retro-Fernseher aus dem Drucker", "Ein Fernseher im alten Stil, gebaut mit Claude und einem 3D-Drucker.",
     "John Morkunas", "Claude", "Gedruckt", "https://www.youtube.com/watch?v=9spjFmLwlkA"),
    ("Rucksack-Einsatz für iPad und Kaffeemühle", "Der Einsatz schützt das iPad im Rucksack vor der Kaffeemühle.",
     "JeffsGizmos", CC, "Gedruckt", "https://www.youtube.com/watch?v=1Gm2xxaxk2Y"),
    ("Turm für vier Mini-KI-Rechner", "Ein Gestell, in dem vier NVIDIA DGX Spark übereinander stehen.",
     "ABV (YouTube)", CC, "Gedruckt", "https://www.youtube.com/watch?v=mbMIlkylFbI"),
    ("Stopfen für ein Loch im Gehweg", "Im Gehweg nahe am Haus war ein 15-cm-Loch. Version 1 kam von ChatGPT und hielt etwa ein Jahr. Version 2 von Claude Code ist flacher, aus PCTG und wurde vorher am Rechner auf Belastung geprüft.",
     "Paul (Blog)", "ChatGPT, dann " + CC, "Gedruckt", "https://www.paulsprogrammingnotes.com/2026/11/designing-3d-printed-part-openscad-llm.html"),
    ("Taschenhaken als Ersatzteil fürs Regal", "Aus PETG in rund 30 Minuten auf einem Bambu Lab A1 mini. Die Schraube passte erst nach dem Aufbohren, denn liegend gedruckte Löcher werden enger.",
     "Classmethod (Japan)", CC, "Gedruckt", "https://dev.classmethod.jp/en/articles/summer-project-2026-claude-code-openscad-3dprint/"),
    ("Testplatte für Lochgrößen", "Löcher von 4,6 bis 5,2 mm in 0,1er-Schritten mit eingravierter Größe. So sieht man, wie genau der eigene Drucker arbeitet: Stehende Löcher wurden etwa 0,2 mm kleiner.",
     "Classmethod (Japan)", CC, "Gedruckt", "https://dev.classmethod.jp/en/articles/summer-project-2026-claude-code-openscad-3dprint/"),
    ("Kartenhalter fürs Brettspiel Power Grid", "Eine Rampe aus drei Teilen, die mit kleinen eingeklebten Magneten zusammenhält. Lehre daraus: vor dem Kleben die Magnet-Richtung prüfen.",
     "Roshan George", CC, "Gedruckt", "https://wiki.roshangeorge.dev/w/Blog/2026-01-11/Modeling_With_Claude"),
    ("Gehäuse für einen Luftqualitäts-Sensor", "ESP32-C6 und Sensor SEN66 in zwei Kammern, der Deckel rastet ohne Schrauben ein. Größe 119 × 40 × 32 mm, nach drei Drucken fertig.",
     "Dominic Böttger", CC, "Gedruckt", "https://dominic-boettger.com/blog/3d-printed-case-with-claude-code-openscad/"),
    ("Neue Stuhlfüße", "Acht Ersatzfüße nach Maßen vom Messschieber, zwei davon höher. Der erste war 1 mm zu locker: eine Zahl geändert, neu gedruckt, passt.",
     "Marius", CC, "Gedruckt", "https://www.marius.digital/claude-code-3d-printing-openscad/"),
    ("Halter für den Schuhlöffel", "Hängt seitlich am Schrank und hat gleich beim ersten Druck gepasst.",
     "Marius", CC, "Gedruckt", "https://www.marius.digital/claude-code-3d-printing-openscad/"),
    ("Stütze für eine durchhängende Grafikkarte", "Vom Problem bis zum eingebauten Teil in 94 Minuten, Material für 43 US-Cent. Gedruckt auf einem Bambu Lab P1S.",
     "BDK Studios", "Claude", "Gedruckt", "https://www.bdkstudios.com/blog/3d-printing-ai-server-parts"),
    ("Rucksack-Clip: drei KIs im Vergleich", "Claude, ChatGPT und Gemini sollten denselben Clip für einen Trinkschlauch bauen. Die Clips von Claude und ChatGPT funktionierten, der von Gemini passte wegen falscher Maße nicht richtig.",
     "MakeUseOf", "Claude, ChatGPT, Gemini", "Gedruckt", "https://www.makeuseof.com/claude-chatgpt-gemini-design-part-3d-printed/"),
    ("Arduino-Gehäuse mit Deckel", "Boden und Deckel für einen Arduino Uno R4. Der Arduino saß gut, nur der Ausschnitt für die Strombuchse lag falsch. Fazit des Bastlers: eine 80-Prozent-Lösung.",
     "mbparks", "ChatGPT", "Gedruckt", "https://gearsofresistance.substack.com/p/genai-to-create-3d-printable-objects"),
    ("Trinkglas in Flamingo-Form", "Forscher vom MIT lassen KI-Entwürfe vorher auf Schwachstellen prüfen, damit sie im Alltag halten. Das Glas steht auf einem Vogelbein als Fuß.",
     "MIT CSAIL", "PhysiOpt", "Gedruckt", "https://news.mit.edu/2026/mixing-ai-with-physics-to-create-personal-items-0225"),

    # ── Entwürfe und Projekte ohne Angabe zum Druck ──
    ("Laufendes Einhorn mit Flügeln", "Schiebt man das Spielzeug an, traben die Beine und die Flügel schlagen. Alles über sichtbare Zahnräder, ganz ohne Motor.",
     "Anthropic", CB, "Offen", "https://claude.com/resources/articles/claude-3d-builds"),
    ("Wandgehäuse für eine LED-Anzeige", "Die Anzeige zeigt Uhrzeit, Wetter und den nächsten Zug.",
     "Anthropic", CB, "Offen", "https://claude.com/resources/articles/claude-3d-builds"),
    ("Schachspiel, versteckt in einem Buch", "Außen die Odyssee, innen ein Schachspiel. Die Springer sehen aus wie Trojanische Pferde.",
     "0xaneri", CB, "Entwurf", "https://x.com/0xaneri/status/2135132775699333357"),
    ("Retro-Fernseher, der das Handy lädt", "Ein MagSafe-Ständer im Look eines alten Fernsehers.",
     "Shpigford", CB, "Offen", "https://x.com/Shpigford/status/2135135460846432659"),
    ("Raumstation für den Schreibtisch", "15 cm breit, braucht etwa 183 g PLA und ist für einen Bambu Lab vorbereitet.",
     "MinLiBuilds", CB, "Offen", "https://x.com/MinLiBuilds/status/2135245950578774310"),
    ("Bratwurst auf dem Sockel", "Ein Denkmal für die Bratwurst. Rund 34 g PLA, eingerichtet für den Bambu Lab A1 mini.",
     "razvancostache", CB, "Offen", "https://x.com/razvancostache/status/2135132309183705125"),
    ("Eiffelturm in sechs Teilen", "30 cm hoch. Es reichten ein Satz und zwei Rückfragen von Claude.",
     "YouTube-Video", CB, "Entwurf", "https://www.youtube.com/watch?v=JRzpiR6dbw4"),
    ("Blumentopf als Rakete", "Ein Übertopf in Raketenform.",
     "cybrgalaxy", CB, "Offen", "https://x.com/cybrgalaxy/status/2135193509758120045"),
    ("Wandhalter fürs Snowboard", "Das Board hängt sicher an der Wand, statt im Weg zu stehen.",
     "valenmorales42", CB, "Offen", "https://x.com/valenmorales42/status/2135179747487301691"),
    ("MagSafe-Adapter fürs Tesla Model 3", "Ein magnetischer Handyhalter, passend fürs Auto.",
     "cutmail", CB, "Entwurf", "https://x.com/cutmail/status/2135179105331237001"),
    ("Sortierkasten für Sprühdosen", "Mit Trennwänden, damit jede Dose ihren Platz hat.",
     "mizuki66forxbox", CB, "Offen", "https://x.com/mizuki66forxbox/status/2135129259148804499"),
    ("Stifthalter aus vier Bildern", "Vier KI-Bilder von verschiedenen Seiten genügten als Vorlage für das 3D-Modell.",
     "ausinfoyamada", CB, "Offen", "https://x.com/ausinfoyamada/status/2135253348135981389"),
    ("Kleiderbügel mit Belastungstest", "Der Bügel wurde schon am Bildschirm auf Belastung geprüft.",
     "infoNumber333", CB, "Offen", "https://x.com/infoNumber333/status/2135200782115061993"),
    ("Ständer für eine Kamera-Fernbedienung", "Passend für die Fernbedienung der Insta360 Luna Ultra.",
     "24shi_web", CB, "Offen", "https://x.com/24shi_web/status/2135235606842372245"),
    ("Drohne auf Zuruf", "Die Bitte an die KI lautete schlicht: eine Drohne. Bisher gibt es sie nur als Modell.",
     "gota_bara", CB, "Entwurf", "https://x.com/gota_bara/status/2135292004271579473"),
    ("Maschine, die Fladenbrot macht", "Ein simulierter Prototyp für indisches Roti. Der Macher nennt 20 Minuten Arbeit und 2.800 Rupien.",
     "AnshMehraaa", CB, "Entwurf", "https://x.com/AnshMehraaa/status/2135243192245301676"),
    ("Spielautomat aus Papier", "Kein Drucker nötig: Heraus kommt ein Bastelbogen als PDF zum Ausschneiden.",
     "SourceK_mnst", CB, "Entwurf", "https://x.com/SourceK_mnst/status/2135303570698514775"),
    ("Haus nach echten Bauplänen", "Aus echten Bauplänen aus dem Familienbetrieb wurde ein 3D-Modell zum Ansehen.",
     "dfeinition", CB, "Entwurf", "https://x.com/dfeinition/status/2135098550564348191"),
    ("Kopfhörer-Halter ohne Schrauben", "Klemmt an der 25-mm-Tischplatte. Bei 2 kg Last biegt er sich in der Simulation nur gut 1 mm.",
     "Jahanzaib Ahmed", CB, "Entwurf", ZEHN),
    ("Kugelbahn ohne Ende", "Eine Kurbel hebt die Murmeln über eine Schnecke nach oben, dann rollen sie wieder herunter. Noch nicht fertig: Oben klemmten die Murmeln.",
     "Jahanzaib Ahmed", CB, "Entwurf", ZEHN),
    ("Fliegender Reiher zum Kurbeln", "Eine Kurbel bewegt beide Flügel, dazu hebt und senkt sich der Körper. Zahnräder und Nocken sind offen zu sehen.",
     "Jahanzaib Ahmed", CB, "Entwurf", ZEHN),
    ("Sonne, Erde und Mond zum Kurbeln", "Ein Tischmodell mit offenem Getriebe. Der Mond kreist rund 12,4-mal um die Erde, während sie einmal um die Sonne läuft.",
     "Jahanzaib Ahmed", CB, "Entwurf", ZEHN),
    ("Lampe mit Blätter-Schatten", "Der Schirm mit 57 Blatt-Ausschnitten wirft ein Muster an die Wand. Nur ein Konzept: Vier Sicherheitspunkte sind offen, also nicht anschließen.",
     "Jahanzaib Ahmed", CB, "Entwurf", ZEHN),
    ("Raspberry-Pi-5-Gehäuse zum Einrasten", "Ohne Schrauben, mit Lüftung und Platz für den Kühler. Die Maße stimmen mit der offiziellen Zeichnung überein.",
     "Jahanzaib Ahmed", CB, "Entwurf", ZEHN),
    ("Roboterarm für den Tisch", "Fünf Gelenke, Greifer mit zwei Fingern, etwa 35 cm Reichweite: 22 Druckteile und 7 Servos. Schafft geschätzt rund 50 g.",
     "Jahanzaib Ahmed", CB, "Entwurf", ZEHN),
    ("Katzenburg aus Karton", "Zwei Türme, Tür, Fenster und ein Dach zum Liegen für eine 5-kg-Katze. Alles wird nur gesteckt, die Schablonen kommen als PDF.",
     "Jahanzaib Ahmed", CB, "Entwurf", ZEHN),
    ("Batterie-Box für das Gridfinity-System", "Platz für 8 AA-Batterien. Claude warnte vorher selbst, dass die Wände nur 1 mm dünn würden, und schlug eine größere Box vor.",
     "WitWireAI", CC, "Offen", "https://www.youtube.com/watch?v=UuHGSp7N8ts"),
    ("Kopfhörer-Ständer, nur per Sprache beschrieben", "Laut erzählt, wie er aussehen soll, und Claude hat ihn konstruiert.",
     "Ai Buildouts", "Claude + SolidCraft", "Offen", "https://www.youtube.com/watch?v=2XmlUIFicw0"),
    ("Ersatz für den abgebrochenen Wandhaken", "Ein Foto und ein paar Maße vom kaputten Haken reichten als Vorlage.",
     "WestPoint", CC, "Offen", "https://www.youtube.com/watch?v=KMIO5pD5hWo"),
    ("Drucker wird zum Folienschneider", "Ein Programm macht aus einem Bambu-Lab-Drucker mit Schleppmesser einen Schneideplotter für Vinylfolie. Gratis auf GitHub.",
     "seizu", CC, "Offen", "https://github.com/seizu/seizuCutter"),
    ("Roboterarm auf Schienen", "Er fährt an der Werkbank entlang und reicht den Schraubendreher.",
     "Erratus", "Claude", "Offen", "https://www.youtube.com/watch?v=9yUfmRQe-Xg"),
]

# Bild oder Video von der Seite der Macher (Titel -> Adresse). Ohne Eintrag: YouTube-Vorschaubild oder Titelbild der Seite.
BILDER = {
    "Handyhülle fürs iPhone 15":
        "https://draftid.com.au/wp-content/uploads/2026/12/maxresdefault-5.jpg",
    "Stopfen für ein Loch im Gehweg":
        "https://www.paulsprogrammingnotes.com/generated/assets/images/sidewalk-plug-installed-800-0714589a0.jpg",
    "Taschenhaken als Ersatzteil fürs Regal":
        "https://devio2024-media.developers.io/image/upload/c_limit,w_1000,f_auto,q_auto/v1786435601/2026/08/11/tcl1jwddu9jpfk9dsozo.jpg",
    "Testplatte für Lochgrößen":
        "https://devio2024-media.developers.io/image/upload/c_limit,w_1000,f_auto,q_auto/v1786435590/2026/08/11/b2uf2xy5q8q8phc6g2yf.jpg",
    "Kartenhalter fürs Brettspiel Power Grid":
        "https://wiki.roshangeorge.dev/w/images/thumb/9/9a/3d_print_of_a_Power_Grid_Power_Plant_Card_Display.png/300px-3d_print_of_a_Power_Grid_Power_Plant_Card_Display.png",
    "Gehäuse für einen Luftqualitäts-Sensor":
        "https://dominic-boettger.com/_astro/claude-code-3d-final-open.OrTIuapA_Z2qD8Yg.webp",
    "Neue Stuhlfüße":
        "https://www.marius.digital/_astro/chair-shoes-on-legs.-MQRTsfJ_Z26jKEE.webp",
    "Halter für den Schuhlöffel":
        "https://www.marius.digital/_astro/shoe-horn-holder-mounted.CFcUSeNZ_Z2sL8z3.webp",
    "Rucksack-Clip: drei KIs im Vergleich":
        "https://static0.makeuseofimages.com/wordpress/wp-content/uploads/wm/2026/10/3d-printed-replacement-parts-on-printer-buildplate.JPG",
    "Wandgehäuse für eine LED-Anzeige":
        "https://assets.claude.com/5f8e43799282d455ccef48b076d757967e30734d.png",
    "Laufendes Einhorn mit Flügeln":
        "https://assets.claude.com/1c470a6abee452f8d39790ae297e46a03d5d1f11.mp4",
    "Kopfhörer-Halter ohne Schrauben":
        "https://cdn.sanity.io/images/qajb7q5q/production/4d43bda9eaffea0465606f6d62f6f2b35424a8a3-1120x628.png?w=1000&q=75&auto=format&fit=max",
    "Kugelbahn ohne Ende":
        "https://cdn.sanity.io/images/qajb7q5q/production/74b13f5601ffc2e34f6605cbd63d7d1252f1ecbb-1120x647.png?w=1000&q=75&auto=format&fit=max",
    "Fliegender Reiher zum Kurbeln":
        "https://cdn.sanity.io/images/qajb7q5q/production/f2a35ca4df64ab1864baac7a7bd39bbb5523aed2-1344x699.png?w=1000&q=75&auto=format&fit=max",
    "Sonne, Erde und Mond zum Kurbeln":
        "https://cdn.sanity.io/images/qajb7q5q/production/2bca49ee5ebb01fa9a883c0d6d20177c4e4a5317-1000x638.png?w=1000&q=75&auto=format&fit=max",
    "Lampe mit Blätter-Schatten":
        "https://cdn.sanity.io/images/qajb7q5q/production/146db29d60a7fdd8cb9796a000ecf48c08554291-1080x647.png?w=1000&q=75&auto=format&fit=max",
    "Raspberry-Pi-5-Gehäuse zum Einrasten":
        "https://cdn.sanity.io/images/qajb7q5q/production/c37a86bffe008a068ba2f33655ea3d2f64c897be-1040x584.png?w=1000&q=75&auto=format&fit=max",
    "Roboterarm für den Tisch":
        "https://cdn.sanity.io/images/qajb7q5q/production/3803c605af075e641eca6696aa2b48346eecdc3f-960x647.png?w=1000&q=75&auto=format&fit=max",
    "Katzenburg aus Karton":
        "https://cdn.sanity.io/images/qajb7q5q/production/1cca1e877e076aabd841dca2af30a9774f571360-1020x647.png?w=1000&q=75&auto=format&fit=max",
}

# Allgemeine Prompts, selbst geschrieben – Maße in eckigen Klammern vor dem Abschicken eintragen
NACHBAU = [
    ("Ersatzteil statt Neukauf", "Foto und Maße vom kaputten Teil reichen als Start. Erst ein Teststück drucken, dann das ganze Teil.",
     "Ich lade ein Foto von einem abgebrochenen Teil hoch. Maße: [Länge × Breite × Höhe in mm]. Konstruiere ein stabileres Ersatzteil für den 3D-Druck in PETG, 0,4-mm-Düse, möglichst ohne Stützen. Frag mich zuerst nach allen Maßen, die noch fehlen."),
    ("Gehäuse für ESP32-Sensor", "Für deine Smart-Home-Basteleien: Platine rein, Deckel drauf, fertig.",
     "Entwirf ein Gehäuse für einen ESP32 [genaues Modell] mit Temperatursensor. Deckel zum Einrasten, Öffnung für USB-C, Lüftungsschlitze am Sensor, zwei Löcher für die Wandmontage. PLA, ohne Stützen druckbar. Nenne mir die Maße, die ich vorher nachmessen soll."),
    ("Beamer-Halterung", "Passend zu deinem Gerät, mit Neigung.",
     "Entwirf eine Halterung für einen Beamer, [Breite × Tiefe × Höhe in mm], Gewicht [kg], mit verstellbarer Neigung von 0 bis 15 Grad. Lüftung und Anschlüsse müssen frei bleiben. Material PETG. Prüfe die Belastung mit doppeltem Gewicht."),
    ("Halter für CREAMi-Becher", "Stapelt die Becher im Gefrierfach und spart Platz.",
     "Entwirf ein stapelbares Gestell für [Anzahl] Becher mit [Durchmesser] mm Durchmesser und [Höhe] mm Höhe fürs Gefrierfach. Fachgröße [B × T × H]. PETG, weil es Kälte besser verträgt als PLA. Teile müssen auf ein Druckbett von 220 × 220 mm passen."),
    ("Kabelhalter für den Schreibtisch", "Ein guter erster Druck: klein, schnell, nützlich.",
     "Entwirf eine Klemme für eine [Dicke] mm dicke Tischplatte mit Platz für vier Kabel von 4 bis 7 mm. Ohne Schrauben, ohne Kleber, ohne Stützen druckbar in PLA."),
    ("Namensschild mit Licht", "Schönes Geschenk für Kinder oder die Werkstatt.",
     "Entwirf ein Namensschild mit dem Text [Name], 200 mm breit, vorne dünn genug, dass LED-Licht durchscheint, hinten ein Kanal für einen 10 mm breiten 5-Volt-LED-Streifen und ein Kabelausgang. Rückwand zum Einclipsen."),
    ("Fernbedienungs-Station", "Alle Fernbedienungen an einem Platz.",
     "Entwirf einen Ständer für drei Fernbedienungen mit den Maßen [B × T in mm je Stück], schwer genug, dass er nicht kippt, mit abgerundeten Kanten. PLA, ohne Stützen."),
    ("Schubladen-Ordnung nach Maß", "Einsätze, die genau in deine Schublade passen.",
     "Meine Schublade ist innen [B × T × H in mm]. Entwirf herausnehmbare Einsätze für Schrauben, Batterien und Werkzeug, einzeln druckbar auf 220 × 220 mm, mit 0,5 mm Spiel. Zeig mir zuerst einen Aufteilungsplan."),
    ("Zahnrad-Spielzeug zum Kurbeln", "Zeigt Kindern, wie Technik funktioniert.",
     "Entwirf ein handgekurbeltes Tier, das sich beim Drehen bewegt. Sichtbare Zahnräder, kein Motor, höchstens 200 mm hoch, keine Teile, die Kinder verschlucken können. PLA. Prüfe, dass sich nichts verklemmt."),
    ("Schlüsselbrett mit Ablage", "Für den Flur, mit Platz für Handy und Post.",
     "Entwirf ein Schlüsselbrett mit fünf Haken und einer Ablage für Handy und Briefe, 220 mm breit, für zwei Schrauben mit 4 mm. Jeder Haken soll 1 kg tragen. PETG. Prüfe die Belastung."),
]


def _auswahl(liste, start: int, anzahl: int):
    return [liste[(start + i) % len(liste)] for i in range(min(anzahl, len(liste)))]


def ist_x(p) -> bool:
    """Beitrag auf X – dort zeigt die Zeitung den Originalbeitrag samt Bild."""
    return p[5].startswith("https://x.com/")


def tagesprogramm(tag_nr: int, gedruckt: int = 4, andere: int = 2, beitraege: int = 2) -> dict:
    """Jeden Tag andere Projekte: wirklich gedruckte, Entwürfe und Beiträge von X. Alle kommen dran, bevor sich etwas wiederholt."""
    a = [p for p in PROJEKTE if not ist_x(p) and p[4] == "Gedruckt"]
    b = [p for p in PROJEKTE if not ist_x(p) and p[4] != "Gedruckt"]
    x = [p for p in PROJEKTE if ist_x(p)]
    return {"projekte": _auswahl(a, tag_nr * gedruckt, gedruckt) + _auswahl(b, tag_nr * andere, andere),
            "x": _auswahl(x, tag_nr * beitraege, beitraege), "nachbau": NACHBAU[tag_nr % len(NACHBAU)]}
