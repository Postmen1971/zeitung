# -*- coding: utf-8 -*-
"""
Bereich „Lifestyle“ unter Gesundheit (Aziz 24.12.2026): Haarausfall, Sexualität und Magen –
jeden Tag etwas aus Gentherapie und Medizin.

WISSEN:  geprüfte Beiträge, jeden Tag ein anderer pro Thema (Stand jeweils im Text).
STUDIEN: Suchanfragen für neue Fachstudien bei Europe PMC (kostenlos, ohne Schlüssel).
Eigene Beiträge einfach unten ergänzen: (Stand, Titel, Text, Quelle, Link)
"""

THEMEN = {"magen": "Magen & Darm", "haare": "Haarausfall", "sexualitaet": "Sexualität"}      # Reihenfolge wie auf der Webseite

HINWEIS = ("Meldungen und Studien aus Presse und Forschung, keine ärztliche Beratung. Studien an Mäusen oder mit wenigen "
           "Menschen beweisen noch keine Wirkung. Medikamente bitte nie ohne Arzt oder Apotheke beginnen oder absetzen.")

WISSEN = {
    "haare": [
        ("Gen-Stilllegung · kleine Studien",
         "siRNA: Das Gen für den Haarkiller leiser drehen",
         "Bei erblichem Haarausfall reagieren die Haarwurzeln zu stark auf männliche Hormone. Forscher aus Südkorea haben einen Wirkstoff "
         "auf die Kopfhaut aufgetragen, der die Bauanleitung für diesen Hormon-Empfänger abfängt. Nach 24 Wochen wuchsen in der höheren Dosis "
         "rund 4 Prozent mehr Haare, mit Placebo praktisch keine. Die Studie war klein (43 Teilnehmer bis zum Ende) und mehrere Autoren "
         "arbeiten beim Hersteller.",
         "Scientific Reports, 2022", "https://link.springer.com/10.1038/s41598-022-05544-w"),
        ("Letzte Testphase · nicht zugelassen",
         "Minoxidil als Langzeit-Tablette",
         "Die Tablette VDPHL01 gibt Minoxidil langsam ab. In einer Studie mit 536 Männern kamen in 6 Monaten rund 29 Haare pro "
         "Quadratzentimeter dazu (einmal täglich) oder 36 (zweimal täglich), mit Placebo knapp 7. Nebenwirkungen waren unter anderem "
         "Wassereinlagerungen und mehr Körperhaare. Stand Oktober 2026, Angaben des Herstellers.",
         "Practical Dermatology, Oktober 2026",
         "https://practicaldermatology.com/news/phase-3-trial-of-oral-minoxidil-formulation-meets-primary-endpoints-in-male-pattern-hair-loss/2488751/"),
        ("Letzte Testphase · nicht zugelassen",
         "Clascoteron: Hormon-Blocker direkt auf der Kopfhaut",
         "Die Lösung blockiert das Hormon DHT nur dort, wo sie aufgetragen wird. Zwei Studien mit zusammen 1.465 Männern haben ihr Ziel "
         "erreicht, Nebenwirkungen waren etwa so häufig wie mit Placebo. Vorsicht bei der Werbezahl „539 Prozent besser“: Das ist der "
         "Abstand zu Placebo, nicht 539 Prozent mehr Haare. Stand Dezember 2025, Angaben des Herstellers.",
         "Practical Dermatology, Dezember 2025",
         "https://practicaldermatology.com/news/clascoterone-5-solution-acheives-hair-regrowth-in-large-aga-study/2484730/"),
        ("Stammzellen · in der Testphase",
         "PP405 soll schlafende Haarwurzeln wecken",
         "Das Gel soll die Stammzellen in ruhenden Haarwurzeln wieder anschalten. Im Oktober 2026 hat eine größere Studie mit etwa "
         "600 Männern in den USA und Kanada begonnen, sie läuft 12 Monate. Erst danach weiß man, ob es wirklich hilft. Zu kaufen gibt es "
         "das Mittel nicht, Angebote im Internet sind also unseriös.",
         "Pelage Pharmaceuticals, Oktober 2026",
         "https://finance.yahoo.com/healthcare/articles/pelage-pharmaceuticals-announces-first-patient-110000499.html"),
        ("In der EU zugelassen",
         "Kreisrunder Haarausfall: Tablette ab 12 Jahren",
         "Beim schweren kreisrunden Haarausfall greift das Immunsystem die Haarwurzeln an. Litfulo (Ritlecitinib) bremst das und ist seit "
         "September 2023 in der EU zugelassen. Nach 24 Wochen hatten 23 Prozent wieder mehr als 80 Prozent der Kopfhaut bedeckt, mit Placebo "
         "1,5 Prozent. Gegen erblichen Haarausfall ist es nicht gedacht, und es kann Infektionen begünstigen.",
         "Europäische Arzneimittel-Agentur (EMA)", "https://www.ema.europa.eu/de/medicines/human/EPAR/litfulo"),
        ("Sicherheit",
         "Finasterid: Auf die Stimmung achten",
         "Die EU-Behörde EMA hat bestätigt, dass Finasterid-Tabletten Suizidgedanken auslösen können. Die meisten Fälle betrafen die "
         "1-mg-Tablette gegen Haarausfall. Auch Probleme mit Lust und Erektion sind möglich. Wer Stimmungsschwankungen bemerkt, soll die "
         "1-mg-Tablette absetzen und gleich zum Arzt gehen. Beim Spray für die Kopfhaut fand die Behörde diesen Zusammenhang nicht.",
         "Europäische Arzneimittel-Agentur (EMA)",
         "https://www.ema.europa.eu/en/medicines/human/referrals/finasteride-dutasteride-containing-medicinal-products"),
        ("Gut zu wissen",
         "Haarausfall? Erst die Ursache suchen",
         "Bis zu 100 Haare am Tag zu verlieren ist normal. Fallen deutlich mehr aus, steckt nicht immer Vererbung dahinter: Auch eine "
         "Schilddrüsenunterfunktion, Blutarmut, ein schwerer Infekt, Stress oder Medikamente kommen infrage. Hausarzt oder Hautarzt können "
         "das abklären. Minoxidil zum Auftragen hilft Männern und Frauen, bei erblichem Haarausfall aber nur, solange man es nimmt.",
         "Gesundheitsportal Österreich", "https://www.gesundheit.gv.at/krankheiten/haut-haare-naegel/haarausfall.html"),
    ],
    "sexualitaet": [
        ("Gentherapie · frühe Versuche",
         "Gentherapie gegen Erektionsprobleme",
         "Bei „hMaxi-K“ wird ein Gen in den Penis gespritzt, das die Muskeln der Blutgefäße leichter entspannen lässt. Im ersten Versuch mit "
         "11 Männern gab es keine Nebenwirkungen durch das Mittel, bei den höchsten Dosen schien die Erektion länger besser zu sein. Das ist "
         "ermutigend, aber viel zu klein für einen Beweis. Eine zugelassene Gentherapie gegen Erektionsprobleme gibt es bisher nicht.",
         "International Andrology London",
         "https://london-andrology.co.uk/sexual-health/erectile-dysfunction/future-erectile-dysfunction-treatments/"),
        ("Gen-Schere · bisher nur Mäuse",
         "Herpes mit der Gen-Schere aus dem Körper schneiden",
         "Herpesviren verstecken sich ein Leben lang in den Nerven. Forscher in Seattle schicken eine Gen-Schere dorthin, die das Erbgut des "
         "Virus zerschneidet. Bei Mäusen mit einer Infektion im Genitalbereich verschwanden 97 Prozent der Viren vom Typ HSV-1. Am Typ HSV-2, "
         "der ebenfalls Genitalherpes auslöst, wird noch gearbeitet. Ob es beim Menschen klappt, ist offen.",
         "Fred Hutch Cancer Center, 2024",
         "https://www.fredhutch.org/en/news/releases/2024/05/herpes-cure-with-gene-editing-makes-progress-in-laboratory-studi.html"),
        ("Gut zu wissen",
         "Erektionsprobleme können das Herz ankündigen",
         "Die Adern im Penis sind nur 1 bis 2 Millimeter dick und verkalken deshalb oft zuerst. Erektionsprobleme treten häufig 2 bis 5 Jahre "
         "vor einem Herzinfarkt auf. Wer sie neu bekommt, sollte beim Arzt also auch Blutdruck, Blutzucker und Cholesterin prüfen lassen. "
         "Das ist kein Grund zur Panik, sondern eine Chance, früh zu handeln.",
         "Mayo Clinic",
         "https://www.mayoclinic.org/medical-professionals/urology/news/erectile-dysfunction-a-vital-sign-for-cardiovascular-health/mac-20585074"),
        ("Ohne Medikament",
         "Sport hilft auch der Erektion",
         "Mehrere Studien zeigen: Regelmäßige Ausdauerbewegung verbessert die Erektion, vor allem wenn die Durchblutung das Problem ist. In "
         "einer Studie reichten 150 Minuten pro Woche, nach 3 Monaten war ein Unterschied messbar. Zügiges Gehen oder Radfahren zählt mit. "
         "Die Studien waren meist klein. Wer Herzprobleme hat, fragt vorher den Arzt.",
         "Übersichtsarbeit, 2022 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11262406/"),
        ("In der Testphase · nicht zugelassen",
         "LIB-01: Drei Tage Tabletten, Wochen Wirkung?",
         "Der Wirkstoff aus Schweden setzt im Gehirn an und nicht an den Blutgefäßen wie Viagra. In einer Studie mit 156 Männern nahmen die "
         "Teilnehmer ihn nur drei Tage lang. Nach 4 Wochen hatten in der höheren Dosis 31 Prozent wieder normale Werte, mit Placebo keiner. "
         "Das sind Angaben des Herstellers, eine weitere Studie läuft gerade an. Stand Juni 2026.",
         "Drug and Device World, Dezember 2025",
         "https://druganddeviceworld.com/2025/12/08/dicot-pharma-unlocks-sustained-ed-effect-with-lib-01/"),
        ("In den USA zugelassen",
         "Lust-Tablette für Frauen auch nach den Wechseljahren",
         "Die USA haben Addyi (Flibanserin) im Dezember 2025 auch für Frauen unter 65 nach den Wechseljahren zugelassen, die unter dauerhaft "
         "fehlender Lust leiden. Zusammen mit Alkohol kann der Blutdruck gefährlich abfallen, davor warnt die Behörde ausdrücklich. "
         "Häufig sind auch Schwindel, Müdigkeit und Übelkeit.",
         "Medical News Today, Dezember 2025",
         "https://www.medicalnewstoday.com/amp/articles/fda-approves-daily-pill-treat-low-libido-women-postmenopause-explainer"),
        ("In der EU zugelassen",
         "HIV-Schutz mit zwei Spritzen im Jahr",
         "Lenacapavir (Yeytuo) schützt vor einer Ansteckung mit HIV und muss nur alle sechs Monate gespritzt werden. In der EU ist es seit "
         "2025 dafür zugelassen, auch die Weltgesundheitsorganisation empfiehlt es. Ob und wie man es hier bekommt, wissen "
         "HIV-Schwerpunktpraxen und die Aidshilfe. Vor anderen Geschlechtskrankheiten schützt es nicht.",
         "Pharmazeutische Zeitung, März 2026", "https://www.pharmazeutische-zeitung.de/wo-bleibt-das-lenacapavir-164068/"),
        ("Gut zu wissen",
         "Zu früher Samenerguss: Was etwas bringt",
         "Etwa 4 von 100 Männern kommen fast immer sehr früh. Übungen, bei denen man kurz vor dem Höhepunkt stoppt, können die Kontrolle "
         "verbessern. Das zugelassene Medikament Dapoxetin verlängert die Zeit im Schnitt nur um 1 bis 1,5 Minuten. Auch betäubende Mittel "
         "und Sexualtherapie kommen infrage. Hausarzt und Urologe kennen das Thema gut.",
         "gesund.bund.de", "https://gesund.bund.de/vorzeitiger-samenerguss"),
    ],
    "magen": [
        ("Gentherapie · in China zugelassen",
         "Umgebaute Abwehrzellen gegen Magenkrebs",
         "Bei Satri-cel werden Abwehrzellen des Patienten im Labor genetisch umgebaut, damit sie den Krebs erkennen. China hat 2026 damit die "
         "erste CAR-T-Therapie gegen einen festen Tumor zugelassen, für fortgeschrittenen Magenkrebs nach mindestens zwei Behandlungen. In "
         "der Studie wuchs der Krebs im Mittel 3,25 Monate nicht weiter, sonst 1,77 Monate. Ein Anfang, noch keine Heilung.",
         "pharmaphorum, Juni 2026", "https://pharmaphorum.com/news/carsgen-bags-world-first-approval-solid-tumour-car-t"),
        ("Zelltherapie · bisher nur Mäuse",
         "Zöliakie: Abwehrzellen lernen, Gluten zu dulden",
         "Bei Zöliakie greift das Immunsystem nach dem Essen von Gluten den Dünndarm an. Forscher aus Lausanne haben beruhigende Abwehrzellen "
         "genetisch auf Gluten eingestellt. Bei Mäusen hielten sie die angreifenden Zellen vom Darm fern. Bis zu Tests am Menschen kann es "
         "noch Jahre dauern. Bis dahin hilft nur strikt glutenfreies Essen.",
         "Science News Today, 2025", "https://www.sciencenewstoday.org/scientists-reprogram-immune-cells-to-treat-celiac-disease"),
        ("Letzte Testphase · nicht zugelassen",
         "Neuer Säureblocker schlägt altes Mittel",
         "Linaprazan-Glurat stoppt die Magensäure auf einem anderen Weg als Omeprazol und Co. Bei schwer entzündeter Speiseröhre war nach "
         "4 Wochen bei 85 Prozent alles verheilt, mit dem üblichen Lansoprazol bei 59 Prozent. Das meldet der Hersteller im Dezember 2026. "
         "Vor einer Zulassung in Europa ist noch eine zweite große Studie nötig.",
         "Europe Pharma Today, Dezember 2026", "https://europepharmatoday.com/news/cinclus-linaprazan-heealing1-gerd-december-2026"),
        ("Gut zu wissen",
         "Magenkeim Helicobacter: Test und Behandlung",
         "Helicobacter pylori ist der wichtigste Risikofaktor für Magenkrebs. Die deutsche Leitlinie rät zum Test unter anderem bei "
         "Magengeschwür, Reizmagen oder ungeklärtem Eisenmangel. Ab 50 kann er auch ohne Beschwerden angeboten werden. Behandelt wird "
         "mindestens 10 Tage mit mehreren Mitteln zugleich. Danach zeigt ein Atem- oder Stuhltest, ob der Keim weg ist.",
         "Leitlinie der DGVS", "https://www.dgvs.de/leitlinien/oberer-gi-trakt/helicobacter-pylori-und-gastroduodenale-ulkuskrankheit/?digital=1"),
        ("Ohne Medikament",
         "Sodbrennen: Das kannst du selbst probieren",
         "Nach dem Essen drei Stunden nicht hinlegen, den Oberkörper nachts höher lagern und auf der linken Seite schlafen. Kaffee, "
         "Schokolade, Fettiges, Scharfes und Alkohol testweise weglassen. Bei Übergewicht kann Abnehmen helfen. Zum Arzt bei "
         "Schluckbeschwerden, Blutungen, häufigem Erbrechen oder ungewolltem Gewichtsverlust.",
         "gesundheitsinformation.de", "https://www.gesundheitsinformation.de/pdf/sodbrennen/sodbrennen_refluxkrankheit.pdf"),
        ("Gut zu wissen",
         "Reizdarm: Was in Studien geholfen hat",
         "Pfefferminzöl in magensaftresistenten Kapseln hat manchen Menschen zumindest kurzfristig geholfen. 9 von 100 bekamen davon leichte "
         "Nebenwirkungen wie Sodbrennen. Auch bestimmte Probiotika und eine FODMAP-arme Ernährung können Beschwerden lindern. Diese Diät "
         "besser nur mit Ernährungsberatung, sonst fehlen schnell Nährstoffe.",
         "gesundheitsinformation.de", "https://www.gesundheitsinformation.de/was-hilft-bei-reizdarm-und-was-nicht.html"),
        ("In der Testphase · nicht zugelassen",
         "Zöliakie-Tablette soll den Darm vor Gluten schützen",
         "Der Wirkstoff ZED1227 blockiert das Enzym, das Gluten für das Immunsystem erst gefährlich macht. In einer Studie aßen die "
         "Teilnehmer 6 Wochen lang täglich 3 Gramm Gluten. Mit der Tablette wurde ihr Darm deutlich weniger geschädigt als mit Placebo. "
         "Sie wäre ein Schutz gegen versteckte Spuren, kein Freibrief für normales Brot.",
         "Übersichtsarbeit, 2025 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11970589/"),
        ("Sicherheit",
         "Schmerzmittel können Magengeschwüre machen",
         "Mittel wie Ibuprofen, Diclofenac und ASS können die Magenschleimhaut angreifen. Wer schon ein Geschwür hatte oder ein anderes "
         "Risiko mitbringt, braucht dazu laut Leitlinie einen Magenschutz. Wer solche Mittel länger nimmt, fragt am besten in der Praxis oder "
         "Apotheke nach. Schwarzer Stuhl oder Bluterbrechen ist ein Notfall: 112 rufen.",
         "Leitlinie der DGVS", "https://www.dgvs.de/leitlinien/oberer-gi-trakt/helicobacter-pylori-und-gastroduodenale-ulkuskrankheit/?digital=1"),
    ],
}

_GEN = ('("gene therapy" OR "gene editing" OR CRISPR OR siRNA OR mRNA OR "stem cell" OR "stem cells" OR "cell therapy" OR exosomes OR "CAR-T")')
_KLINIK = ('(TITLE:"randomized" OR TITLE:"randomised" OR TITLE:"meta-analysis" OR TITLE:"clinical trial" OR TITLE:"phase 2" OR TITLE:"phase 3")')
_HAAR = '(TITLE:"alopecia" OR TITLE:"hair loss" OR TITLE:"hair growth" OR TITLE:"hair regrowth")'
_SEX = ('(TITLE:"erectile" OR TITLE:"sexual function" OR TITLE:"sexual dysfunction" OR TITLE:"sexual desire" OR TITLE:"premature ejaculation" '
        'OR TITLE:"genital herpes")')
_MAGEN = ('(TITLE:"gastritis" OR TITLE:"gastroesophageal reflux" OR TITLE:"Helicobacter pylori" OR TITLE:"irritable bowel" OR TITLE:"gastric ulcer" '
          'OR TITLE:"dyspepsia" OR TITLE:"celiac disease" OR TITLE:"gastric cancer")')


def _gen(thema: str) -> str:
    return f"{thema} AND TITLE:{_GEN}"      # nur im Titel: sonst kommen Studien, die Gene bloß nebenbei erwähnen


# Rubrik -> [(Kennzeichnung, Suche, höchstens so viele pro Tag)]
STUDIEN = {
    "haare": [("Gen & Zellen", _gen(_HAAR), 2), ("Klinische Studie", f"{_HAAR} AND {_KLINIK}", 1)],
    "sexualitaet": [("Gen & Zellen", _gen(_SEX), 1), ("Klinische Studie", f"{_SEX} AND {_KLINIK}", 2)],
    "magen": [("Gen & Zellen", _gen(_MAGEN), 2), ("Klinische Studie", f"{_MAGEN} AND {_KLINIK}", 1)],
}


def heute(rid: str, tag: int):
    """Der Beitrag des Tages. Die Themen sind versetzt, damit nicht alle drei gleichzeitig von vorn anfangen."""
    liste = WISSEN[rid]
    return liste[(tag + 3 * list(WISSEN).index(rid)) % len(liste)]
