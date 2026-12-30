#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MORGEN-KNALLER – deine persönliche Boulevard-Tageszeitung aus RSS-Feeds.

Holt morgens News zu deinen Themen (Galatasaray, Fußball, Boxen, KI, Welt,
Gentherapie-Forschung, Technik & Erfindungen, Visionen), sortiert, entfernt
Doppelte, markiert Neues, sucht Fotos und baut daraus
  • eine Webseite im Boulevard-Look (index.html) und
  • auf Wunsch eine PDF-Zeitung mit Titelseite und Rubrikseiten (zeitung.pdf).

Nur Python-Standardbibliothek (3.8+). Für das PDF wird Chrome, Chromium oder
Edge benutzt (ist auf den meisten Rechnern schon da).

Benutzung:
    python3 zeitung.py                  # Webseite bauen -> ausgaben/index.html
    python3 zeitung.py --pdf --oeffnen  # + PDF-Zeitung, danach öffnen
    python3 zeitung.py --demo --pdf     # Layout mit Platzhaltern testen (ohne Internet)
    python3 zeitung.py --ausgabe /var/www/html   # z. B. Raspberry Pi + Webserver

Jeden Morgen automatisch (Linux / Raspberry Pi, `crontab -e`):
    30 6 * * *  cd /home/pi/zeitung && /usr/bin/python3 zeitung.py --pdf
Windows: Aufgabenplanung -> täglich 06:30 -> Programm: python, Argument: zeitung.py --pdf --oeffnen
"""

import argparse
import base64
import concurrent.futures
import datetime as dt
import email.utils
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
import xml.etree.ElementTree as ET
from pathlib import Path

import aussehen          # Kartendesign und Titelbilder der Webseite (Aziz 24.12.)

# ════════════════════════════════════════════════════════════════════
#  EINSTELLUNGEN – hier anpassen
# ════════════════════════════════════════════════════════════════════

ZEITUNG_NAME = "MORGEN-KNALLER"
UNTERTITEL = "Deine Zeitung. Nur deine Themen."
MAX_PRO_RESSORT = 8          # so viele Meldungen pro Rubrik werden gesammelt
WEB_PRO_RESSORT = 7          # ... davon auf der Webseite gezeigt
MAX_ALTER_STUNDEN = 26       # ältere Meldungen fliegen raus (gilt für ALLE Rubriken)
MAX_GEZEIGT_STUNDEN = 23     # eine Meldung bleibt höchstens einen Tag stehen – danach nur noch Neues
TIMEOUT_SEKUNDEN = 15
FOTOS_SUCHEN = True          # fehlende Fotos von der Artikelseite holen (og:image)
REGION = ["Ebersbach", "Göppingen", "Uhingen", "Reichenbach an der Fils", "Plochingen", "Esslingen"]   # "aus deiner Nähe"
WOHNORT = {"name": "Ebersbach an der Fils", "lat": 48.716, "lon": 9.524}   # für den Wetter- und Solar-Kasten
BASIS = Path(__file__).resolve().parent
STATUS_DATEI = BASIS / "gelesen.json"   # merkt sich, was schon da war (für "NEU")

# Lieblings-Stichwörter: erhöhen die Wichtigkeit (Wert = Bonuspunkte)
FAVORITEN = {
    "galatasaray": 6, "cimbom": 6, "derby": 3, "fenerbahçe": 2, "champions league": 3,
    "bayern": 2, "real madrid": 2, "barcelona": 2, "nationalmannschaft": 2, "milli takım": 3,
    "durchbruch": 4, "weltrekord": 3, "weltmeister": 3, "k.o.": 3, "titel": 2,
    "usher": 8, "myo7a": 8, "diabetes": 3, "rheuma": 3, "rheumato": 3, "durchbruch bei": 3,
    "gentherapie": 4, "crispr": 4, "fda": 3, "zugelassen": 4, "approves": 4, "approval": 3, "heilung": 3, "zulassung": 2,
    "claude code": 5, "tutorial": 2, "anleitung": 2, "automatisier": 3,
    "claude": 5, "anthropic": 4, "künstliche intelligenz": 2, "ki-modell": 2,
    "tuya": 6, "smart life": 5, "home assistant": 4, "matter": 2, "zigbee": 2,
    "creami": 3, "softeis": 3, "ebersbach": 8, "göppingen": 7, "uhingen": 6, "fils": 4, "plochingen": 4, "esslingen": 3, "stuttgart": 2,
    "ersparnis": 3, "sparen": 2, "förder": 3,
    "balkonkraftwerk": 4, "ecotracker": 6, "everhome": 5, "angebot": 2, "deal": 2, "rabatt": 2, "tiefstpreis": 3, "bestpreis": 3,
    "ces": 4, "neuheit": 3, "beamer": 4, "projektor": 3, "oled": 2, "fernseher": 2, "4k": 1,
    "roboter": 2, "erfindung": 3, "fusion": 2, "raumfahrt": 2, "quanten": 2,
}

# Meldungen mit diesen Wörtern werden ausgeblendet
SPERRLISTE = ["horoskop", "gewinnspiel", "anzeige", "sponsored", "rabattcode", "live hören", "quoten", "tipp, prognose", "wettbasis"]


def gnews(suche: str, sprache: str = "de", tage: int = 2) -> str:
    """Google-News-Suche als RSS (Standard: letzte 2 Tage)."""
    q = urllib.parse.quote(f"{suche} when:{tage}d")
    region = {"de": "hl=de&gl=DE&ceid=DE:de",
              "tr": "hl=tr&gl=TR&ceid=TR:tr",
              "en": "hl=en-US&gl=US&ceid=US:en"}[sprache]
    return f"https://news.google.com/rss/search?q={q}&{region}"


def F(url: str, filtern: bool = False) -> dict:
    """Feed-Eintrag. filtern=True: nur Artikel behalten, die ein Ressort-Stichwort enthalten."""
    return {"url": url, "filtern": filtern}


CLUBS = ["real madrid", "barcelona", "barça", "atlético", "atletico", "manchester city", "man city",
         "manchester united", "liverpool", "arsenal", "chelsea", "tottenham", "newcastle", "psg",
         "paris saint-germain", "inter ", "inter mailand", "ac milan", "juventus", "napoli", "bayern",
         "dortmund", "leverkusen", "benfica", "porto", "ajax", "champions league", "europa league",
         "premier league", "la liga", "serie a", "ligue 1"]

# Gemeinsame Wörter der Lifestyle-Rubriken: nur medizinische Meldungen, keine Werbung und Börse
MEDIZIN_MUSS = ["studie", "study", "forsch", "research", "therap", "treatment", "behandl", "medikament", "medicine", "drug", "wirkstoff",
                "trial", "fda", "zulassung", "zugelassen", "approv", "arzt", "ärzt", "doctor", "patient", "klinik", "clinic", "crispr", "stammzell",
                "stem cell", "leitlinie", "impf", "vaccine"]
WERBUNG_SPERRE = ["aktie", "shares", "stock", "börse", "kursziel", "market size", "market report", "marktbericht", "cagr", "forecast", "openpr",
                  "testsieger", "coupon", "layoff", "entlassung", "nasdaq", "yahoo finance", "class action", "lawsuit", "lizenzvertrag", "license agreement", "licensing deal",
                  "i tested", "we tested", "tried and tested", "my no. 1", "#1 pick", "best supplements", "nahrungsergänzungsmittel im test"]
MEDIZIN_EGAL = ["studie", "studien", "study", "forscher", "forschung", "research", "researchers", "therapie", "therapy", "treatment", "treatments",
                "behandlung", "medikament", "medizin", "medical", "medicine", "patient", "patienten", "patients", "clinical", "disease",
                "wirkstoff", "neue", "neuer", "neues", "with", "from", "hilft", "gene", "cell", "cells", "trial", "phase", "loss", "hair",
                "erectile", "dysfunction", "sexual", "gastric", "cancer", "stomach", "bowel", "irritable", "syndrome", "helicobacter", "pylori",
                "männer", "frauen", "women", "health", "risk", "risiko", "ursachen", "symptome", "against", "gegen", "könnte", "effects", "randomized", "analysis",
                "meta-analysis", "review", "systematic", "controlled", "efficacy", "safety"]

# Reihenfolge zählt: kommt eine Meldung in mehreren Rubriken vor, landet sie in der ersten.
RESSORTS = [
    # ── SPORT ──
    {"id": "gs", "dach": "CİMBOM", "titel": "Galatasaray", "stil": "gs",
     "stichwoerter": ["galatasaray", "cimbom", "cim bom"],
     "feeds": [F("https://www.fotomac.com.tr/rss/galatasaray.xml"),
               F("https://www.aspor.com.tr/rss/galatasaray.xml"),
               F("https://www.hurriyet.com.tr/rss/spor", True),
               F("https://www.haberturk.com/rss/spor.xml", True),
               F("https://www.sabah.com.tr/rss/spor.xml", True),
               F(gnews("Galatasaray"), True)]},
    {"id": "national", "dach": "LÄNDERSPIEL", "titel": "Nationalmannschaften", "stil": "sport",
     "stichwoerter": ["nationalmannschaft", "nationalelf", "nationalteam", "dfb-team", "dfb-elf", "länderspiel",
                      "milli takım", "a milli", "ay-yıldızlı", "nations league", "qualifikation", "national team",
                      "bundestrainer", "teknik direktör", "em 2028", "euro 2028"],
     "feeds": [F(gnews("DFB-Team Nationalmannschaft"), True), F(gnews("A Milli Takım", "tr"), True),
               F(gnews("Länderspiel Nationalmannschaft"), True),
               F("https://www.sportschau.de/fussball/index~rss2.xml", True)]},
    {"id": "bundesliga", "dach": "BUNDESLIGA", "titel": "Bundesliga", "stil": "sport",
     "stichwoerter": ["bundesliga", "bayern", "dortmund", "bvb", "leverkusen", "leipzig", "stuttgart", "vfb",
                      "frankfurt", "eintracht", "gladbach", "wolfsburg", "freiburg", "hoffenheim", "bremen",
                      "union berlin", "mainz", "augsburg", "heidenheim", "hamburger sv", "hsv", "köln", "st. pauli"],
     "feeds": [F("https://www.sportschau.de/fussball/index~rss2.xml", True),
               F("https://newsfeed.kicker.de/news/fussball", True),
               F(gnews("Fußball Bundesliga")), F(gnews("VfB Stuttgart"))]},
    {"id": "formel1", "dach": "FORMEL 1", "titel": "Formel 1", "stil": "sport",
     "stichwoerter": ["formel 1", "formel-1", "formel1", "f1", "grand prix", "verstappen", "hamilton", "leclerc", "norris",
                      "piastri", "russell", "mercedes", "ferrari", "red bull", "mclaren", "audi", "hülkenberg", "pole", "qualifying"],
     "feeds": [F("https://www.formel1.de/rss/news/feed.xml"), F("https://www.sportschau.de/motorsport/formel1/index~rss2.xml"),
               F("https://newsfeed.kicker.de/news/formel-1"), F("https://www.n-tv.de/sport/formel1/rss", True),
               F(gnews("Formel 1", tage=2), True)]},
    {"id": "europa", "dach": "EUROPAS TOP-KLUBS", "titel": "Champions League & Top-Ligen", "stil": "sport",
     "stichwoerter": CLUBS,
     "feeds": [F("https://feeds.bbci.co.uk/sport/football/rss.xml", True),
               F(gnews("Champions League")), F(gnews("Real Madrid Barcelona")),
               F(gnews("Premier League", "en"), True), F(gnews("Serie A Inter Milan Juventus", "en"), True),
               F("https://newsfeed.kicker.de/news/fussball", True)]},
    {"id": "boxen", "dach": "BOXEN", "titel": "Boxen", "stil": "sport",
     "stichwoerter": ["box", "boxing", "kampf", "fight", "ko", "wbc", "wba", "ibf", "wbo"],
     "feeds": [F("https://www.boxingnews24.com/feed/"), F("https://www.badlefthook.com/rss/index.xml"),
               F(gnews("Boxen Kampf"))]},
    # ── NACHRICHTEN ──
    {"id": "welt", "dach": "NACHRICHTEN", "titel": "Die Welt heute", "stil": "welt",
     "stichwoerter": [],
     "feeds": [F("https://www.tagesschau.de/xml/rss2/"),
               F("https://rss.dw.com/rdf/rss-de-all")]},
    # ── DIGITAL ──
    # Aziz 24.12.: viel mehr 3D-Druck – was mit Claude 3D Builds und anderen KIs hergestellt wurde (dazu Projekte aus druck3d.py)
    {"id": "druck3d", "dach": "3D-DRUCK MIT KI", "titel": "3D-Druck mit KI: Neues & Projekte aus dem Netz", "stil": "digital",
     "max": 15,
     "stichwoerter": [" ki ", " ki-", "künstliche intelligenz", " ai ", " ai-", "ai-", "claude", "chatgpt", "gpt", "gemini", "openai",
                      "llm", "3d builds", "text-to-cad", "text to cad", "text-to-3d", "text to 3d", "meshy", "tripo", "makerlab",
                      "generative", "generativ"],
     "muss": ["3d build", "3d-druck", "3d druck", "3d-gedruckt", "3d print", "3d-print", "3d-modell", "3d model", "text-to-cad",
              "text to cad", "text-to-3d", "text to 3d", "openscad", "build123d", "cadquery", "bambu", "makerworld", "meshy", "stl"],
     "sperre": ["aktie", "shares", "stock", "börse", "kursziel", "market size", "marktgröße", "market report", "marktbericht", "cagr",
                "forecast", "openpr", "gaussian", "waffe", "ghost gun", "firearm", "3d-printed gun", "3d printed gun"],
     "max_alter_selten": 24 * 14,     # bis 2 Wochen alt, jede Meldung steht trotzdem nur einen Tag
     "feeds": [F(gnews("\"Claude 3D Builds\"", "en", tage=14), True), F(gnews("Claude \"3D Builds\"", tage=14), True),
               F(gnews("Claude OR ChatGPT OR Gemini designed \"3D printed\"", "en", tage=14), True),
               F(gnews("\"3D print\" AI designed OR generated project OR part OR toy", "en", tage=14), True),
               F(gnews("text-to-CAD OR \"text to 3D\" 3D printing", "en", tage=14), True),
               F(gnews("Meshy OR Tripo OR MakerLab AI 3D printing", "en", tage=14), True),
               F(gnews("KI 3D-Druck Projekt OR Modell OR entworfen", tage=14), True),
               F(gnews("3D-Drucker Claude OR ChatGPT OR Gemini OR KI-generiert", tage=14), True),
               F("https://hnrss.org/newest?q=%223D+Builds%22+OR+%223D+print%22+OR+OpenSCAD+OR+CAD&count=60", True),
               F("https://hackaday.com/category/3d-printer-hacks/feed/", True), F("https://dev.to/feed/tag/3dprinting", True),
               F("https://3druck.com/feed/", True), F("https://www.fabbaloo.com/feed", True),
               F("https://www.xda-developers.com/feed/", True)]},
    {"id": "werkstatt", "dach": "WERKSTATT", "titel": "KI-Werkstatt", "stil": "werkstatt",
     "stichwoerter": ["claude", "anthropic", "tutorial", "anleitung", "guide", "how to", "how i", "workflow",
                      "automat", "prompt", "tipps", "tips", "mcp", "agent", "skill", "hook"],
     "feeds": [F("https://dev.to/feed/tag/claudecode"), F("https://dev.to/feed/tag/claude", True),
               F("https://github.com/anthropics/claude-code/releases.atom"),
               F(gnews("Claude Code Anleitung")), F(gnews("Claude Code tutorial", "en"), True),
               F(gnews("KI Automatisierung Anleitung")), F(gnews("Claude Code Tipps"))]},
    {"id": "claude", "dach": "CLAUDE", "titel": "Ideen & Neues für Claude", "stil": "claude",
     "stichwoerter": ["claude", "anthropic"],
     "feeds": [F(gnews("Claude Anthropic")), F(gnews("Claude AI Anthropic", "en"), True),
               F(gnews("Claude Code tips", "en"), True),
               F("https://the-decoder.de/feed/", True), F("https://simonwillison.net/atom/everything/", True)]},
    {"id": "ki", "dach": "KI", "titel": "Neues von der KI", "stil": "digital",
     "stichwoerter": [" ki", "ki-", "künstliche intelligenz", " ai ", "ai-", "chatgpt", "openai",
                      "gemini", "llm", "sprachmodell", "machine learning", "nvidia"],
     "feeds": [F("https://the-decoder.de/feed/"), F("https://t3n.de/tag/kuenstliche-intelligenz/rss.xml"),
               F("https://www.heise.de/rss/heise-atom.xml", True), F(gnews("Künstliche Intelligenz"))]},
    # Aziz 08.12.: viel mehr KI – nicht nur Claude: ChatGPT, Gemini und neue KIs, Prompt-Tipps, Projekte von Privatleuten, Apps bauen
    {"id": "kineu", "dach": "NEUE KIs", "titel": "ChatGPT, Gemini, Claude & neue KIs im Kommen", "stil": "digital",
     "max": 12, "vielfalt": True, "max_alter": 24 * 3,
     "stichwoerter": ["chatgpt", "openai", "gpt-", "gemini", "claude", "anthropic", "grok", "mistral", "deepseek", "llama", "qwen",
                      "perplexity", "copilot", "sprachmodell", "ki-modell", "ai model", "neue ki", "new ai", "agent"],
     "muss": ["chatgpt", "openai", "gpt", "gemini", "claude", "anthropic", "grok", "mistral", "deepseek", "llama", "qwen",
              "perplexity", "copilot", "sprachmodell", "ki-modell", "ai model", "chatbot", "neue ki", "new ai"],
     "sperre": ["aktie", "aktien", "shares", "stock", "börse", "kursziel", "analyst"],
     "feeds": [F(gnews("ChatGPT neu OR Update OR Funktion", tage=2), True), F(gnews("Gemini Google KI neu OR Update", tage=2), True),
               F(gnews("neue KI vorgestellt OR neues Sprachmodell", tage=2), True),
               F(gnews("new AI model released OR launched OR announced", "en", tage=2), True),
               F(gnews("OpenAI OR Gemini OR Anthropic OR DeepSeek OR Mistral new feature", "en", tage=2), True),
               F("https://the-decoder.de/feed/", True), F("https://t3n.de/tag/kuenstliche-intelligenz/rss.xml", True)]},
    {"id": "prompts", "dach": "PROMPT-TIPPS", "titel": "Besser fragen: Prompt-Tipps für ChatGPT, Claude & Gemini", "stil": "digital",
     "max": 6, "vielfalt": True, "max_alter": 24 * 14,
     "stichwoerter": ["prompt", "prompts", "tipps", "tips", "trick", "anleitung", "so nutzt", "how to use", "guide"],
     "muss": ["prompt"],
     "feeds": [F(gnews("Prompt Tipps ChatGPT OR Claude OR Gemini", tage=7), True),
               F(gnews("prompt tips ChatGPT OR Claude OR Gemini", "en", tage=7), True),
               F(gnews("bessere Prompts schreiben", tage=14), True)]},
    {"id": "kialltag", "dach": "KI ZU HAUSE", "titel": "KI selbst eingebaut: Projekte von Privatleuten (Auto, Echo Dot, alte Geräte)",
     "stil": "digital", "max": 12, "vielfalt": True, "max_alter": 24 * 14,
     "stichwoerter": ["chatgpt", "gpt", "claude", "gemini", "llm", "ollama", "ki", " ai ", "ai-", "assistant", "assistent",
                      "echo dot", "alexa", "auto", "car", "retrofit", "nachgerüstet", "alte", "old", "esp32", "raspberry"],
     "muss": ["chatgpt", "gpt", "claude", "gemini", "llm", "ollama", "local ai", "lokale ki", "ai assistant", "ki-assistent",
              "sprachassistent", "voice assistant"],
     "sperre": ["aktie", "shares", "stock", "börse"],
     "feeds": [F(gnews("Echo Dot OR Alexa ChatGPT OR Claude selbst gebaut OR umgebaut", tage=14), True),
               F(gnews("Echo Dot ChatGPT OR Claude OR LLM hack OR DIY", "en", tage=14), True),
               F(gnews("ChatGPT im Auto nachrüsten OR selbst gebaut", tage=14), True),
               F(gnews("ChatGPT OR Claude car DIY OR retrofit OR \"I added\"", "en", tage=14), True),
               F(gnews("old device AI upgrade ChatGPT OR LLM OR Ollama", "en", tage=14), True),
               F(gnews("altes Gerät KI nachgerüstet OR lokale KI Raspberry Pi", tage=14), True),
               F("https://hackaday.com/blog/feed/", True), F("https://www.xda-developers.com/feed/", True)]},
    {"id": "appbau", "dach": "APPS BAUEN", "titel": "Einfache Apps selbst bauen & neue App-Ideen", "stil": "digital",
     "max": 8, "vielfalt": True, "max_alter": 24 * 14,
     "stichwoerter": ["app", "web-app", "webapp", "programmier", "coding", "vibe cod", "no-code", "nocode", "baukasten", "selbst bauen",
                      "build", "built", "beginner", "anfänger"],
     "muss": ["app", "vibe cod", "no-code", "nocode", "programmier"],
     "sperre": ["aktie", "shares", "stock", "börse", "app store gebühr"],
     "feeds": [F(gnews("App selbst bauen ohne Programmierkenntnisse KI", tage=14), True),
               F(gnews("Vibe Coding Anfänger App", tage=14), True),
               F(gnews("build a simple app with ChatGPT OR Claude beginner", "en", tage=14), True),
               F(gnews("app ideas built with AI weekend project", "en", tage=14), True),
               F("https://dev.to/feed/tag/beginners", True), F("https://dev.to/feed/tag/nocode", True)]},
    {"id": "tueftler", "dach": "TÜFTLER", "titel": "Tüftler & KI-Bastelprojekte", "stil": "digital",
     "stichwoerter": ["ki", " ai", "ai ", "raspberry", "esp32", "arduino", "diy", "selbst gebaut", "bastel", "maker",
                      "projekt", "project", "build", "robot", "llm", "sensor", "3d-druck", "3d print", "home assistant"],
     "max_alter": 24 * 10,     # Bastelprojekte dürfen bis zu 10 Tage alt sein
     "feeds": [F("https://hackaday.com/blog/feed/", True), F("https://makezine.com/feed/", True),
               F("https://www.heise.de/make/rss/hardware-hacks-atom.xml"),
               F("https://dev.to/feed/tag/raspberrypi"), F("https://dev.to/feed/tag/esp32"),
               F(gnews("KI Projekt selbst gebaut", tage=2)), F(gnews("Raspberry Pi KI Projekt", tage=2)),
               F(gnews("ESP32 Projekt", tage=2)), F(gnews("Bastler Tüftler Erfindung", tage=2)),
               F(gnews("AI DIY project Raspberry Pi OR ESP32", "en", tage=2), True)]},
    {"id": "community", "dach": "SELBST GEBAUT", "titel": "Selbst gebaut: KI-Projekte aus der Community", "stil": "digital",
     "max": 15,                # bis zu 15 Projekte pro Tag
     "stichwoerter": [" ai ", " ai-", "(ai", " ai,", " ai:", "ai-powered", " ki ", " ki-", "llm", "gpt", "claude", "agent",
                      "openai", "gemini", "llama", "ollama", "mcp", "whisper", "chatbot", "copilot", "neural", "machine learning",
                      "local model", "voice assist", "assist ", "sprachmodell", "künstliche intelligenz"],
     "max_alter": 24 * 4,      # Projekte der letzten 4 Tage
     "feeds": [F("https://hnrss.org/show?q=AI+OR+LLM+OR+Claude+OR+GPT+OR+agent&count=60", True),
               F("https://hnrss.org/show?points=20&count=60", True),
               F("https://dev.to/feed/tag/showdev", True),
               F("https://dev.to/feed/tag/sideprojects", True),
               F("https://lobste.rs/t/show.rss", True)]},
    {"id": "nachgebaut", "dach": "KI-IDEENGEBER", "titel": "Mit KI nachgebaut: eigene Programme & Open-Source-Alternativen",
     "stil": "digital", "max": 15, "vielfalt": True, "max_alter": 24 * 14,
     "stichwoerter": ["alternative", "clone", "klon", "nachgebaut", "rebuilt", "built", "baut", "gebaut", "open source", "open-source",
                      "vibe cod", "claude code", "cursor", "made with ai", "with claude", "mit ki", "programmiert", "photoshop",
                      "adobe", "figma", "premiere", "lightroom", "illustrator", "office", "excel"],
     "muss": ["alternative", "clone", "klon", "nachgebaut", "nachbau", "rebuilt", "recreat", "replacement", "ersatz für",
              "built", "gebaut", "i made", "selbst programmiert", "open source", "open-source", "vibe cod", "vibe-cod"],
     "feeds": [F("https://hnrss.org/show?q=alternative+OR+clone+OR+%22open+source%22&count=60", True),
               F("https://hnrss.org/show?q=Claude+OR+%22vibe+coded%22+OR+%22built+with%22&count=40", True),
               F(gnews("\"open source alternative\" Photoshop OR Adobe OR Figma OR Lightroom OR Premiere", "en", tage=2), True),
               F(gnews("\"built with Claude\" OR \"vibe coded\" OR \"vibe coding\" app", "en", tage=2), True),
               F(gnews("Vibe Coding App selbst programmiert OR gebaut", tage=2), True),
               F(gnews("kostenlose Alternative zu Photoshop OR Adobe OR Office KI", tage=2), True),
               F(gnews("\"I built\" OR \"I made\" app with Claude OR ChatGPT OR Cursor", "en", tage=2), True),
               F(gnews("open source alternative to Adobe OR Microsoft OR Notion", "en", tage=2), True)]},
    {"id": "claudesmart", "dach": "CLAUDE STEUERT", "titel": "Claude & Smart-Steuerung: Projekte, Tipps & Tricks",
     "stil": "claude", "max": 12, "vielfalt": True,
     "stichwoerter": ["claude", "mcp", "llm", "chatgpt", "gpt", " ki ", " ki-", "künstliche intelligenz", " ai ", " ai-", "ai agent",
                      "sprachassistent", "voice assistant"],
     "muss": ["home assistant", "smart home", "smarthome", "smart-home", "tuya", "switchbot", "zigbee", "matter", "licht", "lampe",
              "heizung", "thermostat", "steckdose", "automation", "automatisier", "esp32", "esphome", "raspberry", "steuer", "control"],
     "feeds": [F(gnews("Claude Home Assistant OR Smart Home", tage=2), True), F(gnews("Claude Home Assistant OR MCP smart home", "en", tage=2), True),
               F(gnews("KI Smart Home steuern OR Automatisierung", tage=2), True),
               F(gnews("Home Assistant MCP OR LLM OR \"AI agent\"", "en", tage=2), True),
               F("https://hnrss.org/newest?q=Claude+%22home+assistant%22+OR+Claude+%22smart+home%22+OR+MCP+%22home+assistant%22&count=40", True),
               F("https://www.home-assistant.io/atom.xml", True), F("https://www.xda-developers.com/feed/", True),
               F("https://simonwillison.net/atom/everything/", True)]},
    {"id": "smarthome", "dach": "SMART HOME", "titel": "Smart Home & Tuya", "stil": "smarthome",
     "stichwoerter": ["smart home", "smarthome", "smart-home", "tuya", "smart life", "home assistant",
                      "zigbee", "homekit", "philips hue", "matter-", "saugroboter", "smarte steckdose",
                      "heizkörperthermostat", "smart-thermostat", "video-türklingel"],
     "feeds": [F(gnews("Tuya")), F(gnews("Tuya smart", "en")), F(gnews("Smart Home Neuheiten")), F(gnews("Smart Life App")),
               F(gnews("Home Assistant")), F("https://www.home-assistant.io/atom.xml"),
               F("https://stadt-bremerhaven.de/feed/", True), F("https://www.smartdroid.de/feed/", True)]},
    {"id": "smartideen", "dach": "SMART HOME", "titel": "Smart-Home-Ideen aus der Community", "stil": "smarthome",
     # Aziz 08.12.: Automatisierungen von Privatleuten – z. B. Briefkasten meldet Post, Rollladen automatisch
     "stichwoerter": ["tuya", "smart life", "home assistant", "automation", "automated", "automatisier", "smart home", "smarthome",
                      "zigbee", "switchbot", "esphome", "smart plug", "steckdose", "thermostat", "diy",
                      "briefkasten", "mailbox", "rollladen", "rolladen", "jalousie", "blinds", "shutter", "garagentor", "bewässerung"],
     "max_alter": 24 * 14, "max": 12,     # Ideen dürfen bis zu 2 Wochen alt sein
     "feeds": [F("https://www.xda-developers.com/feed/", True), F("https://www.howtogeek.com/feed/", True),
               F(gnews("meine Home Assistant Automation OR Automatisierung Beispiel", tage=2), True),
               F(gnews("\"I automated\" smart home OR Home Assistant", "en", tage=2), True),
               F(gnews("SwitchBot Automation Idee OR Szene", tage=2), True),
               F("https://hackaday.com/category/home-hacks/feed/"),
               F("https://smarthomescene.com/feed/"),

               F(gnews("Briefkasten Benachrichtigung selbst gebaut OR ESP32 OR Home Assistant", tage=14), True),
               F(gnews("Rollladen automatisieren selbst OR Home Assistant OR Shelly", tage=14), True),
               F(gnews("mailbox sensor notification DIY OR ESP32 OR Home Assistant", "en", tage=14), True),
               F(gnews("smart blinds DIY automation OR \"I automated\"", "en", tage=14), True),
               F(gnews("Tuya Ideen Automation", tage=2)), F(gnews("Smart Home DIY Projekt", tage=2)),
               F(gnews("Home Assistant Automation Beispiele", tage=2)),
               F(gnews("Tuya automation ideas", "en", tage=2), True),
               F(gnews("Smart Life App Szenen Tipps", tage=2))]},
    {"id": "geraete", "dach": "SWITCHBOT & TUYA", "titel": "SwitchBot & Tuya: Updates, Neuheiten, Preise", "stil": "smarthome",
     "stichwoerter": ["switchbot", "tuya", "smart life", "smartlife"],
     "sperre": ["aktie", "aktienkurs", " stock", "shares", "nyse", "earnings", "quartalszahlen", "kursziel", "analyst"],
     "max_alter": 24 * 14, "max": 10,
     "feeds": [F(gnews("SwitchBot", tage=2)), F(gnews("SwitchBot", "en", tage=2), True),
               F(gnews("SwitchBot Angebot OR Deal OR Preis OR günstiger", tage=2), True),
               F(gnews("SwitchBot Update OR Firmware OR Matter OR neu", tage=2), True),
               F(gnews("Tuya Update OR Neuheit OR Angebot", tage=2), True), F(gnews("Smart Life App Update", tage=2), True),
               F("https://www.mydealz.de/rss/hot", True), F("https://stadt-bremerhaven.de/feed/", True),
               F("https://www.smartdroid.de/feed/", True)]},
    {"id": "solar", "dach": "SOLAR", "titel": "Solar aus Göppingen & Umgebung", "stil": "balkon",
     "stichwoerter": ["balkonkraftwerk", "steckersolar", "solar", "photovoltaik", "pv-anlage", " pv ", "energie",
                      "strom", "klima", "wärmepumpe", "förder", "sonne"],
     "max_alter": 24 * 21,     # regionale Solar-Meldungen sind selten – 3 Wochen zurück
     "feeds": [F(gnews("Balkonkraftwerk Göppingen OR Ebersbach OR Uhingen", tage=2), True),
               F(gnews("Photovoltaik Landkreis Göppingen", tage=2), True), F(gnews("Solar Göppingen", tage=2), True),
               F(gnews("Stadtwerke Göppingen Solar OR Photovoltaik", tage=2), True),
               F(gnews("Energieagentur Landkreis Göppingen", tage=2), True),
               F(gnews("Balkonkraftwerk Esslingen OR Plochingen OR Filstal", tage=2), True),
               F(gnews("Balkonkraftwerk Baden-Württemberg", tage=2)),
               F(gnews("Balkonkraftwerk Erfahrung Ersparnis")), F(gnews("Balkonkraftwerk Tipps Ertrag")),
               F(gnews("Balkonkraftwerk Speicher lohnt sich"))]},
    {"id": "balkon", "dach": "SOLAR", "titel": "Balkonkraftwerk-Angebote", "stil": "balkon",
     "stichwoerter": ["balkonkraftwerk", "balkon-kraftwerk", "steckersolar", "stecker-solar", "mini-pv",
                      "mini-solar", "solarmodul", "solaranlage für den balkon", "balkonsolar", "pv-speicher",
                      "anker solix", "ecoflow", "zendure", "growatt", "hoymiles", "deye", "wechselrichter", "marstek",
                      "solarflow", "solarbank", "ecotracker", "everhome", "apsystems"],
     "feeds": [F(gnews("Balkonkraftwerk Angebot Göppingen OR Esslingen OR Stuttgart", tage=2)),
               F(gnews("Balkonkraftwerk Angebot")), F(gnews("Balkonkraftwerk Deal Preis")),
               F(gnews("Balkonkraftwerk mit Speicher Angebot")), F(gnews("Balkonkraftwerk Test")),
               F(gnews("Zendure SolarFlow Angebot OR Deal OR Preis", tage=2)), F(gnews("EcoFlow Stream Angebot OR Deal OR Preis", tage=2)),
               F(gnews("Marstek Venus Angebot OR Deal OR Preis", tage=2)), F(gnews("Anker SOLIX Solarbank Angebot OR Deal", tage=2)),
               F(gnews("everHome EcoTracker", tage=2)),
               F("https://www.mydealz.de/rss/gruppe/balkonkraftwerk", True),
               F("https://www.mydealz.de/rss/hot", True)]},
    {"id": "lokal", "dach": "HEIMAT", "titel": "Ebersbach & Göppingen", "stil": "welt",
     "max": 5, "vielfalt": True,
     # Aziz 08.12.: Wetterwarnungen (Unwetter, Glätte, Nebel …) für die Heimat bleiben drin – nur allgemeine Wetterberichte nicht
     "sperre": ["tierseuchenkasse", "öffentliche zustellung", "wetter ", "prognose", "blitzer", "stellenangebot", "jobs in", "immobilien", "öffnungszeiten", "veranstaltungskalender",
                "stau ", "verkehrsmeldung", "tankstelle", "spritpreis"],   # die 5 wichtigsten Meldungen aus der Heimat, jedes Thema nur einmal
     "stichwoerter": ["ebersbach", "göppingen", "goeppingen", "uhingen", "faurndau", "eislingen", "filstal", "fils",
                      "reichenbach", "plochingen", "schlierbach", "rechberghausen", "salach", "süßen", "geislingen"],
     "max_alter": 24 * 7,
     "feeds": [F(gnews("Ebersbach an der Fils", tage=2)), F(gnews("Ebersbach Fils", tage=2), True),
               F(gnews("Göppingen", tage=2), True), F(gnews("Landkreis Göppingen", tage=2), True),
               F(gnews("Uhingen OR Eislingen OR Faurndau OR Filstal", tage=2), True)]},
    {"id": "neuheiten", "dach": "NEU AUF DEM MARKT", "titel": "Hightech-Neuheiten: TV, Beamer & Gadgets (CES 2027)", "stil": "tv",
     "max": 12, "vielfalt": True,
     "stichwoerter": ["neu", "neuheit", "vorgestellt", "präsentiert", "kommt", "launch", "unveil", "announce", "ces", "2027",
                      "erste", "first", "neue", "new"],
     "muss": [" tv ", " tv-", " tvs", "fernseh", "beamer", "projektor", "projector", "oled", "mini-led", "micro-led", "rgb-led",
              "soundbar", "gadget", "kopfhörer", "headphone", "smartphone", "laptop", "notebook", "roboter", "saugroboter",
              "smart glasses", "vr-brille", "smartwatch", "smart home"],
     "sperre": ["aktie", "shares", "stock", "börse", "konferenz", "keynote-sprecher", "agentur", "marketing", "werbung", "k-pop"],
     "feeds": [F(gnews("CES 2027", tage=2), True), F(gnews("CES 2027 TV OR projector OR gadget", "en", tage=2), True),
               F(gnews("neuer Fernseher OR Beamer vorgestellt", tage=2), True), F(gnews("Neuheit 2027 Fernseher OR Beamer OR Gadget", tage=2), True),
               F("https://www.heise.de/rss/heise-atom.xml", True), F("https://rss.golem.de/rss.php?feed=RSS2.0", True),
               F("https://www.areadvd.de/feed/", True), F("https://stadt-bremerhaven.de/feed/", True)]},
    {"id": "tv", "dach": "BEAMER & TV", "titel": "Beamer, Fernseher & Heimkino", "stil": "tv",
     "stichwoerter": ["beamer", "projektor", "projector", "fernseher", " tv", "tv-", "oled", "qled", "mini-led",
                      "micro-led", "heimkino", "soundbar", "fire tv", "google tv", "streaming-stick", "hdmi",
                      "dolby vision", "television"],
     "feeds": [F(gnews("Beamer")), F(gnews("Fernseher OLED neu")), F(gnews("Heimkino Projektor")),
               F(gnews("4K projector", "en"), True), F("https://www.areadvd.de/feed/", True),
               F("https://stadt-bremerhaven.de/feed/", True)]},
    {"id": "tvpi", "dach": "HEIMKINO-BASTLER", "titel": "Raspberry Pi fürs Heimkino: Projekte", "stil": "tv",
     "stichwoerter": ["kodi", "libreelec", "osmc", "plex", "jellyfin", "beamer", "projector", "projektor", "fernseh",
                      "mediacenter", "media center", "media player", "heimkino", "home theater", "ambilight", "hyperion",
                      "fernbedienung", "smart tv", "android tv", "tv-box", "tv box", "television"],
     "muss": ["raspberry", "kodi", "libreelec", "osmc", "hyperion", "ambilight"],
     "max_alter": 24 * 21, "max": 10,
     "feeds": [F(gnews("Raspberry Pi Kodi OR LibreELEC OR Mediacenter OR Ambilight", tage=2), True),
               F(gnews("Raspberry Pi Beamer OR Fernseher Projekt", tage=2), True),
               F(gnews("Raspberry Pi media center OR projector OR Ambilight OR Hyperion project", "en", tage=2), True),
               F("https://hackaday.com/blog/feed/", True), F("https://dev.to/feed/tag/raspberrypi", True),
               F(gnews("Kodi OR LibreELEC Update", tage=2), True)]},
    {"id": "angebote", "dach": "ANGEBOTE", "titel": "Technik-Angebote: Filament, Smart Home, Beamer & TV-Zubehör", "stil": "digital",
     # Aziz 08.12. (per Sprache): „Angebote der Woche – hört sich gut an, machen wir auch“
     "max": 10, "vielfalt": True,
     "stichwoerter": ["angebot", "deal", "rabatt", "bestpreis", "tiefstpreis", "reduziert", "günstig", "€", "euro", "prozent", "%",
                      "black friday", "cyber monday", "sale", "gutschein", "coupon"],
     "muss": ["filament", "bambu", "3d-drucker", "3d drucker", "3d printer", "smart home", "smarthome", "tuya", "switchbot", "shelly",
              "zigbee", "home assistant", "beamer", "projektor", "projector", "fire tv", "google tv", "android tv", "chromecast",
              "nvidia shield", "raspberry pi", "echo dot", "echo show", "steckdose", "thermostat", "saugroboter"],
     "sperre": ["balkonkraftwerk", "creami", "aktie", "kursziel"],
     "feeds": [F("https://www.mydealz.de/rss/hot", True),
               F(gnews("Bambu Lab Filament Angebot OR Deal OR Rabatt", tage=3), True),
               F(gnews("3D-Drucker Angebot OR Deal Bambu OR Creality OR Prusa", tage=3), True),
               F(gnews("Smart Home Angebot Shelly OR SwitchBot OR Tuya OR Zigbee", tage=3), True),
               F(gnews("Beamer Angebot OR Deal OR Tiefstpreis", tage=3), True),
               F(gnews("Fire TV Stick OR Google TV Streamer OR Nvidia Shield Angebot", tage=3), True),
               F(gnews("Echo Dot OR Echo Show Angebot Tiefstpreis", tage=3), True)]},
    {"id": "tvlook", "dach": "TV-LOOK", "titel": "Neuer Look für den Fernseher: Launcher, weniger Werbung, mehr Ordnung", "stil": "tv",
     "max": 8, "vielfalt": True, "max_alter": 24 * 21,
     "stichwoerter": ["launcher", "werbung", "ads", "ad-free", "werbefrei", "startseite", "home screen", "debloat", "google tv",
                      "android tv", "fire tv", "apple tv", "projectivy", "flauncher"],
     "muss": ["launcher", "werbung", "werbefrei", "ads ", "ad-free", "home screen", "startseite", "debloat", "projectivy", "flauncher"],
     "feeds": [F(gnews("Android TV OR Google TV Launcher ohne Werbung OR Projectivy", tage=21), True),
               F(gnews("Google TV launcher ads remove OR Projectivy OR FLauncher", "en", tage=21), True),
               F(gnews("Fire TV Werbung entfernen OR Startseite anpassen", tage=21), True),
               F(gnews("Fire TV launcher ads OR home screen custom", "en", tage=21), True),
               F("https://www.xda-developers.com/feed/", True), F("https://www.androidpolice.com/feed/", True)]},
    {"id": "creami", "dach": "SOFTEIS", "titel": "Ninja CREAMi Scoop & Swirl: Neues, Rezepte, Zubehör-Angebote", "stil": "creami",
     "stichwoerter": ["creami", "swirl", "softeis", "soft serve", "soft-serve", "eismaschine", "ice cream maker", "frozen yogurt"],
     "max_alter": 24 * 30, "max": 10, "vielfalt": True,
     "muss": ["creami", "softeis", "soft serve", "soft-serve"],
     # Maschine ist schon da: Angebote (mit Preis) nur für Zubehör
     "angebot_nur": ["zubehör", "becher", "ersatzbecher", "pint", "tub", "deckel", "lid", "behälter", "container",
                     "paddle", "messer", "klinge", "düse", "nozzle", "ersatzteil", "accessory", "accessories", "set"],
     "feeds": [F(gnews("Ninja Creami Swirl", tage=2)), F(gnews("Ninja Creami Rezept", tage=2), True),
               F(gnews("Ninja Creami Zubehör OR Ersatzbecher OR Becher Angebot", tage=2), True),
               F(gnews("Ninja Creami Swirl Becher OR Zubehör", tage=2), True),
               F(gnews("Ninja Creami pints OR accessories deal", "en", tage=2), True),
               F(gnews("Ninja Swirl Creami soft serve recipe OR tips", "en", tage=2), True),
               F(gnews("Ninja Creami Softeis Tipps", tage=2), True),
               F("https://www.mydealz.de/rss/hot", True)]},
    # ── WISSEN & ZUKUNFT ──
    # Aziz 24.12.: Lifestyle unter Gesundheit – Haarausfall, Sexualität, Magen: täglich aus Gentherapie und Medizin
    # (dazu Beitrag des Tages und Fachstudien aus lifestyle.py)
    {"id": "haare", "dach": "HAARAUSFALL", "titel": "Haarausfall: Neues aus Medizin & Gentherapie", "stil": "forschung",
     "max": 9, "vielfalt": True, "max_alter_selten": 24 * 14, "vielfalt_egal": MEDIZIN_EGAL,
     "stichwoerter": ["haarausfall", "alopezie", "alopecia", "hair loss", "haarwuchs", "hair growth", "hair regrowth", "haarfollikel",
                      "hair follicle", "haarwurzel", "minoxidil", "finasterid", "baldness", "glatze"],
     "muss": MEDIZIN_MUSS,
     "sperre": WERBUNG_SPERRE + ["haartransplantation", "hair transplant", "john cena", "red light therapy device", "perücke", "shampoo"],
     "feeds": [F(gnews("Haarausfall Studie OR Forschung OR Wirkstoff OR Medikament", tage=14), True),
               F(gnews("Alopezie Therapie OR Zulassung", tage=14), True),
               F(gnews("hair loss gene therapy OR \"stem cells\" OR siRNA OR CRISPR", "en", tage=14), True),
               F(gnews("alopecia trial OR FDA OR treatment", "en", tage=7), True)]},
    {"id": "sexualitaet", "dach": "SEXUALITÄT", "titel": "Sexualität: Neues aus Medizin & Gentherapie", "stil": "forschung",
     "max": 9, "vielfalt": True, "max_alter_selten": 24 * 14, "nur_rubrik": True, "vielfalt_egal": MEDIZIN_EGAL,
     "stichwoerter": ["erektion", "erectile", "impotenz", "potenzmittel", "potenzprobleme", "libido", "samenerguss", "ejaculation",
                      "sexuelle gesundheit", "sexualmedizin", "sexual health", "sexual function", "sexual dysfunction", "sexual desire", "testosteron",
                      "genitalherpes", "genital herpes", "geschlechtskrankheit", "hiv-prophylaxe", "hiv prevention"],
     "muss": MEDIZIN_MUSS,
     "sperre": WERBUNG_SPERRE + ["porno", "porn", "missbrauch", "abuse", "vergewalt", "rape", "assault", "sextoy", "sex toy", "doping", "gummies"],
     "feeds": [F(gnews("Erektionsstörung OR Erektionsprobleme Studie OR Therapie OR Medikament", tage=14), True),
               F(gnews("Libido OR Testosteron Studie OR Forschung OR Arzt", tage=14), True),
               F(gnews("sexuelle Gesundheit Medizin OR Studie", tage=14), True),
               F(gnews("erectile dysfunction gene therapy OR \"stem cell\" OR trial OR study", "en", tage=14), True),
               F(gnews("low libido OR \"sexual dysfunction\" treatment OR study", "en", tage=7), True)]},
    {"id": "magen", "dach": "MAGEN & DARM", "titel": "Magen & Darm: Neues aus Medizin & Gentherapie", "stil": "forschung",
     "max": 9, "vielfalt": True, "max_alter_selten": 24 * 14, "vielfalt_egal": MEDIZIN_EGAL,
     "stichwoerter": [" magen ", "magen-", "magenschmerz", "magenkrebs", "magenproblem", "magenschleimhaut", "magengeschwür", "magensäure",
                      "gastritis", "reflux", "sodbrennen", "helicobacter", "h. pylori", "reizdarm", "reizmagen", "irritable bowel", "heartburn",
                      "gastric cancer", "stomach cancer", "stomach ulcer", "colitis", "crohn", "zöliakie", "celiac", "coeliac"],
     "muss": MEDIZIN_MUSS, "sperre": WERBUNG_SPERRE,
     "feeds": [F(gnews("Magen Studie OR Therapie OR Forschung", tage=7), True),
               F(gnews("Sodbrennen OR Reflux OR Gastritis OR Reizdarm", tage=7), True),
               F(gnews("Helicobacter OR Magenkrebs OR Zöliakie Therapie OR Studie", tage=14), True),
               F(gnews("gastric cancer gene therapy OR \"CAR-T\" OR CRISPR", "en", tage=14), True),
               F(gnews("reflux OR gastritis OR \"irritable bowel\" OR celiac new treatment OR trial", "en", tage=7), True)]},
    {"id": "kimedizin", "dach": "KI & MEDIZIN", "titel": "Was sich in der Medizin dank KI tut", "stil": "forschung",
     "max": 12, "vielfalt": True, "max_alter": 24 * 14,
     "stichwoerter": [" ki ", "ki-", "künstliche intelligenz", " ai ", "ai-", "artificial intelligence", "machine learning",
                      "deep learning", "algorithm", "algorithmus", "neural", "llm", "chatbot", "alphafold"],
     "muss": ["medizin", "medical", "medicine", "klinik", "clinic", "patient", "diagnos", "krebs", "cancer", "therap", "arzt",
              "doctor", "radiolog", "medikament", "drug", "protein", "krankenhaus", "hospital", "gesundheit", "health", "pflege"],
     "feeds": [F(gnews("KI Medizin Durchbruch OR Diagnose OR Studie", tage=2), True),
               F(gnews("künstliche Intelligenz Krebs OR Arzt OR Klinik", tage=2), True),
               F(gnews("AI medicine breakthrough OR diagnosis OR \"drug discovery\"", "en", tage=2), True),
               F(gnews("AI cancer detection OR AlphaFold OR clinical trial AI", "en", tage=2), True),
               F("https://www.aerzteblatt.de/rss/news.asp", True), F("https://the-decoder.de/feed/", True),
               F("https://www.sciencedaily.com/rss/computers_math/artificial_intelligence.xml", True)]},
    {"id": "diabetes", "dach": "DIABETES", "titel": "Diabetes Typ 2: Forschung, Zulassungen, Erfolge", "stil": "forschung",
     "stichwoerter": ["diabetes", "insulin", "glp-1", "semaglutid", "tirzepatid", "orforglipron", "retatrutid", "blutzucker",
                      "hba1c", "betazell", "beta cell", "glucose", "glukose", "metformin", "sglt2"],
     "max_alter": 24 * 30, "max": 10, "vielfalt": True,
     "feeds": [F(gnews("Diabetes Typ 2 Studie OR Forschung", tage=2), True),
               F(gnews("Diabetes Medikament Zulassung OR zugelassen", tage=2), True),
               F(gnews("Diabetes Durchbruch OR Heilung OR Betazellen", tage=2), True),
               F(gnews("FDA approves diabetes OR EMA diabetes approval", "en", tage=2), True),
               F(gnews("type 2 diabetes breakthrough OR remission OR trial results", "en", tage=2), True),
               F("https://www.sciencedaily.com/rss/health_medicine/diabetes.xml"),
               F("https://www.aerzteblatt.de/rss/news.asp", True)]},
    {"id": "gesundheit", "dach": "GESUNDHEIT", "titel": "Usher 1B, Rheuma & Gesundheit", "stil": "forschung",
     "stichwoerter": ["diabetes", "insulin", "glp-1", "semaglutid", "tirzepatid", "blutzucker", "usher", "myo7a",
                      "retinitis", "netzhaut", "rheuma", "rheumato", "arthritis", "gelenk", "gentherapie", "gene therapy"],
     "max_alter": 24 * 30,
     "feeds": [F(gnews("Usher-Syndrom", tage=2), True),
               F(gnews("Usher syndrome gene therapy OR MYO7A OR \"Usher 1B\"", "en", tage=2), True),
               F(gnews("Rheuma neue Therapie OR Medikament OR Studie", tage=2)),
               F(gnews("rheumatoid arthritis new treatment OR trial", "en", tage=2), True),
               F("https://www.aerzteblatt.de/rss/news.asp", True)]},
    {"id": "forschung", "dach": "MEDIZIN", "titel": "Forschung & Gentherapie", "stil": "forschung",
     "stichwoerter": [],
     "feeds": [F(gnews("Gentherapie")), F(gnews("CRISPR")),
               F("https://medicalxpress.com/rss-feed/genetics-news/"),
               F("https://www.spektrum.de/alias/rss/spektrum-de-rss-feed/996406"),
               F("https://www.scinexx.de/feed/"),
               F("https://www.deutschlandfunk.de/forschung-aktuell-100.rss")]},
    {"id": "technik", "dach": "TECHNIK", "titel": "Technik & Erfindungen", "stil": "technik",
     "stichwoerter": [],
     "feeds": [F("https://rss.golem.de/rss.php?feed=RSS2.0"), F("https://t3n.de/rss.xml"),
               F("https://newatlas.com/index.rss"), F("https://www.ingenieur.de/feed/"),
               F(gnews("Erfindung"))]},
    # Aziz 08.12.: Erfindungen von Privatleuten, weltweit – Höhle der Löwen, Shark Tank, Dragons' Den, Kickstarter
    {"id": "erfinder", "dach": "ERFINDER", "titel": "Erfinder & Gründer: Höhle der Löwen, Shark Tank & Co. – innovativ aus aller Welt",
     "stil": "technik", "max": 12, "vielfalt": True, "max_alter": 24 * 7,
     "stichwoerter": ["höhle der löwen", "dhdl", "shark tank", "dragons' den", "dragons den", "erfind", "invent", "gründer", "startup",
                      "kickstarter", "crowdfunding", "idee", "innovation", "innovativ", "patent", "prototyp"],
     "muss": ["höhle der löwen", "dhdl", "shark tank", "dragons", "erfind", "invent", "kickstarter", "crowdfunding", "innovation",
              "innovativ", "prototyp", "patent"],
     "sperre": ["aktie", "shares", "stock", "börse", "kursziel"],
     "feeds": [F(gnews("Höhle der Löwen", tage=7), True), F(gnews("Höhle der Löwen Produkt OR Erfindung OR Deal", tage=7), True),
               F(gnews("Shark Tank product OR invention OR deal", "en", tage=7), True),
               F(gnews("Dragons' Den invention OR product", "en", tage=7), True),
               F(gnews("Erfinder Privatperson neue Erfindung", tage=7), True),
               F(gnews("innovative invention 2026 OR clever invention", "en", tage=7), True),
               F(gnews("Kickstarter innovative gadget OR invention", "en", tage=7), True),
               F("https://newatlas.com/index.rss", True), F("https://www.trendsderzukunft.de/feed/", True)]},
    # Aziz 08.12.: Tipps für seine Bandgalvanik (Inhalte aus galvanik.py) – dazu Meldungen aus der Branche
    {"id": "galvanik", "dach": "BANDGALVANIK", "titel": "Bandgalvanik: Tipp des Tages & Neues aus der Galvanotechnik", "stil": "technik",
     "max": 8, "vielfalt": True,
     "stichwoerter": ["galvan", "plating", "electroplat", "beschicht", "vernickel", "vergold", "verzinn", "oberflächentechnik",
                      "reel-to-reel", "band", "connector", "steckverbinder"],
     "muss": ["galvan", "plating", "electroplat", "oberflächentechnik", "beschichtung", "vernickel", "vergold", "verzinn", "surface finishing"],
     "sperre": ["aktie", "shares", "stock", "börse", "kursziel", "zinkpreis", "zinnpreis", "metallpreis", "market size", "markt für",
                "marktgröße", "cagr", "prognosezeitraum", "forecast period", "market report", "marktbericht", "openpr"],
     "max_alter_selten": 24 * 7,      # Galvanik-Meldungen sind selten – bis 7 Tage alt, jede steht trotzdem nur einen Tag
     "feeds": [F(gnews("Galvanotechnik", tage=7), True), F(gnews("Galvanik", tage=7), True),
               F(gnews("Oberflächentechnik Neuheit OR Innovation", tage=7), True),
               F(gnews("Galvanik Steckverbinder OR Kontakte OR Bandgalvanik", tage=7), True),
               F(gnews("vergolden OR vernickeln OR verzinnen Industrie", tage=7), True),
               F(gnews("Galvanik Abwasser OR Energie sparen OR Rückgewinnung", tage=7), True),
               F(gnews("electroplating", "en", tage=7), True),
               F(gnews("plating technology new OR innovation OR breakthrough", "en", tage=7), True),
               F(gnews("surface finishing electroplating connector OR reel-to-reel", "en", tage=7), True),
               F(gnews("gold plating OR nickel plating OR tin plating research", "en", tage=7), True)]},
    {"id": "visionen", "dach": "ZUKUNFT", "titel": "Visionen – morgen ist heute", "stil": "visionen",
     "stichwoerter": ["zukunft", "raumfahrt", "weltraum", "mars", "mond", "rakete", "fusion", "roboter",
                      "quanten", "vision", "durchbruch", "2030", "2040", "2050", "energie"],
     "feeds": [F("https://www.trendsderzukunft.de/feed/"), F("https://www.raumfahrer.net/feed/"),
               F("https://www.futurezone.de/feed/", True),
               F(gnews("Zukunftstechnologie")), F(gnews("Kernfusion"))]},
]

# Schöne Quellennamen (nach Internetadresse des Feeds)
QUELLEN = {"fotomac": "Fotomaç", "aspor": "A Spor", "hurriyet": "Hürriyet", "haberturk": "Habertürk",
           "sabah": "Sabah", "sportschau": "Sportschau", "kicker": "kicker", "boxingnews24": "Boxing News 24",
           "badlefthook": "Bad Left Hook", "the-decoder": "The Decoder", "t3n": "t3n", "heise": "heise online",
           "tagesschau": "tagesschau", "dw.com": "Deutsche Welle", "medicalxpress": "Medical Xpress",
           "spektrum": "Spektrum", "scinexx": "scinexx", "deutschlandfunk": "Deutschlandfunk",
           "golem": "Golem", "newatlas": "New Atlas", "ingenieur.de": "ingenieur.de",
           "trendsderzukunft": "Trends der Zukunft", "raumfahrer": "Raumfahrer.net", "futurezone": "Futurezone",
           "bbci": "BBC Sport", "simonwillison": "Simon Willison", "reddit.com/r/ClaudeAI": "r/ClaudeAI",
           "home-assistant.io": "Home Assistant", "stadt-bremerhaven": "Caschys Blog", "smartdroid": "smartdroid",
           "aerzteblatt": "Ärzteblatt", "areadvd": "AREA DVD", "flatpanelshd": "FlatpanelsHD", "dev.to": "DEV Community",
           "reddit.com/r/ClaudeCode": "r/ClaudeCode", "r/homeassistant": "r/homeassistant",
           "hackaday": "Hackaday", "formel1.de": "Formel1.de", "n-tv.de": "n-tv", "dev.to/feed/tag/vibecoding": "DEV · Vibe Coding", "sciencedaily": "ScienceDaily", "xda-developers": "XDA", "howtogeek": "How-To Geek", "raspberrypi.com": "Raspberry Pi News", "hnrss": "Hacker News · Show HN", "community.home-assistant.io": "Home-Assistant-Forum", "lobste.rs": "Lobsters", "makezine": "Make:", "heise.de/make": "Make (heise)", "smarthomescene": "SmartHomeScene", "mydealz": "mydealz", "anthropics/claude-code": "Claude Code (GitHub)"}

# YouTube-Kanäle von Tüftlern und KI-Bastlern (Handle ohne @). Neue Kanäle einfach hier ergänzen.
YOUTUBE_TUEFTLER = ["AndreasSpiess", "GreatScottLab", "JeffGeerling", "DroneBotWorkshop", "WorthMaking", "TechnikTueftler"]

# Reihenfolge der Rubriken auf der Webseite
WEB_REIHENFOLGE = ["lokal", "welt", "technik", "erfinder", "visionen", "galvanik", "druck3d", "kineu", "prompts", "kialltag", "appbau", "werkstatt", "claudesmart",
                   "claude", "ki", "nachgebaut", "community", "tueftler",
                   "solar", "balkon", "claudesmart", "geraete", "smartideen", "smarthome", "neuheiten", "tv", "tvlook", "tvpi", "angebote", "diabetes", "kimedizin", "gesundheit", "forschung", "magen", "haare", "sexualitaet",
                   "creami", "gs", "bundesliga", "formel1", "europa", "national", "boxen"]

# Aufbau der PDF-Zeitung: Seite 1 = Titelseite, danach je Seite eine oder zwei Rubriken
PDF_SEITEN = [["lokal", "welt"], ["technik", "visionen"], ["erfinder"], ["galvanik"], ["druck3d"], ["kineu", "prompts"], ["kialltag", "appbau"],
              ["werkstatt"], ["claudesmart", "claude", "ki"], ["nachgebaut", "community"], ["tueftler"],
              ["solar", "balkon"], ["geraete", "smartideen", "smarthome"], ["neuheiten", "tv", "tvpi"], ["tvlook", "angebote"], ["diabetes", "kimedizin"], ["gesundheit", "forschung"], ["magen", "haare", "sexualitaet"],
              ["creami"], ["gs"], ["bundesliga"], ["europa", "formel1", "national", "boxen"]]

SPRUECHE = [  # Sprichwörter (gemeinfrei)
    "Damlaya damlaya göl olur. – Tropfen für Tropfen wird ein See.",
    "Übung macht den Meister.",
    "Sabrın sonu selamettir. – Am Ende der Geduld wartet das Glück.",
    "Wer nicht wagt, der nicht gewinnt.",
    "Bin bilsen de bir bilene danış. – Weißt du tausend Dinge, frag trotzdem einen, der es weiß.",
    "Steter Tropfen höhlt den Stein.",
    "Ağaç yaşken eğilir. – Den Baum biegt man, solange er jung ist.",
    "Morgenstund hat Gold im Mund.",
    "Ne ekersen onu biçersin. – Was du säst, das erntest du.",
    "Aller Anfang ist schwer.",
]

# ════════════════════════════════════════════════════════════════════
#  FEEDS LADEN & LESEN
# ════════════════════════════════════════════════════════════════════

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36 MorgenKnaller/1.1"


def laden(url: str, max_bytes: int = 0):
    url = urllib.parse.quote(url, safe=":/?&=%#+,;@~!$'()*[]")   # Umlaute in Adressen
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*",
                                               "Accept-Language": "de,en;q=0.8,tr;q=0.6"})
    with urllib.request.urlopen(req, timeout=TIMEOUT_SEKUNDEN) as r:
        daten = r.read(max_bytes) if max_bytes else r.read()
        return daten, r.headers.get("Content-Type", ""), r.geturl()


def lokal(tag: str) -> str:
    return tag.rsplit("}", 1)[-1].lower() if isinstance(tag, str) else ""


def kind(el, *namen):
    for c in el:
        if lokal(c.tag) in namen:
            return c
    return None


def text_von(el, *namen) -> str:
    c = kind(el, *namen)
    return (c.text or "").strip() if c is not None and c.text else ""


TAG_RE = re.compile(r"<[^>]+>")


def saeubern(s: str) -> str:
    s = html.unescape(TAG_RE.sub(" ", s or ""))
    return re.sub(r"\s+", " ", s).strip()


def datum_lesen(s: str):
    if not s:
        return None
    s = s.strip()
    try:
        d = email.utils.parsedate_to_datetime(s)
    except (TypeError, ValueError, IndexError):
        d = None
    if d is None:
        try:
            d = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
        except ValueError:
            return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=dt.timezone.utc)
    return d


def bild_finden(item, roh_html: str) -> str:
    for c in item.iter():
        t = lokal(c.tag)
        if t in ("content", "thumbnail") and c.get("url"):
            typ = c.get("type", "") or c.get("medium", "")
            if not typ or "image" in typ:
                return c.get("url")
        if t == "enclosure" and "image" in (c.get("type") or "") and c.get("url"):
            return c.get("url")
    m = re.search(r'<img[^>]+src=["\']([^"\']+)', roh_html or "")
    return html.unescape(m.group(1)) if m else ""


def xml_parsen(daten: bytes):
    try:
        return ET.fromstring(daten)
    except ET.ParseError:
        # HTML-Entities wie &nbsp; reparieren, die XML nicht kennt
        t = daten.decode("utf-8", errors="replace").lstrip("\ufeff \r\n\t")
        t = re.sub(r"&(?!(amp|lt|gt|quot|apos|#\d+|#x[0-9a-fA-F]+);)([a-zA-Z]+);",
                   lambda m: html.escape(html.unescape(m.group(0))), t)
        return ET.fromstring(t.encode("utf-8"))


def feed_lesen(daten: bytes, feed_url: str):
    root = xml_parsen(daten)
    feed_titel = ""
    ch = kind(root, "channel")
    if ch is not None:
        feed_titel = text_von(ch, "title")
    elif lokal(root.tag) == "feed":
        feed_titel = text_von(root, "title")
    artikel = []
    for item in root.iter():
        if lokal(item.tag) not in ("item", "entry"):
            continue
        titel = saeubern(text_von(item, "title"))
        if not titel:
            continue
        link = text_von(item, "link")
        if not link:
            for c in item:
                if lokal(c.tag) == "link" and c.get("href") and c.get("rel", "alternate") == "alternate":
                    link = c.get("href")
                    break
        roh = text_von(item, "encoded") or text_von(item, "description") or \
            text_von(item, "summary") or text_von(item, "content")
        datum = datum_lesen(text_von(item, "pubdate", "published", "updated", "date"))
        quelle = text_von(item, "source") or feed_titel
        if "news.google.com" in feed_url and " - " in titel:   # "Schlagzeile - Quelle"
            titel, quelle = titel.rsplit(" - ", 1)
        elif "youtube.com/feeds" in feed_url:                  # YouTube-Kanal: Kanalname als Quelle
            quelle = f"YouTube · {feed_titel}"
            if not roh:
                roh = next((saeubern(x.text or "") for x in item.iter() if lokal(x.tag) == "description"), "")
        else:
            quelle = next((n for k, n in QUELLEN.items() if k in feed_url), "") or \
                re.split(r"\s+[-–|:]\s+", quelle.strip(" -–|"))[0]
        teaser = saeubern(roh)
        if "hnrss.org" in feed_url:
            titel = re.sub(r"^(Show|Launch) HN:\s*", "", titel)
            teaser = re.sub(r"(Article URL|Comments URL|Points|# Comments):\s*\S+", " ", teaser).strip()
        if teaser.lower().startswith(titel.lower()[:40]) or len(teaser) < 25:
            teaser = ""          # Google News wiederholt nur den Titel
        artikel.append({"titel": titel.strip(), "link": link.strip(), "teaser": teaser,
                        "datum": datum, "quelle": saeubern(quelle), "bild": bild_finden(item, roh)})
    return artikel


# ════════════════════════════════════════════════════════════════════
#  SORTIEREN, FILTERN, DOPPELTE RAUS
# ════════════════════════════════════════════════════════════════════

def schluessel(titel: str) -> str:
    titel = re.sub(r"^\s*-?\d+°\s*-\s*", "", titel)          # mydealz-Temperatur ("189° - ") ignorieren
    t = re.sub(r"[^a-z0-9äöüßçğışö ]", "", titel.lower())
    return re.sub(r"\s+", " ", t)[:70]


def punkte(a: dict, jetzt: dt.datetime) -> float:
    p = 0.0
    if a["datum"]:
        stunden = (jetzt - a["datum"]).total_seconds() / 3600
        p += max(0.0, 10 - stunden / 3)        # frisch = mehr Punkte
    text = f" {a['titel']} {a['teaser']} ".lower()
    p += sum(w for k, w in FAVORITEN.items() if k in text)
    if a["bild"]:
        p += 1.5
    if a.get("neu"):
        p += 2
    if a.get("stadt"):          # Mitteilungen der Stadt Ebersbach
        p += 9
    if a.get("studie"):         # Fachstudien sind nie ganz frisch, sollen aber jeden Tag dabei sein
        p += 8
    return p


def status_laden() -> dict:
    try:
        return json.loads(STATUS_DATEI.read_text("utf-8"))
    except (OSError, ValueError):
        return {}


def status_speichern(status: dict, jetzt: dt.datetime):
    grenze = (jetzt - dt.timedelta(days=45)).timestamp()
    status = {k: v for k, v in status.items() if v > grenze}
    try:
        STATUS_DATEI.write_text(json.dumps(status), "utf-8")
    except OSError:
        pass


def youtube_feeds_ergaenzen():
    """Wandelt die YouTube-Handles der Tüftler in RSS-Feeds um (Kanal-IDs werden in youtube_ids.json gemerkt)."""
    pfad = BASIS / "youtube_ids.json"
    try:
        ids = {k: v for k, v in json.loads(pfad.read_text("utf-8")).items() if v}
    except Exception:
        ids = {}
    r = next((x for x in RESSORTS if x["id"] == "tueftler"), None)
    if not r:
        return
    for h in YOUTUBE_TUEFTLER:
        if h not in ids:
            try:
                req = urllib.request.Request(f"https://www.youtube.com/@{h}?hl=de", headers={
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36",
                    "Accept-Language": "de-DE,de;q=0.9", "Cookie": "CONSENT=YES+cb; SOCS=CAI"})
                with urllib.request.urlopen(req, timeout=20) as antwort:
                    seite = antwort.read(1_500_000).decode("utf-8", "replace")
                m = (re.search(r'feeds/videos\.xml\?channel_id=(UC[\w-]{22})', seite)
                     or re.search(r'"(?:externalId|channelId|browseId)":"(UC[\w-]{22})"', seite)
                     or re.search(r'youtube\.com/channel/(UC[\w-]{22})', seite))
                ids[h] = m.group(1) if m else ""
                if not m:
                    print(f"  YouTube @{h}: keine Kanal-ID gefunden ({antwort.geturl()[:60]})")
            except Exception as ex:
                print(f"  YouTube @{h}: {type(ex).__name__} {getattr(ex, 'code', '')}")
                continue        # später nochmal versuchen
        if ids.get(h):
            r["feeds"].append(F(f"https://www.youtube.com/feeds/videos.xml?channel_id={ids[h]}"))
    try:
        pfad.write_text(json.dumps({k: v for k, v in ids.items() if v}, indent=1), "utf-8")
    except OSError:
        pass
    print(f"  YouTube-Tüftler: {sum(1 for h in YOUTUBE_TUEFTLER if ids.get(h))} von {len(YOUTUBE_TUEFTLER)} Kanälen gefunden")


def vielfalt(liste, ortsnamen):
    """Überspringt Meldungen, die mit einer schon gewählten 2 Wörter oder 1 langes Wort (Name, Thema) teilen."""
    weg = {w.strip() for w in ortsnamen} | {"nach", "nicht", "gegen", "beim", "über", "eine", "einen", "einem", "einer",
                                             "dass", "werden", "wird", "sind", "frisch", "video", "highlights", "news"}
    def woerter(a):
        t = a["titel"].lower()
        w = {x for x in re.findall(r"[a-zäöüß]{4,}", t) if x not in weg}
        if any(k in t for k in ("frisch auf", "handball", "hbl", "fußball", "bundesliga", "oberliga", "regionalliga", "spieltag")):
            w.add("#sportthema")                  # Sport bekommt höchstens einen Platz
        return w
    out, gesehen = [], []
    for a in liste:
        w = woerter(a)
        if any(len(w & g) >= 2 or any(len(x) >= 6 for x in w & g) for g in gesehen):
            continue
        out.append(a); gesehen.append(w)
    return out


def studien_holen(rid: str, status: dict, jetzt: dt.datetime):
    """Neue Fachstudien von Europe PMC. Liefert nur so viele, wie gezeigt werden, damit für die nächsten Tage welche übrig bleiben."""
    out, gewaehlt = [], set()
    von, bis = (jetzt - dt.timedelta(days=120)).date(), jetzt.date()
    for art, suche, anzahl in lifestyle.STUDIEN[rid]:
        q = f"{suche} AND FIRST_PDATE:[{von} TO {bis}] NOT SRC:PPR NOT TITLE:protocol NOT TITLE:retracted NOT TITLE:hematopoietic NOT TITLE:haematopoietic NOT TITLE:chemotherapy NOT TITLE:correction NOT TITLE:corrigendum NOT TITLE:erratum sort_date:y"
        url = ("https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&pageSize=60&query="
               + urllib.parse.quote(q, safe=""))
        n = 0
        for x in json.loads(laden(url)[0].decode("utf-8")).get("resultList", {}).get("result", []):
            titel, text = (saeubern(saeubern(x.get(f))) for f in ("title", "abstractText"))      # doppelt: Tags sind teils maskiert
            titel = titel.rstrip(".")
            k = schluessel(titel)
            h = hashlib.sha1(k.encode()).hexdigest()[:16]
            if not text or not x.get("doi") or k in gewaehlt:
                continue
            if h in status and jetzt.timestamp() - status[h] > MAX_GEZEIGT_STUNDEN * 3600:
                continue                                   # stand schon einen Tag in der Zeitung
            m = re.search(r"\bconclusions?\b\W*(.{60,})", text, re.I)      # das Ergebnis ist wichtiger als die Einleitung
            zeitschrift = ((x.get("journalInfo") or {}).get("journal") or {}).get("title") or "Europe PMC"
            gewaehlt.add(k)
            out.append({"titel": titel, "link": f"https://doi.org/{x['doi']}", "teaser": m.group(1) if m else text,
                        "datum": datum_lesen(x.get("firstPublicationDate")), "quelle": f"{art} · {zeitschrift}", "bild": "", "studie": True})
            n += 1
            if n == anzahl:
                break
    return out


def zeitung_sammeln():
    jetzt = dt.datetime.now(dt.timezone.utc)
    auftraege = [(r, f) for r in RESSORTS for f in r["feeds"]]
    ergebnisse, fehler = {}, []

    def hole(rf):
        r, f = rf
        try:
            daten = laden(f["url"])[0]
        except urllib.error.HTTPError as ex:      # kurzer Aussetzer (z. B. 429/503): einmal wiederholen
            if ex.code not in (429, 500, 502, 503):
                raise
            time.sleep(5)
            daten = laden(f["url"])[0]
        return r["id"], f, feed_lesen(daten, f["url"])

    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        for fut, (r, f) in zip([pool.submit(hole, rf) for rf in auftraege], auftraege):
            try:
                rid, feed, liste = fut.result()
                ergebnisse.setdefault(rid, []).append((feed, liste))
            except Exception as e:  # Feed down? Egal, weiter.
                fehler.append(f"{r['titel']}: {urllib.parse.urlparse(f['url']).netloc} ({type(e).__name__})")

    try:
        ergebnisse.setdefault("lokal", []).insert(0, (F("https://www.ebersbach.de/nachrichten"), stadt_nachrichten()))
    except Exception as ex:
        fehler.append(f"Ebersbach & Göppingen: www.ebersbach.de ({type(ex).__name__})")
    status = status_laden()
    for rid in (lifestyle.STUDIEN if lifestyle else {}):
        try:
            studien = studien_holen(rid, status, jetzt)
            ergebnisse.setdefault(rid, []).append((F("https://europepmc.org"), studien))
            print(f"  Fachstudien {rid}: {len(studien)}")
        except Exception as ex:
            fehler.append(f"Fachstudien {rid}: www.ebi.ac.uk ({type(ex).__name__})")
    gesehen_global = set()
    ausgabe = []
    for r in RESSORTS:
        kandidaten = []
        for feed, liste in ergebnisse.get(r["id"], []):
            for a in liste:
                text = f" {a['titel']} {a['teaser']} ".lower()
                if any(s in text for s in SPERRLISTE) or any(s in text for s in r.get("sperre", [])):
                    continue
                if feed["filtern"] and r["stichwoerter"] and not any(s in text for s in r["stichwoerter"]):
                    continue
                if r.get("muss") and not a.get("studie") and not any(m in text for m in r["muss"]):
                    continue
                if r.get("muss") is MEDIZIN_MUSS and re.search(r"\b(?=\w*[a-z])(?=\w*\d\w*[A-Z]|\w*[A-Z]\w*\d|(?:\w*[A-Z]){3})\w{8,}$", a["titel"]):
                    continue          # gekaperte Seiten hängen Zufallszeichen an die Überschrift
                if r.get("angebot_nur") and (ist_angebot(a) or any(w in text for w in DEAL_WOERTER)) \
                        and not re.search(r"\b(" + "|".join(r["angebot_nur"]) + r")(s|n|e|en|er)?\b", a["titel"].lower()):
                    continue          # z. B. Angebote für die Maschine selbst
                if a["datum"] and not a.get("studie") and (jetzt - a["datum"]).total_seconds() > r.get("max_alter_selten", MAX_ALTER_STUNDEN) * 3600:
                    continue
                kandidaten.append(a)
        auswahl = []
        for a in sorted(kandidaten, key=lambda x: x["datum"] or jetzt, reverse=True):
            k = schluessel(a["titel"])
            if k in gesehen_global:
                continue
            h = hashlib.sha1(k.encode()).hexdigest()[:16]
            if h in status and jetzt.timestamp() - status[h] > MAX_GEZEIGT_STUNDEN * 3600:
                continue          # stand schon einen Tag in der Zeitung (wichtig für Meldungen ohne Datum)
            gesehen_global.add(k)
            a["neu"] = h not in status
            if not r.get("vielfalt_egal"):       # Lifestyle merkt sich nur, was wirklich gezeigt wird (siehe unten)
                status.setdefault(h, jetzt.timestamp())
            a["punkte"] = punkte(a, jetzt)
            auswahl.append(a)
        auswahl.sort(key=lambda x: x["punkte"], reverse=True)
        if r.get("vielfalt"):                       # jedes Thema nur einmal (z. B. nicht 3× dasselbe Spiel)
            auswahl = (vielfalt([a for a in auswahl if not a.get("studie")], r["stichwoerter"] + r.get("vielfalt_egal", []))
                       + [a for a in auswahl if a.get("studie")])      # Fachstudien sind schon ausgewählt
        studien = [a for a in auswahl if a.get("studie")]
        if studien:                                 # verständliche Meldungen zuerst, Fachstudien gleich danach
            news = [a for a in auswahl if not a.get("studie")][:r.get("max", MAX_PRO_RESSORT) - len(studien)]
            auswahl = news[:3] + studien + news[3:]
        ausgabe.append((r, auswahl[:r.get("max", MAX_PRO_RESSORT)]))
        if r.get("vielfalt_egal"):
            for a in ausgabe[-1][1]:
                status.setdefault(hashlib.sha1(schluessel(a["titel"]).encode()).hexdigest()[:16], jetzt.timestamp())
    status_speichern(status, jetzt)
    return ausgabe, fehler


# ════════════════════════════════════════════════════════════════════
#  FOTOS & TEXTE VON DER ARTIKELSEITE ERGÄNZEN
# ════════════════════════════════════════════════════════════════════

def meta_wert(seite: str, *namen) -> str:
    for n in namen:
        for muster in (rf'<meta[^>]+(?:property|name)=["\']{re.escape(n)}["\'][^>]*content=["\']([^"\']+)',
                       rf'<meta[^>]+content=["\']([^"\']+)["\'][^>]*(?:property|name)=["\']{re.escape(n)}["\']'):
            m = re.search(muster, seite, re.I)
            if m:
                return html.unescape(m.group(1)).strip()
    return ""


def google_link_aufloesen(link: str) -> str:
    """Google-News-Weiterleitung -> echte Artikel-Adresse (sonst leerer String)."""
    m = re.search(r"/articles/([^/?#]+)", link)
    if not m:
        return ""
    art_id = m.group(1)
    seite = laden(f"https://news.google.com/rss/articles/{art_id}")[0].decode("utf-8", "replace")
    sg = re.search(r'data-n-a-sg="([^"]+)"', seite)
    ts = re.search(r'data-n-a-ts="([^"]+)"', seite)
    if not (sg and ts):
        return ""
    anfrage = ["Fbv4je", '["garturlreq",[["X","X",["X","X"],null,null,1,1,"US:en",null,1,null,null,null,'
               'null,null,0,1],"X","X",1,[1,1,1],1,1,null,0,0,null,0],"%s",%s,"%s"]' % (art_id, ts.group(1), sg.group(1))]
    daten = ("f.req=" + urllib.parse.quote(json.dumps([[anfrage]]))).encode()
    req = urllib.request.Request("https://news.google.com/_/DotsSplashUi/data/batchexecute", data=daten,
                                 headers={"User-Agent": UA,
                                          "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8"})
    with urllib.request.urlopen(req, timeout=TIMEOUT_SEKUNDEN) as r:
        antwort = r.read().decode("utf-8", "replace")
    teil = json.loads(antwort.split("\n\n", 1)[1])[:-2]
    url = json.loads(teil[0][2])[1]
    return url if isinstance(url, str) and url.startswith("http") else ""


def anreichern(ausgabe):
    """Holt für Meldungen ohne Foto/Text das Vorschaubild (og:image) und die Kurzbeschreibung."""
    if not FOTOS_SUCHEN:
        return
    offen = [a for _, liste in ausgabe for a in liste
             if (not a["bild"] or not a["teaser"]) and a["link"].startswith("http")]
    # 1) Google-News-Weiterleitungen nacheinander auflösen (Google bremst parallele Anfragen)
    google = [a for a in offen if "news.google.com" in a["link"]]
    ok, leer, erster_fehler = 0, 0, ""
    for i, a in enumerate(google):
        for versuch in (1, 2):
            try:
                echt = google_link_aufloesen(a["link"])
                if echt:
                    a["link"] = echt      # Schlagzeile führt jetzt direkt zum Artikel
                    ok += 1
                else:
                    leer += 1
                break
            except Exception as ex:
                erster_fehler = erster_fehler or f"{type(ex).__name__}: {ex}"[:160]
                time.sleep(4 * versuch)
        time.sleep(0.8)
    if google:
        print(f"  Google-News-Links aufgelöst: {ok}/{len(google)}, ohne Ergebnis: {leer}" + (f" (erster Fehler: {erster_fehler})" if erster_fehler else ""))

    # 2) Artikelseiten parallel nach Foto & Anreißer fragen
    def hole(a):
        if "news.google.com" in a["link"]:
            return a, "", ""
        daten, _, ziel = laden(a["link"], 400_000)
        if "news.google.com" in urllib.parse.urlparse(ziel).netloc:
            return a, "", ""          # Google-News-Weiterleitung ohne echte Artikelseite
        seite = daten.decode("utf-8", errors="replace")
        bild = meta_wert(seite, "og:image", "og:image:url", "twitter:image")
        text = meta_wert(seite, "og:description", "description", "twitter:description")
        return a, urllib.parse.urljoin(ziel, bild) if bild else "", saeubern(text)

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        for fut in concurrent.futures.as_completed([pool.submit(hole, a) for a in offen]):
            try:
                a, bild, text = fut.result()
            except Exception:
                continue
            if bild and not a["bild"]:
                a["bild"] = bild
            if text and not a["teaser"] and not text.lower().startswith(a["titel"].lower()[:40]):
                a["teaser"] = text


MIN_BILDBREITE = 480         # schmalere Fotos wirken auf den großen Karten unscharf


def bildbreite(url: str) -> int:
    """Breite des Fotos in Pixeln (liest nur den Anfang der Datei). 0 = kein lesbares Bild."""
    import io
    from PIL import Image
    daten, _, _ = laden(url, 300_000)
    try:
        return Image.open(io.BytesIO(daten)).width
    except Exception:
        return 0


def bilder_pruefen(ausgabe):
    """Tauscht winzige oder kaputte Vorschaubilder gegen das große Foto der Artikelseite und wirft
    Bilder raus, die bei vielen verschiedenen Meldungen gleich sind (Logos statt Fotos)."""
    try:
        import PIL  # noqa: F401
    except ImportError:
        return
    alle = [a for _, liste in ausgabe for a in liste]
    links = {}
    for a in alle:
        if a["bild"]:
            links.setdefault(a["bild"], set()).add(a["link"])
    logos = {b for b, l in links.items() if len(l) >= 3}
    for a in alle:
        if a["bild"] in logos:
            a["bild"] = ""

    def pruefe(a):
        try:
            breite = bildbreite(a["bild"])
        except Exception:
            return ""                 # Seite sperrt Skripte: Im Browser klappt das Foto oft trotzdem
        if breite >= MIN_BILDBREITE:
            return ""
        if a["link"].startswith("http") and "news.google.com" not in a["link"]:
            try:
                daten, _, ziel = laden(a["link"], 400_000)
                neu = meta_wert(daten.decode("utf-8", errors="replace"), "og:image", "og:image:url", "twitter:image")
                neu = urllib.parse.urljoin(ziel, neu) if neu else ""
                if neu and neu not in logos and bildbreite(neu) > max(breite, 120):
                    a["bild"] = neu
                    return "größer"
            except Exception:
                pass
        return ""                     # unlesbar (z. B. SVG/AVIF) oder klein: der Browser entscheidet

    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
        erg = list(pool.map(pruefe, [a for a in alle if a["bild"].startswith("http")]))
    print(f"  Fotos geprüft: {len(erg)}, durch größere ersetzt: {erg.count('größer')}, Logos entfernt: {len(logos)}")


# ════════════════════════════════════════════════════════════════════
#  ARTIKEL – Claude schreibt aus jeder Meldung einen eigenen Zeitungsartikel
# ════════════════════════════════════════════════════════════════════
# Zwei Wege (bei GitHub jeweils als "Secret" hinterlegen):
#  1. ANTHROPIC_API_KEY       – API-Schlüssel von https://platform.claude.com (Abrechnung pro Nutzung)
#  2. CLAUDE_CODE_OAUTH_TOKEN – läuft über dein Claude-Abo (Pro/Max …); Token lokal mit
#                               "claude setup-token" erzeugen. Nutzt Claude Code (claude -p).
# Ohne beides druckt die Zeitung die Original-Anreißer. Originaltexte werden nur gelesen, nie abgedruckt.

KI_MODELL = os.environ.get("KI_MODELL", "claude-haiku-5-5")
ARTIKEL_PRO_RESSORT = MAX_PRO_RESSORT   # alle Meldungen bekommen einen deutschen Artikel
ARTIKEL_CACHE = BASIS / "artikel_cache.json"

ARTIKEL_ANWEISUNG = """Du bist Redakteur einer deutschen Boulevardzeitung. Schreibe aus der folgenden Meldung einen
eigenständigen Zeitungsartikel auf Deutsch.

Regeln:
- Ausschließlich in eigenen Worten. Übernimm keine Sätze aus der Quelle; höchstens ein kurzes Zitat (unter 15 Wörtern) in Anführungszeichen.
- Nur Fakten aus der Quelle. Nichts erfinden, keine Zahlen, Namen oder Zitate ergänzen. Fehlen Infos, schreib kürzer.
- Ton: lebendig und packend wie Boulevard, aber korrekt und fair. Keine Beleidigungen, keine Übertreibung von Tatsachen.
- Ist die Quelle türkisch oder englisch: auf Deutsch übersetzen und erklären, was für deutsche Leser unklar sein könnte.
- Länge des Artikeltextes: etwa {woerter} Wörter in 3–4 Absätzen. Der Leser soll danach genau wissen, worum es geht: Wer, was, wann, wo, warum.
- Fazit: 1–2 Sätze Einordnung – was bedeutet das für Leser in Deutschland, was ist neu, was bleibt offen. Keine Meinung erfinden, keine Ratschläge zu Medikamenten.

Antworte NUR mit JSON in dieser Form:
{{"dachzeile": "max. 4 Wörter", "schlagzeile": "max. 9 Wörter, knackig", "vorspann": "1 Satz, max. 25 Wörter", "text": "Absätze getrennt durch \\n\\n", "fazit": "1–2 Sätze"}}

Rubrik: {rubrik}
Original-Schlagzeile: {titel}
Quelle: {quelle}
Kurzbeschreibung: {teaser}

Text der Originalseite (nur zum Lesen):
{seite}"""


def artikeltext_holen(url: str) -> str:
    """Liest den Fließtext einer Artikelseite (nur als Grundlage für Claude)."""
    if not url.startswith("http") or "news.google.com" in url:
        return ""
    daten = laden(url, 900_000)[0].decode("utf-8", "replace")
    daten = re.sub(r"(?is)<(script|style|noscript|svg|nav|footer|header|aside|form)[^>]*>.*?</\1>", " ", daten)
    m = re.search(r"(?is)<article[^>]*>(.*?)</article>", daten)
    bereich = m.group(1) if m and len(m.group(1)) > 1500 else daten
    absaetze = [saeubern(p) for p in re.findall(r"(?is)<p[^>]*>(.*?)</p>", bereich)]
    absaetze = [p for p in absaetze if len(p) > 60 and "cookie" not in p.lower()]
    return "\n".join(absaetze)[:7000]


def cache_laden() -> dict:
    try:
        return json.loads(ARTIKEL_CACHE.read_text("utf-8"))
    except (OSError, ValueError):
        return {}


def claude_fragen(prompt: str, schluessel: str) -> str:
    if schluessel == "OAUTH":          # über das Claude-Abo mit Claude Code
        erg = subprocess.run(["claude", "-p", "Erledige die Aufgabe aus der Eingabe genau wie beschrieben.",
                              "--model", os.environ.get("KI_MODELL_CODE", "haiku")],
                             input=prompt, capture_output=True, text=True, timeout=240)
        if erg.returncode != 0:
            raise RuntimeError((erg.stderr or erg.stdout)[:200])
        return erg.stdout
    daten = json.dumps({"model": KI_MODELL, "max_tokens": 1500,
                        "messages": [{"role": "user", "content": prompt}]}).encode()
    req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=daten, headers={
        "x-api-key": schluessel, "anthropic-version": "2023-06-01", "content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=90) as r:
        antwort = json.loads(r.read().decode())
    return "".join(b.get("text", "") for b in antwort.get("content", []) if b.get("type") == "text")


def artikel_schreiben(ausgabe):
    """Ergänzt a['ki'] = {dachzeile, schlagzeile, vorspann, text} für die wichtigsten Meldungen."""
    schluessel = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if not schluessel and os.environ.get("CLAUDE_CODE_OAUTH_TOKEN", "").strip() and shutil.which("claude"):
        schluessel = "OAUTH"
    if not schluessel:
        print("  Artikel: weder ANTHROPIC_API_KEY noch CLAUDE_CODE_OAUTH_TOKEN – keine Übersetzung, "
              "die Zeitung nutzt die Original-Anreißer.")
        return
    print("  Artikel: schreibe mit " + ("Claude Code (Abo)" if schluessel == "OAUTH" else f"API ({KI_MODELL})"))
    cache = cache_laden()
    jobs = []
    for r, liste in ausgabe:
        for i, a in enumerate(liste[:ARTIKEL_PRO_RESSORT]):
            woerter = 260 if i == 0 else 190 if i < 3 else 130
            jobs.append((r, a, woerter))

    fehler, neu = [], 0

    def schreibe(job):
        r, a, woerter = job
        k = hashlib.sha1(f"{a['link']}|{woerter}".encode()).hexdigest()[:20]
        if k in cache:
            return a, cache[k], k, False
        try:
            seite = artikeltext_holen(a["link"])
        except Exception:
            seite = ""
        if len(seite) < 300:
            woerter = min(woerter, 90)          # wenig Material -> kürzerer Artikel
        prompt = ARTIKEL_ANWEISUNG.format(woerter=woerter, rubrik=r["titel"], titel=a["titel"],
                                          quelle=a.get("quelle", ""), teaser=a["teaser"] or "-",
                                          seite=seite or "(nicht verfügbar – nur Schlagzeile und Kurzbeschreibung nutzen)")
        text = claude_fragen(prompt, schluessel)
        m = re.search(r"\{.*\}", text, re.S)
        ki = json.loads(m.group(0))
        if not ki.get("text"):
            raise ValueError("leer")
        return a, ki, k, True

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for fut in concurrent.futures.as_completed([pool.submit(schreibe, j) for j in jobs]):
            try:
                a, ki, k, frisch = fut.result()
                a["ki"] = ki
                cache[k] = ki
                neu += frisch
            except Exception as ex:
                fehler.append(f"{type(ex).__name__}: {str(ex)[:120]}")
    # Cache klein halten
    if len(cache) > 1500:
        cache = dict(list(cache.items())[-1500:])
    try:
        ARTIKEL_CACHE.write_text(json.dumps(cache, ensure_ascii=False), "utf-8")
    except OSError:
        pass
    fertig = sum(1 for _, l in ausgabe for a in l if a.get("ki"))
    print(f"  Artikel: {fertig} fertig ({neu} neu geschrieben)" + (f", {len(fehler)} Fehler, z. B. {fehler[0]}" if fehler else ""))


# ════════════════════════════════════════════════════════════════════
#  AUTOMATISCHE ÜBERSETZUNG (kostenlos, ohne Schlüssel) – Ersatz, wenn Claude nicht verfügbar ist
# ════════════════════════════════════════════════════════════════════
# Nutzt den frei zugänglichen Google-Übersetzer-Dienst. Inoffiziell: kann sich ändern oder zeitweise
# ausfallen – dann bleibt der Originaltext stehen. Abschalten: UEBERSETZEN = False
UEBERSETZEN = True


def google_uebersetzen(text: str):
    """Gibt (übersetzter Text, erkannte Sprache) zurück."""
    url = ("https://translate.googleapis.com/translate_a/single?client=gtx&sl=auto&tl=de&dt=t&q="
           + urllib.parse.quote(text))
    daten = json.loads(laden(url)[0].decode("utf-8"))
    uebersetzt = "".join(teil[0] for teil in daten[0] if teil and teil[0])
    return uebersetzt, (daten[2] if len(daten) > 2 else "")


def sprache_raten(text: str) -> str:
    """Grobe Spracherkennung ohne Internet: 'de', 'en', 'tr' oder ''."""
    t = f" {text.lower()} "
    de = sum(t.count(w) for w in (" der ", " die ", " das ", " und ", " nicht ", " mit ", " für ", " ist ", " ein ",
                                  " eine ", " auf ", " von ", " zu ", " sich ")) + 2 * sum(t.count(c) for c in "äöüß")
    en = sum(t.count(w) for w in (" the ", " and ", " of ", " to ", " with ", " for ", " is ", " how ", " you ",
                                  " your ", " what ", " new ", " from ", " this "))
    tr = sum(t.count(w) for w in (" ve ", " bir ", " için ", " ile ", " bu ", " da ", " de ")) + 2 * sum(t.count(c) for c in "şğıİ")
    beste = max(("de", de), ("en", en), ("tr", tr), key=lambda x: x[1])
    return beste[0] if beste[1] >= 1 else ""


def mymemory_uebersetzen(text: str, sprache: str) -> str:
    url = ("https://api.mymemory.translated.net/get?langpair=" + urllib.parse.quote(f"{sprache}|de")
           + "&q=" + urllib.parse.quote(text[:480]))
    daten = json.loads(laden(url)[0].decode("utf-8"))
    ergebnis = (daten.get("responseData") or {}).get("translatedText") or ""
    if not ergebnis or "MYMEMORY WARNING" in ergebnis.upper() or daten.get("responseStatus") not in (200, "200"):
        raise RuntimeError("MyMemory: " + str(daten.get("responseDetails"))[:80])
    return html.unescape(ergebnis)


UEBERSETZ_CACHE = BASIS / "uebersetzt_cache.json"
UEBERSETZ_VORRANG = ["galvanik", "druck3d", "kialltag", "erfinder", "appbau", "tvlook", "kineu", "prompts", "haare", "sexualitaet", "magen", "gesundheit", "gs", "national", "werkstatt", "claudesmart", "neuheiten", "tueftler", "community", "nachgebaut", "kimedizin", "diabetes", "geraete", "tvpi", "creami", "claude", "smartideen", "balkon", "solar"]


def maschinell_uebersetzen(ausgabe):
    if not UEBERSETZEN:
        return
    try:
        cache = json.loads(UEBERSETZ_CACHE.read_text("utf-8"))
    except (OSError, ValueError):
        cache = {}
    offen = []
    for r, liste in sorted(ausgabe, key=lambda x: UEBERSETZ_VORRANG.index(x[0]["id"]) if x[0]["id"] in UEBERSETZ_VORRANG else 99):
        for a in liste:
            if a.get("ki"):
                continue
            sp = sprache_raten(f"{a['titel']} {a['teaser'][:300]}")
            if sp != "de":
                offen.append((a, sp or "auto"))      # unklar: Google erkennt die Sprache selbst
    stat = {"cache": 0, "google": 0, "mymemory": 0, "fehler": 0}
    google_ok = [True]

    def uebersetze(text, sp):
        if not text:
            return ""
        k = hashlib.sha1(text.encode()).hexdigest()[:20]
        if k in cache:
            stat["cache"] += 1
            return cache[k]
        ergebnis = ""
        if google_ok[0]:
            try:
                ergebnis, erkannt = google_uebersetzen(text)
                if erkannt and erkannt.startswith("de"):
                    ergebnis = text
                stat["google"] += 1
            except Exception:
                google_ok[0] = False               # Google blockt: ab jetzt nur noch der Ersatzdienst
        if not ergebnis and sp != "auto":
            try:
                ergebnis = mymemory_uebersetzen(text, sp)
                stat["mymemory"] += 1
                time.sleep(0.3)
            except Exception:
                ergebnis = ""
        if ergebnis:
            cache[k] = ergebnis
        else:
            stat["fehler"] += 1
        return ergebnis

    fertig = 0
    for a, sp in offen:                              # 1. Durchgang: alle Schlagzeilen
        titel_de = uebersetze(a["titel"], sp)
        if titel_de and titel_de != a["titel"]:
            a["ki"] = {"schlagzeile": titel_de, "text": ""}
            a["uebersetzt_aus"] = sp
            fertig += 1
    for a, sp in offen:                              # 2. Durchgang: Anreißer (gekürzt)
        if a.get("uebersetzt_aus") and a["teaser"]:
            a["ki"]["text"] = uebersetze(kuerzen(a["teaser"], 260), sp)
    if len(cache) > 3000:
        cache = dict(list(cache.items())[-3000:])
    try:
        UEBERSETZ_CACHE.write_text(json.dumps(cache, ensure_ascii=False), "utf-8")
    except OSError:
        pass
    print(f"  Übersetzung (automatisch): {fertig} von {len(offen)} fremdsprachigen Schlagzeilen übersetzt "
          f"(gespeichert {stat['cache']}, Google {stat['google']}, MyMemory {stat['mymemory']}, fehlgeschlagen {stat['fehler']})")


# ════════════════════════════════════════════════════════════════════
#  ANGEBOTE DURCHRECHNEN – Leistung, Speicher und Preis aus der Angebots-Überschrift lesen
# ════════════════════════════════════════════════════════════════════

def zahl(t: str) -> float:
    t = t.strip()
    if re.search(r"\d\.\d{3}", t) and "," not in t:      # 1.299 -> 1299
        t = t.replace(".", "")
    return float(t.replace(".", "").replace(",", ".") if "," in t else t)


def angebot_lesen(a):
    """Gibt {wp, kwh, preis} zurück, soweit aus Titel/Anreißer erkennbar – sonst None."""
    text = f"{a['titel']} {a['teaser'][:300]}"
    preise = [zahl(m) for m in re.findall(r"(\d{1,2}\.\d{3}(?:,\d{1,2})?|\d{2,4}(?:,\d{1,2})?)\s?(?:€|Euro\b|EUR\b)", text)]
    preise += [zahl(m) for m in re.findall(r"€\s?(\d{1,2}\.\d{3}(?:,\d{1,2})?|\d{2,4}(?:,\d{1,2})?)", text)]
    preise = [p for p in preise if 50 <= p <= 5000]
    wps = [zahl(m) for m in re.findall(r"(\d{1,2}\.\d{3}|\d{3,4})\s?(?:Wp|W\b|Watt)", text, re.I)]
    wps = [w for w in wps if 300 <= w <= 2500]
    kwhs = [zahl(m) for m in re.findall(r"(\d{1,2}(?:[.,]\d{1,2})?)\s?kWh", text, re.I)]
    kwhs += [zahl(m) / 1000 for m in re.findall(r"(\d{1,2}\.\d{3}|\d{3,5})\s?Wh\b", text)]
    kwhs = [k for k in kwhs if 0.5 <= k <= 20]
    if not preise or not (wps or kwhs):
        return None
    return {"preis": min(preise), "wp": max(wps) if wps else 0, "kwh": max(kwhs) if kwhs else 0}


# ── everHome EcoTracker: Aziz misst am Stromzähler per Lesekopf (kein Smart Meter im Sicherungskasten möglich).
#    Angebote mit Speicher werden nur gezeigt, wenn der Speicher den EcoTracker als Messquelle nutzen kann.
#    Stand Nov. 2026 aus Herstellerangaben und Tests – vor dem Kauf auf everhome.cloud gegenprüfen.
ECOTRACKER = [
    # (Suchwörter, Anzeigename, Status "ja" / "beta" / "nein", Hinweis)
    (["growatt noah", "noah 2000", "noah2000"], "Growatt NOAH", "nein", "Nulleinspeisung mit EcoTracker laut Nutzern nicht möglich"),
    (["zendure", "solarflow", "hyper 2000", "aio 2400"], "Zendure SolarFlow", "ja", "per Update offiziell unterstützt"),
    (["stream ultra", "stream ac", "ecoflow stream"], "EcoFlow Stream", "ja", "Stream Ultra, Ultra X, AC Pro – direkte Verbindung"),
    (["marstek", "venus-e", "venus e", "venus-c", "jupiter"], "Marstek Venus/Jupiter", "ja", "in der Herstellerliste, eigener Punkt in der App"),
    (["apsystems ezhi", "ezhi"], "APsystems EZHI", "ja", "in der Herstellerliste"),
    (["hoymiles ms-a2", "ms-a2"], "Hoymiles MS-A2", "ja", "Einbindung über die Hoymiles-App"),
    (["maxxicharge", "maxxisun"], "Maxxisun MaxxiCharge", "ja", "in der Herstellerliste"),
    (["sunpura"], "Sunpura S2400", "ja", "in der Herstellerliste"),
    (["anker solix", "solarbank"], "Anker SOLIX Solarbank", "beta", "seit Update unterstützt, Nutzer berichten aber teils nur Anzeige ohne Regelung"),
    (["jackery"], "Jackery", "beta", "Zusammenarbeit mit everHome angekündigt – Modell prüfen"),
]
SPEICHER_WOERTER = ["speicher", "akku", "batterie", "kwh", "wh ", "solarbank", "solarflow", "stream", "venus", "noah", "ezhi", "ms-a2", "battery"]


def ecotracker_status(a):
    """(Status, Name, Hinweis) – Status: ja / beta / nein / ohne (kein Speicher) / unbekannt."""
    t = f" {a['titel']} {a.get('teaser', '')[:300]} ".lower()
    for woerter, name, status, hinweis in ECOTRACKER:
        if any(w in t for w in woerter):
            return status, name, hinweis
    if not any(w in t for w in SPEICHER_WOERTER):
        return "ohne", "", "ohne Speicher – EcoTracker misst nur, keine Regelung nötig"
    return "unbekannt", "", "Speicher ohne bekannte EcoTracker-Unterstützung"


def eco_badge(status) -> str:
    return {"ja": "✅ EcoTracker", "beta": "⚠️ EcoTracker (eingeschränkt)", "ohne": "☀️ ohne Speicher"}.get(status, "")


DEAL_WOERTER = ["angebot", "bestpreis", "tiefstpreis", "rabatt", "deal", "black friday", "cyber monday", "reduziert",
                "günstig", "sale", "discount", "% off", "lowest price", "niedrigsten preis", "spar", "preissturz", "$",
                "kostet", "weniger", "alternative", "lidl", "aldi", "kaufland", "bei amazon", "prime day", "bundle",
                "kostenlos", "gratis", "gutschein"]


def ist_angebot(a) -> bool:
    return bool(re.search(r"\d\s?(€|euro\b|eur\b)|€\s?\d", f"{a['titel']} {a.get('teaser', '')[:200]}", re.I))


def ecotracker_filtern(liste):
    """Entfernt Angebote, die nicht mit dem EcoTracker funktionieren (Nachrichten ohne Preis bleiben)."""
    raus = 0
    out = []
    for a in liste:
        st = ecotracker_status(a)
        a["eco"] = st
        if ist_angebot(a) and st[0] in ("nein", "unbekannt"):
            raus += 1
            continue
        out.append(a)
    return out, raus


def angebote_durchrechnen(liste):
    """Liste von (meldung, werte, rechnung) für alle auswertbaren Angebote."""
    if not werkstatt or not hasattr(werkstatt, "ersparnis_anlage"):
        return []
    out = []
    for a in liste:
        w = angebot_lesen(a)
        if not w:
            continue
        st = a.get("eco") or ecotracker_status(a)
        if st[0] in ("nein", "unbekannt"):
            continue
        if w["wp"]:
            x = werkstatt.ersparnis_anlage(w["wp"], w["kwh"], w["preis"])
            art = "Komplettset"
        else:
            x = werkstatt.speicher_nachruesten(w["kwh"], w["preis"])
            art = "Speicher (zu 1.000 Wp)"
        art += " · " + eco_badge(st[0])
        if x.get("jahre"):
            out.append((a, w, x, art))
    return out


def de_zahl(x, nachkomma=0) -> str:
    return f"{x:,.{nachkomma}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def link(a) -> str:
    """Fremdsprachige Meldungen öffnen direkt übersetzt (Google Übersetzer)."""
    if a.get("uebersetzt_aus") and a["link"].startswith("http"):
        return "https://translate.google.com/translate?sl=auto&tl=de&u=" + urllib.parse.quote(a["link"], safe="")
    return a["link"]


def schlagzeile(a) -> str:
    return (a.get("ki") or {}).get("schlagzeile") or a["titel"]


def dachzeile(a, r) -> str:
    return (a.get("ki") or {}).get("dachzeile") or r["titel"]


def vorspann(a) -> str:
    return (a.get("ki") or {}).get("vorspann") or ""


def artikel_absaetze(a, max_woerter: int):
    """Absätze des Artikels (KI-Text oder Anreißer), auf max_woerter gekürzt."""
    text = (a.get("ki") or {}).get("text") or a["teaser"] or ""
    absaetze, zaehler = [], 0
    for p in [x.strip() for x in text.split("\n") if x.strip()]:
        w = p.split()
        if zaehler + len(w) > max_woerter:
            rest = max_woerter - zaehler
            if rest > 12 or (not absaetze and rest > 0):
                absaetze.append(" ".join(w[:rest]) + " …")
            break
        absaetze.append(p)
        zaehler += len(w)
    return absaetze



# ════════════════════════════════════════════════════════════════════
#  WETTER & SOLAR-ERTRAG FÜR DEN WOHNORT (Open-Meteo, kostenlos, ohne Schlüssel)
# ════════════════════════════════════════════════════════════════════

WETTER_TEXT = {0: "sonnig", 1: "heiter", 2: "wolkig", 3: "bedeckt", 45: "Nebel", 48: "Nebel", 51: "Niesel", 53: "Niesel",
               55: "Niesel", 61: "Regen", 63: "Regen", 65: "starker Regen", 66: "Eisregen", 67: "Eisregen", 71: "Schnee",
               73: "Schnee", 75: "viel Schnee", 77: "Schnee", 80: "Schauer", 81: "Schauer", 82: "Starkregen",
               85: "Schneeschauer", 86: "Schneeschauer", 95: "Gewitter", 96: "Gewitter", 99: "Gewitter"}
BALKON_KWP, BALKON_FAKTOR = 2.0, 0.75 * 0.7      # 2.000 Wp Module, Systemverluste, senkrechte Montage (grob)
BALKON_NAME = "2.000-Wp-Balkonkraftwerk"


def wetter_demo():
    heute = dt.date.today()
    return [{"datum": heute + dt.timedelta(days=i), "code": c, "max": t, "min": t - 7, "regen": r, "sonne_h": h, "solar_kwh": k}
            for i, (c, t, r, h, k) in enumerate([(1, 12, 10, 6.5, 1.9), (3, 9, 40, 1.2, 0.6), (61, 7, 80, 0.3, 0.3),
                                                 (2, 10, 20, 4.0, 1.3), (80, 8, 60, 1.0, 0.5)])]


def wetter_symbol(code: int, groesse: str = "11mm") -> str:
    """Kleines Wettersymbol als SVG (keine Emoji-Schrift nötig)."""
    sonne = '<circle cx="14" cy="13" r="7" fill="#ffc107"/>'
    wolke = '<path d="M9 26h17a6 6 0 0 0 0-12 8 8 0 0 0-15-2 6 6 0 0 0-2 14z" fill="{f}"/>'
    if code in (0, 1):
        innen = sonne + "".join(f'<line x1="14" y1="13" x2="{14 + 11 * __import__("math").cos(w)}" y2="{13 + 11 * __import__("math").sin(w)}" '
                               f'stroke="#ffc107" stroke-width="2"/>' for w in [i * 0.785 for i in range(8)])
    elif code == 2:
        innen = sonne + wolke.format(f="#cfd8dc")
    elif code in (3, 45, 48):
        innen = wolke.format(f="#90a4ae")
    elif code in (71, 73, 75, 77, 85, 86):
        innen = wolke.format(f="#90a4ae") + "".join(f'<circle cx="{x}" cy="31" r="1.6" fill="#4fc3f7"/>' for x in (12, 18, 24))
    elif code >= 95:
        innen = wolke.format(f="#607d8b") + '<path d="M18 26l-4 7h4l-2 6 7-9h-4l2-4z" fill="#ffc107"/>'
    else:
        innen = wolke.format(f="#90a4ae") + "".join(f'<line x1="{x}" y1="29" x2="{x - 2}" y2="35" stroke="#1e88e5" stroke-width="2"/>' for x in (13, 19, 25))
    return f'<svg viewBox="0 0 36 38" style="width:{groesse};height:{groesse}">{innen}</svg>'


WETTER = []          # wird in main() gefüllt
SOLAR_MONAT = []     # [{"datum", "kwh", "status"}] vom 1. des Monats bis heute
MUELL = []           # anstehende Abfuhrtermine


def wetter_holen():
    """Holt 5 Tage Vorhersage plus die vergangenen Tage des Monats (für die Solar-Monatsbilanz)."""
    global SOLAR_MONAT
    heute = dt.date.today()
    url = ("https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&timezone=Europe%2FBerlin&forecast_days=5"
           "&past_days={past}&current=temperature_2m,weather_code"
           "&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max,sunshine_duration,"
           "shortwave_radiation_sum").format(past=max(heute.day - 1, 7), **WOHNORT)
    roh = json.loads(laden(url)[0].decode())
    d, jetzt = roh["daily"], roh.get("current", {})
    tage, monat = [], []
    for i in range(len(d["time"])):
        datum = dt.date.fromisoformat(d["time"][i])
        mj = d["shortwave_radiation_sum"][i] or 0
        kwh = round(mj / 3.6 * BALKON_KWP * BALKON_FAKTOR, 2)
        if datum <= heute:
            monat.append({"datum": datum, "kwh": kwh, "status": "erwartet" if datum == heute else "gemessen"})
        if datum < heute:
            continue
        tage.append({"datum": datum, "code": d["weather_code"][i],
                     "max": round(d["temperature_2m_max"][i]), "min": round(d["temperature_2m_min"][i]),
                     "regen": d["precipitation_probability_max"][i] or 0,
                     "sonne_h": round((d["sunshine_duration"][i] or 0) / 3600, 1), "solar_kwh": round(kwh, 1)})
    if tage and jetzt:
        tage[0]["jetzt"] = round(jetzt.get("temperature_2m", tage[0]["max"]))
        tage[0]["jetzt_code"] = jetzt.get("weather_code", tage[0]["code"])
    SOLAR_MONAT = solar_log_merken(monat)
    return tage


HISTORIE_AB = dt.date(2024, 1, 1)
SOLAR_LOG = {}       # "JJJJ-MM-TT" -> kWh, ab 2024


def solar_log_merken(monat):
    """Speichert die Tageswerte in solar_log.json, lädt fehlende Tage ab 2024 aus dem Wetterarchiv nach
    und liefert die Tage des laufenden Monats."""
    global SOLAR_LOG
    pfad = BASIS / "solar_log.json"
    try:
        log = json.loads(pfad.read_text("utf-8"))
    except Exception:
        log = {}
    heute = dt.date.today()
    # Archiv (gemessene Einstrahlung, ca. 5 Tage Verzug) für fehlende Tage nachladen – einmalig, danach nur Lücken
    ende = heute - dt.timedelta(days=6)
    fehlend = [HISTORIE_AB + dt.timedelta(days=i) for i in range((ende - HISTORIE_AB).days + 1)
               if (HISTORIE_AB + dt.timedelta(days=i)).isoformat() not in log]
    if fehlend:
        try:
            url = ("https://archive-api.open-meteo.com/v1/archive?latitude={lat}&longitude={lon}&timezone=Europe%2FBerlin"
                   "&start_date={a}&end_date={b}&daily=shortwave_radiation_sum").format(a=fehlend[0], b=fehlend[-1], **WOHNORT)
            d = json.loads(laden(url)[0].decode())["daily"]
            neu = 0
            for tag, mj in zip(d["time"], d["shortwave_radiation_sum"]):
                if mj is not None and tag not in log:
                    log[tag] = round(mj / 3.6 * BALKON_KWP * BALKON_FAKTOR, 2)
                    neu += 1
            print(f"  Solar-Archiv: {neu} Tage nachgeladen (ab {fehlend[0]})")
        except Exception as ex:
            print(f"  Solar-Archiv nicht erreichbar: {type(ex).__name__}")
    for t in monat:
        if t["status"] == "gemessen":
            log[t["datum"].isoformat()] = t["kwh"]
    log = {k: v for k, v in sorted(log.items()) if k >= HISTORIE_AB.isoformat() and k < heute.isoformat()}
    try:
        pfad.write_text(json.dumps(log, separators=(",", ":")), "utf-8")
    except OSError:
        pass
    SOLAR_LOG = log
    return [t for t in monat if t["datum"].month == heute.month and t["datum"].year == heute.year]


def solar_monate():
    """{"JJJJ-MM": [kWh je Tag]} ab 2024 aus dem Log (ohne heute)."""
    out = {}
    for k, v in SOLAR_LOG.items():
        out.setdefault(k[:7], []).append(round(v, 2))
    return out


def vormonat_summe():
    vm = (dt.date.today().replace(day=1) - dt.timedelta(days=1))
    werte = [v for k, v in SOLAR_LOG.items() if k.startswith(vm.strftime("%Y-%m"))]
    return (MONATE[vm.month - 1], sum(werte), len(werte)) if len(werte) >= 20 else None


def gleicher_monat_frueher():
    """Summe des gleichen Monats in den Vorjahren ab 2024 (nur vollständige Monate)."""
    h = dt.date.today()
    out = []
    for jahr in range(HISTORIE_AB.year, h.year):
        werte = [v for k, v in SOLAR_LOG.items() if k.startswith(f"{jahr}-{h.month:02d}")]
        if len(werte) >= 28:
            out.append((jahr, sum(werte)))
    return out


def solar_bilanz():
    """Zahlen für die Monatsübersicht des Balkonkraftwerks."""
    if not SOLAR_MONAT:
        return None
    heute = dt.date.today()
    bisher = sum(t["kwh"] for t in SOLAR_MONAT if t["status"] == "gemessen")
    erwartet = next((t["kwh"] for t in SOLAR_MONAT if t["status"] == "erwartet"), 0.0)
    abends = dt.datetime.now().hour >= 18
    return {"monat": MONATE[heute.month - 1], "bis_tag": heute.day - 1, "bisher": bisher, "heute": erwartet,
            "summe": bisher + erwartet, "euro": (bisher + erwartet) * 0.35, "abends": abends,
            "bester": max(SOLAR_MONAT, key=lambda t: t["kwh"]), "tage": SOLAR_MONAT, "vormonat": vormonat_summe()}


def solar_demo():
    global SOLAR_LOG
    import math as _m
    heute = dt.date.today()
    tag, SOLAR_LOG = HISTORIE_AB, {}
    while tag < heute:
        saison = 4.2 + 3.4 * _m.cos((tag.timetuple().tm_yday - 172) / 365 * 2 * _m.pi)
        SOLAR_LOG[tag.isoformat()] = round(max(0.2, saison * (0.45 + 0.55 * ((tag.toordinal() * 7919) % 100) / 100)), 2)
        tag += dt.timedelta(days=1)
    werte = [1.9, 0.6, 0.3, 1.3, 2.4, 0.5, 0.8, 2.1, 1.7, 0.4, 0.9, 1.6, 2.2, 0.7, 0.3, 1.1, 1.8, 0.6, 1.4, 2.0, 0.9, 1.2, 1.5, 0.8, 1.9, 0.4, 1.0, 1.3, 2.1, 0.7, 1.1]
    return [{"datum": heute.replace(day=i + 1), "kwh": werte[i], "status": "erwartet" if i + 1 == heute.day else "gemessen"}
            for i in range(heute.day)]


# ── Müllabfuhr Ebersbach an der Fils (Abfallwirtschaftsbetrieb Landkreis Göppingen, Daten über abfall.io) ──
MUELL_QUELLE = {"url": "https://widgets.abfall.io/graphql", "key": "7a4730955599a7e7c0ceb39c548b6abbae874dc7e6a0afc5",
                "hausnummer": "4021"}   # Ebersbach, Hauptstraße (Stadtmitte) – „Alle Hausnummern“
MUELL_ARTEN = {"18": ("Restmüll", "#d32f2f", "🗑️"), "19": ("Papier (blaue Tonne)", "#1e40af", "📦"),
               "17": ("Gelber Sack", "#eab308", "🟡"), "20": ("Biomüll", "#8d6e63", "🍂"),
               "59": ("Grüngut", "#2e7d32", "🌿"), "60": ("Schadstoffmobil", "#7b1fa2", "☣️")}


# ── Stadt Ebersbach: Veranstaltungskalender und Stadtnachrichten (www.ebersbach.de) ──
TERMINE = []         # anstehende Veranstaltungen


def stadt_api(seite: str, endpunkt: str, extra=()):
    """Liest eine Liste (Veranstaltungen oder Nachrichten) über die Schnittstelle der Stadt-Webseite."""
    kopf = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36",
            "Accept": "application/json", "X-Requested-With": "XMLHttpRequest"}
    with urllib.request.urlopen(urllib.request.Request(f"https://www.ebersbach.de/{seite}", headers=kopf), timeout=20) as r:
        doc = re.search(r'document="([^"]+)"', r.read().decode("utf-8", "replace")).group(1)
    q = urllib.parse.urlencode([("document", doc), ("limit", "24"), ("page", "1")] + list(extra))
    with urllib.request.urlopen(urllib.request.Request(f"https://www.ebersbach.de/api/{endpunkt}?{q}", headers=kopf), timeout=20) as r:
        return re.findall(r"(?s)<article.*?</article>", json.loads(r.read().decode())["results"])


def termine_holen():
    global TERMINE
    cache = BASIS / "termine_cache.json"
    try:
        karten = stadt_api("veranstaltung", "event/list/event-appointment",
                           [("filters[date][from]", dt.date.today().isoformat() + " 00:00:00")])
        liste = []
        for k in karten:
            zeit = re.search(r'datetime="([^"]+)"', k)
            titel = re.search(r"<h3.*?<span>(.*?)</span>", k, re.S)
            url = re.search(r'href="([^"]+)"', k)
            if zeit and titel:
                liste.append({"zeit": zeit.group(1), "titel": saeubern(titel.group(1)),
                              "link": url.group(1) if url else "https://www.ebersbach.de/veranstaltung",
                              "mehr": saeubern((re.search(r'event-appointments[^>]*>([^<]*)<', k) or re.search("()", "")).group(1))})
        if liste:
            cache.write_text(json.dumps(liste, ensure_ascii=False), "utf-8")
    except Exception as ex:
        import traceback
        print(f"  Veranstaltungen nicht abrufbar ({type(ex).__name__}: {ex}) – nehme gespeicherte\n"
              + "".join(traceback.format_exc().splitlines(True)[-4:]))
        try:
            liste = json.loads(cache.read_text("utf-8"))
        except Exception:
            liste = []
    heute = dt.date.today().isoformat()
    TERMINE = [t for t in liste if t["zeit"][:10] >= heute]
    print(f"  Veranstaltungen Ebersbach: {len(TERMINE)} anstehend")


def termine_demo():
    global TERMINE
    h = dt.datetime.now()
    TERMINE = [{"zeit": (h + dt.timedelta(days=d, hours=s)).strftime("%Y-%m-%d %H:00:00"), "titel": t, "link": "#", "mehr": ""}
               for d, s, t in [(1, 2, "Weihnachtsgeschenke basteln"), (2, 4, "Repair-Café"), (4, 0, "Wochenmarkt"),
                               (5, 3, "Adventskonzert der Stadtkapelle"), (7, 1, "Weihnachtsmarkt Ebersbach"), (9, 2, "Seniorennachmittag")]]


def stadt_nachrichten():
    """Die neuesten Mitteilungen der Stadt als Meldungen für die Rubrik Heimat."""
    out = []
    for k in stadt_api("nachrichten", "news/list/news-article")[:8]:
        titel = re.search(r"<h3.*?<span>(.*?)</span>", k, re.S)
        url = re.search(r'href="([^"]+)"', k)
        if titel and url:
            out.append({"titel": saeubern(titel.group(1)), "link": url.group(1), "teaser": "",
                        "datum": None, "quelle": "Stadt Ebersbach", "bild": "", "stadt": True})
    return out


def wann_zeit(z: str) -> str:
    d = dt.datetime.fromisoformat(z)
    tag = wann(d.date())
    return tag + ("" if d.hour == 0 and d.minute == 0 else f", {d.hour}:{d.minute:02d}")


def muell_holen():
    """Holt die Abfuhrtermine; bei Ausfall werden die zuletzt gespeicherten Termine genutzt."""
    global MUELL
    cache = BASIS / "muell_cache.json"
    q = ('query($id:ID!){appointments(idHouseNumber:$id){date time location note wasteType{id name}}}')
    try:
        req = urllib.request.Request(MUELL_QUELLE["url"], data=json.dumps({"query": q, "variables": {"id": MUELL_QUELLE["hausnummer"]}}).encode(),
                                     headers={"Content-Type": "application/json", "x-abfallplus-api-key": MUELL_QUELLE["key"],
                                              "User-Agent": UA, "Origin": "https://awb-gp.de", "Referer": "https://awb-gp.de/"})
        with urllib.request.urlopen(req, timeout=25) as r:
            termine = json.loads(r.read().decode())["data"]["appointments"]
        if termine:
            cache.write_text(json.dumps(termine), "utf-8")
    except Exception as ex:
        print(f"  Abfuhrtermine nicht abrufbar ({type(ex).__name__}) – nehme gespeicherte")
        try:
            termine = json.loads(cache.read_text("utf-8"))
        except Exception:
            termine = []
    heute = dt.date.today()
    MUELL = sorted(({"datum": dt.date.fromisoformat(t["date"]), "art": t["wasteType"]["id"],
                     "zeit": t.get("time") or "", "ort": t.get("location") or ""}
                    for t in termine if t["wasteType"]["id"] in MUELL_ARTEN and t["date"] >= heute.isoformat()),
                   key=lambda t: (t["datum"], list(MUELL_ARTEN).index(t["art"])))
    print(f"  Abfuhrtermine: {len(MUELL)} anstehend")
    return MUELL


def muell_demo():
    global MUELL
    h = dt.date.today()
    MUELL = [{"datum": h + dt.timedelta(days=d), "art": a, "zeit": "", "ort": ""}
             for d, a in [(1, "20"), (2, "17"), (5, "18"), (8, "20"), (9, "19"), (16, "17"), (19, "18"), (40, "59"), (60, "60")]]
    return MUELL


def muell_naechste():
    """Nächster Termin je Abfallart (in fester Reihenfolge)."""
    out = []
    for art in MUELL_ARTEN:
        t = next((x for x in MUELL if x["art"] == art), None)
        if t:
            out.append(t)
    return sorted(out, key=lambda t: t["datum"])


def wann(d: dt.date) -> str:
    diff = (d - dt.date.today()).days
    if diff == 0:
        return "HEUTE"
    if diff == 1:
        return "MORGEN"
    return f"{WOCHENTAGE[d.weekday()][:2]} {d.day}.{d.month}."



# Links zu Solar-Angeboten in der Nähe (öffnen jeweils die aktuelle Suche)
def angebote_links():
    ort = urllib.parse.quote_plus
    return [("Balkonkraftwerk kaufen in Göppingen", f"https://www.google.com/search?q={ort('Balkonkraftwerk kaufen Göppingen')}"),
            ("Solar-Fachbetriebe bei Ebersbach (Karte)", f"https://www.google.com/maps/search/{ort('Photovoltaik Fachbetrieb Ebersbach an der Fils')}"),
            ("Baumärkte mit Balkonkraftwerk bei Göppingen", f"https://www.google.com/maps/search/{ort('Baumarkt Göppingen')}"),
            ("Gebrauchte Balkonkraftwerke (Kleinanzeigen)", f"https://www.google.com/search?q={ort('site:kleinanzeigen.de Balkonkraftwerk Göppingen')}"),
            ("Förderung im Kreis Göppingen", f"https://www.google.com/search?q={ort('Förderung Balkonkraftwerk Landkreis Göppingen')}"),
            ("Alle aktuellen Deals (mydealz)", "https://www.mydealz.de/search?q=balkonkraftwerk")]

# ════════════════════════════════════════════════════════════════════
#  DEMO-DATEN (zum Testen ohne Internet)
# ════════════════════════════════════════════════════════════════════

DEMO_FARBEN = {"werkstatt": ("#8b5cf6", "#ec4899"), "balkon": ("#eab308", "#f97316"), "gs": ("#a90432", "#fdb912"), "claude": ("#c15f3c", "#f0a37f"),
               "smarthome": ("#0b6e99", "#4fd1c5"), "tv": ("#1a1a2e", "#e94560"), "sport": ("#d0021b", "#5a0010"), "digital": ("#111", "#555"),
               "welt": ("#00305e", "#3a7bd5"), "forschung": ("#0a7d5a", "#7dd3b0"),
               "technik": ("#333", "#999"), "visionen": ("#3a0ca3", "#b5179e"),
               "erfinder": ("#ea580c", "#facc15"), "galvanik": ("#0e7490", "#64748b"), "kineu": ("#0d9488", "#2563eb"),
               "prompts": ("#7c3aed", "#ec4899"), "kialltag": ("#2563eb", "#0891b2"), "appbau": ("#db2777", "#f97316"),
               "tvlook": ("#9333ea", "#db2777"), "druck3d": ("#ea580c", "#7c3aed"), "angebote": ("#eab308", "#dc2626")}


def demo_bild(stil: str, nr: int) -> str:
    a, b = DEMO_FARBEN.get(stil, ("#444", "#999"))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="500"><defs><linearGradient id="g" '
           f'x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/>'
           f'</linearGradient></defs><rect width="800" height="500" fill="url(#g)"/>'
           f'<circle cx="{560 - nr * 90}" cy="{180 + nr * 30}" r="{150 - nr * 20}" fill="#fff" opacity=".12"/>'
           f'<text x="40" y="460" font-family="Arial" font-weight="bold" font-size="40" fill="#fff" opacity=".7">'
           f'FOTO {nr + 1}</text></svg>')
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


DEMO_TEXT = ("Das ist Blindtext für die Demo-Ausgabe. Im echten Lauf schreibt Claude hier einen eigenen Artikel "
             "aus der Originalmeldung – in eigenen Worten, auf Deutsch und ohne etwas dazuzuerfinden. Türkische und "
             "englische Meldungen werden dabei gleich übersetzt.\n\nSo bekommt jede Meldung einen richtigen Zeitungstext "
             "mit Vorspann, mehreren Absätzen und Quellenangabe. Die Länge passt sich der Stelle in der Zeitung an: "
             "Aufmacher bekommen mehr Text, kleine Meldungen weniger. Wer mehr wissen will, tippt auf die Schlagzeile "
             "und landet beim Originalartikel.\n\nNoch mehr Blindtext, damit man sieht, wie sich lange Artikel in den "
             "Spalten verhalten. Die Zeitung schneidet zu lange Texte sauber ab, damit nichts über den Seitenrand läuft "
             "und jede Seite aufgeräumt aussieht, genau wie eine gedruckte Boulevardzeitung am Kiosk.")


def demo_sammeln():
    jetzt = dt.datetime.now(dt.timezone.utc)
    ausgabe = []
    for i, r in enumerate(RESSORTS):
        liste = []
        for n in range(r.get("max", MAX_PRO_RESSORT)):
            liste.append({
                "titel": f"HIER STEHT DIE GRÖSSTE {r['titel'].upper()}-SCHLAGZEILE DES TAGES" if n == 0 else
                         f"Platzhalter-Schlagzeile {n + 1}: So sieht eine Meldung aus {r['titel']} aus",
                "link": "#",
                "teaser": "Beispieltext: So sieht der Anreißer aus, wenn der Feed eine Beschreibung "
                          "mitliefert. Im echten Lauf steht hier der Anfang der Meldung aus der Quelle.",
                "datum": jetzt - dt.timedelta(hours=n * 3 + i), "quelle": "Demo-Quelle",
                "bild": demo_bild(r["stil"], n) if n in (0, 1, 3) else "", "neu": n < 2,
                "ki": {"dachzeile": f"{r['titel']} aktuell", "schlagzeile": f"Platzhalter-Schlagzeile Nr. {n + 1} aus {r['titel']}",
                       "vorspann": "Hier steht der fett gedruckte Vorspann: ein Satz, der neugierig macht und das Wichtigste verrät.",
                       "text": DEMO_TEXT, "fazit": "Hier steht das Fazit: In ein bis zwei Sätzen, was die Meldung bedeutet und was noch offen ist."},
                "punkte": 20 - n - (0 if r["id"] == "gs" else 1)})
        if r["id"] == "balkon":     # Beispiel-Angebote, damit die Angebots-Rechnung in der Demo sichtbar ist
            for a, t in zip(liste, ["Beispiel: Zendure SolarFlow 800 Pro 2.000 Wp Set mit 1,92 kWh Speicher für 899 €",
                                    "Beispiel: Growatt NOAH 2000 Speicher 2 kWh für 449 €",
                                    "Beispiel: 1.000 W Balkonkraftwerk Set für 329 Euro", "Beispiel: Noname Speicher 2,2 kWh für 249 €",
                                    "Beispiel: Marstek Venus E 5,12 kWh Speicher für 1.099 €"]):
                a["titel"] = t
                a["ki"] = None
        ausgabe.append((r, liste))
    return ausgabe, []


# ════════════════════════════════════════════════════════════════════
#  GEMEINSAME HELFER
# ════════════════════════════════════════════════════════════════════

WOCHENTAGE = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
          "September", "Oktober", "November", "Dezember"]
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700'
         '&family=Space+Grotesk:wght@400;500;700&family=JetBrains+Mono&display=swap" rel="stylesheet">')


def e(s) -> str:
    return html.escape(s or "", quote=True)


def datum_heute() -> str:
    h = dt.datetime.now()
    return f"{WOCHENTAGE[h.weekday()]}, {h.day}. {MONATE[h.month - 1]} {h.year}"


def zeit_text(d) -> str:
    return d.astimezone().strftime("%d.%m. %H:%M Uhr") if d else ""


def meta(a) -> str:
    teile = [x for x in (a.get("quelle"), zeit_text(a.get("datum"))) if x]
    return f'<div class="meta">{e(" · ".join(teile))}</div>'


def neu_tag(a) -> str:
    return '<span class="neu">NEU</span>' if a.get("neu") else ""


def kuerzen(s: str, n: int) -> str:
    s = s or ""
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + " …"


def aufmacher_finden(ausgabe):
    alle = [(r, a) for r, liste in ausgabe for a in liste]
    if not alle:
        return None, None
    # Aufmacher möglichst mit Foto
    return max(alle, key=lambda x: x[1]["punkte"] + (3 if x[1]["bild"] else 0))


# ════════════════════════════════════════════════════════════════════
#  KI-WERKSTATT (Inhalte aus werkstatt.py)
# ════════════════════════════════════════════════════════════════════

try:
    import werkstatt
except ImportError:          # Zeitung läuft auch ohne Werkstatt-Datei
    werkstatt = None
try:
    import creami
except ImportError:
    creami = None
try:
    import galvanik          # Bandgalvanik: Tipp des Tages, Linie, Sicherheit (Aziz 08.12.)
except ImportError:
    galvanik = None
try:
    import ideen             # Prompt-Tipp, App-Idee, TV-Tipp des Tages (Aziz 08.12.)
except ImportError:
    ideen = None
try:
    import druck3d           # 3D-Druck mit KI: täglich mehrere Projekte (Aziz 24.12.)
except ImportError:
    druck3d = None
try:
    import lifestyle         # Haarausfall, Sexualität, Magen: Beitrag des Tages und Fachstudien (Aziz 24.12.)
except ImportError:
    lifestyle = None
try:
    import neo2              # DJI Neo 2: zwei günstigste Preise und Preisverlauf (Aziz 30.12.)
except ImportError:
    neo2 = None


def werkstatt_heute():
    if not werkstatt:
        return None, None, None
    return werkstatt.heute(dt.date.today().toordinal())


def rel_zeit(d) -> str:
    if not d:
        return ""
    minuten = int((dt.datetime.now(dt.timezone.utc) - d).total_seconds() // 60)
    if minuten < 60:
        return f"vor {max(minuten, 1)} Min."
    if minuten < 24 * 60:
        return f"vor {minuten // 60} Std."
    return d.astimezone().strftime("%d.%m., %H:%M")


# ════════════════════════════════════════════════════════════════════
#  WEBSEITE – moderner Look (hell/dunkel automatisch)
# ════════════════════════════════════════════════════════════════════

CSS = """
:root{--bg:#f4f5f8;--fl:#ffffff;--fl2:#eef0f5;--tx:#0f172a;--tx2:#475569;--tx3:#94a3b8;--rand:rgba(15,23,42,.08);
 --schatten:0 1px 2px rgba(15,23,42,.06),0 8px 24px rgba(15,23,42,.06);--akzent:#8b5cf6;--r:18px}
@media(prefers-color-scheme:dark){:root{--bg:#0b0d12;--fl:#151821;--fl2:#1c2030;--tx:#f1f5f9;--tx2:#a5b0c2;--tx3:#64748b;
 --rand:rgba(255,255,255,.07);--schatten:0 1px 2px rgba(0,0,0,.4),0 10px 30px rgba(0,0,0,.25)}}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:120px}
body{background:var(--bg);color:var(--tx);font:15px/1.5 Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.wrap{max-width:1200px;margin:0 auto;padding:0 20px}
h1,h2,h3,.brand{font-family:"Space Grotesk",Inter,system-ui,sans-serif;letter-spacing:-.02em}
/* Kopf */
.top{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--bg) 82%,transparent);backdrop-filter:blur(14px);
 -webkit-backdrop-filter:blur(14px);border-bottom:1px solid var(--rand)}
.topin{display:flex;align-items:center;gap:16px;height:60px}
.brand{font-size:22px;font-weight:700;display:flex;gap:2px;align-items:baseline}
.brand .b2{font-weight:400;background:linear-gradient(90deg,#8b5cf6,#ec4899,#f59e0b);-webkit-background-clip:text;background-clip:text;color:transparent}
.topmeta{color:var(--tx2);font-size:13px;display:flex;gap:8px;align-items:center;flex:1}
.topmeta .dot{width:4px;height:4px;border-radius:50%;background:var(--tx3)}
.btn{background:var(--tx);color:var(--bg);font-weight:600;font-size:13px;padding:8px 14px;border-radius:999px;white-space:nowrap}
.btn:hover{opacity:.85}
.chips{display:flex;gap:8px;overflow-x:auto;padding-top:2px;padding-bottom:12px;scrollbar-width:none}
.chips::-webkit-scrollbar{display:none}
.chips a{flex:0 0 auto;font-size:13px;font-weight:500;padding:6px 12px;border-radius:999px;background:var(--fl);border:1px solid var(--rand);color:var(--tx2)}
.chips a:hover{color:var(--tx);border-color:var(--c,var(--akzent))}
main{padding:24px 0 40px}
/* Aufmacher */
.hero{display:grid;grid-template-columns:1.65fr 1fr;gap:20px;margin-bottom:36px}
.herocard{position:relative;min-height:440px;border-radius:24px;overflow:hidden;background:#1e293b center/cover;display:flex;align-items:flex-end;box-shadow:var(--schatten)}
.herocard::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 30%,rgba(0,0,0,.82) 100%)}
.herotext{position:relative;padding:28px;color:#fff}
.herotext h1{font-size:clamp(26px,3.4vw,40px);line-height:1.1;margin:12px 0 10px}
.herotext p{color:rgba(255,255,255,.85);max-width:680px;font-size:15px}
.herotext .zeit{color:rgba(255,255,255,.7);font-size:12.5px;margin-top:10px}
.pill{display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:600;padding:4px 10px;border-radius:999px;background:var(--c,var(--akzent));color:#fff}
.neu{display:inline-block;font-size:10.5px;font-weight:700;letter-spacing:.04em;padding:2px 7px;border-radius:999px;background:color-mix(in srgb,var(--c,var(--akzent)) 15%,transparent);color:var(--c,var(--akzent))}
.toplist{background:var(--fl);border-radius:24px;padding:18px;box-shadow:var(--schatten);border:1px solid var(--rand);display:flex;flex-direction:column;gap:4px}
.toplist h2{font-size:15px;color:var(--tx2);font-weight:600;margin:2px 4px 8px}
.mini{display:flex;gap:12px;padding:8px;border-radius:14px;align-items:center}
.mini:hover{background:var(--fl2)}
.mini .th{flex:0 0 76px;height:58px;border-radius:12px;background:var(--fl2) center/cover}
.mini b{display:block;font-size:14px;line-height:1.3;font-weight:600}
.mini .kat{font-size:11.5px;font-weight:600;color:var(--c)}
/* Zeitung von heute */
.ausgabe{display:flex;gap:22px;align-items:center;background:var(--fl);border:1px solid var(--rand);border-radius:24px;padding:20px;margin-bottom:36px;box-shadow:var(--schatten)}
.cover{flex:0 0 150px;height:212px;border-radius:8px;background:#fff center/cover;box-shadow:0 10px 30px rgba(0,0,0,.25);transform:rotate(-2deg);transition:transform .2s}
.cover:hover{transform:rotate(0) scale(1.03)}
.ausgabe h2{font-size:24px;margin:6px 0 6px}.ausgabe p{color:var(--tx2);max-width:560px}
.knoepfe{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.btn.rot{background:#d0021b;color:#fff}.btn.hell{background:var(--fl2);color:var(--tx)}
@media(max-width:600px){.ausgabe{flex-direction:column;align-items:flex-start}.cover{flex-basis:auto;width:130px;height:184px}}
/* Werkstatt */
.werkstatt{margin-bottom:40px}
.eyebrow{font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--c,var(--akzent))}
.whead{display:flex;align-items:flex-end;justify-content:space-between;gap:12px;margin-bottom:14px}
.whead h2{font-size:28px;line-height:1.15;margin-top:4px}
.wgrid{display:grid;grid-template-columns:1.5fr 1fr;gap:20px}
.wcard{background:var(--fl);border-radius:var(--r);padding:22px;border:1px solid var(--rand);box-shadow:var(--schatten);position:relative}
.wcard.haupt{border:1px solid transparent;background:linear-gradient(var(--fl),var(--fl)) padding-box,linear-gradient(135deg,#8b5cf6,#ec4899,#f59e0b) border-box}
.wcard h3{font-size:21px;line-height:1.25;margin:10px 0 8px}
.wcard p{color:var(--tx2)}
.badges{display:flex;flex-wrap:wrap;gap:6px}
.badge{font-size:12px;font-weight:600;padding:3px 9px;border-radius:999px;background:var(--fl2);color:var(--tx2)}
.badge.lv{background:color-mix(in srgb,#8b5cf6 16%,transparent);color:#8b5cf6}
ol.schritte{list-style:none;counter-reset:s;margin:16px 0;display:flex;flex-direction:column;gap:10px}
ol.schritte li{counter-increment:s;display:flex;gap:12px;font-size:14.5px}
ol.schritte li::before{content:counter(s);flex:0 0 26px;height:26px;border-radius:50%;background:linear-gradient(135deg,#8b5cf6,#ec4899);
 color:#fff;font-weight:700;font-size:13px;display:flex;align-items:center;justify-content:center}
.prompt{background:#0f172a;color:#e2e8f0;border-radius:14px;overflow:hidden;margin-top:6px}
.prompt .ph{display:flex;justify-content:space-between;align-items:center;padding:8px 12px;font-size:12px;color:#94a3b8;border-bottom:1px solid rgba(255,255,255,.08)}
.prompt pre{white-space:pre-wrap;font:13px/1.55 "JetBrains Mono",ui-monospace,Consolas,monospace;padding:12px 14px}
.kopieren{font:600 12px Inter,sans-serif;border:0;border-radius:8px;padding:5px 10px;background:#8b5cf6;color:#fff;cursor:pointer}
.kopieren.ok{background:#16a34a}
.doku{display:inline-block;margin-top:14px;font-weight:600;font-size:13.5px;color:#8b5cf6}
.wside{display:flex;flex-direction:column;gap:20px}
.wcard.tipp{background:linear-gradient(135deg,#8b5cf6,#ec4899);color:#fff;border:0}
.wcard.tipp p,.wcard.tipp .eyebrow{color:rgba(255,255,255,.92)}
.werkzeug{font-size:12.5px;color:var(--tx3);margin:8px 0 10px}
/* Solar-Rechner */
.rechner .felder{display:grid;grid-template-columns:1fr 1fr;gap:12px 16px;margin:14px 0}
.rechner label{display:flex;flex-direction:column;gap:6px;font-size:13px;color:var(--tx2)}
.rechner label b{color:var(--tx)}
.rechner input[type=range]{accent-color:#f59e0b}
.rechner select,.rechner input[type=number]{font:inherit;padding:8px 10px;border-radius:10px;border:1px solid var(--rand);background:var(--fl2);color:var(--tx)}
.ergebnis{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:6px 0 8px}
.ergebnis div{background:var(--fl2);border-radius:12px;padding:10px 12px}
.ergebnis small{display:block;font-size:11.5px;color:var(--tx3)}
.ergebnis b{font-family:"Space Grotesk",Inter,sans-serif;font-size:20px}
.ergebnis .gruen{background:color-mix(in srgb,#16a34a 15%,transparent)}.ergebnis .gruen b{color:#16a34a}
@media(max-width:600px){.rechner .felder,.ergebnis{grid-template-columns:1fr 1fr}}
.bsp{width:100%;border-collapse:collapse;font-size:13.5px;margin:10px 0}
.bsp th{text-align:left;font-size:12px;color:var(--tx3);font-weight:600;padding:6px 8px;border-bottom:1px solid var(--rand)}
.bsp td{padding:8px;border-bottom:1px solid var(--rand)}.bsp .gr{color:#16a34a;font-weight:700}
/* Rubriken */
.sec{margin-bottom:40px}
.shead{display:flex;align-items:center;gap:10px;margin-bottom:14px}
.sicon{width:36px;height:36px;border-radius:11px;display:flex;align-items:center;justify-content:center;font-size:19px;
 background:color-mix(in srgb,var(--c) 16%,transparent)}
.shead h2{font-size:22px}
.shead .anz{margin-left:auto;font-size:12.5px;color:var(--tx3)}
.shead .linie{flex:1;height:1px;background:var(--rand)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px}
.card{background:var(--fl);border-radius:var(--r);overflow:hidden;border:1px solid var(--rand);box-shadow:var(--schatten);display:flex;flex-direction:column;
 transition:transform .15s ease,box-shadow .15s ease}
.card:hover{transform:translateY(-3px);box-shadow:0 14px 34px rgba(15,23,42,.14)}
.card .img{aspect-ratio:16/9;background:var(--fl2) center/cover}
.card .cb{padding:14px 16px 16px;display:flex;flex-direction:column;gap:6px;flex:1}
.card .ct{display:flex;justify-content:space-between;align-items:center;gap:8px;font-size:12px;color:var(--c);font-weight:600}
.card h3{font-size:16.5px;line-height:1.3}
.card p{font-size:13.5px;color:var(--tx2);display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.card .zeit{margin-top:auto;font-size:12px;color:var(--tx3)}
.card.gross{grid-column:span 2;flex-direction:row}
.card.gross .img{flex:0 0 55%;aspect-ratio:auto;min-height:250px}
.card.gross h3{font-size:22px}
.card.gross p{-webkit-line-clamp:5}
.spruch{margin:0 0 40px;padding:18px 22px;border-radius:var(--r);background:var(--fl);border:1px solid var(--rand);font-size:16px;font-weight:500}
.spruch small{display:block;font-size:11.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--tx3);margin-bottom:4px}
.leer{color:var(--tx3);font-size:14px}
footer{color:var(--tx3);font-size:12.5px;padding:28px 0 40px;border-top:1px solid var(--rand)}
footer details{margin-top:6px}
@media(max-width:600px){.topmeta{display:none}.brand{flex:1;font-size:20px}.topin{height:56px}}
@media(max-width:860px){.hero,.wgrid{grid-template-columns:1fr}.herocard{min-height:360px}.card.gross{grid-column:auto;flex-direction:column}
 .card.gross .img{aspect-ratio:16/9;min-height:0}.topmeta span:not(:first-child){display:none}.whead h2{font-size:23px}}
"""

JS = """
document.querySelectorAll('.kopieren').forEach(b=>b.addEventListener('click',async()=>{
 const t=b.closest('.prompt').querySelector('pre').innerText;
 try{await navigator.clipboard.writeText(t);b.textContent='Kopiert ✓';b.classList.add('ok');}
 catch(e){const r=document.createRange();r.selectNodeContents(b.closest('.prompt').querySelector('pre'));
  const s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Markiert – jetzt kopieren';}
 setTimeout(()=>{b.textContent='Kopieren';b.classList.remove('ok')},2500);}));
"""


def farbe(r) -> str:
    return AKZENT.get(r["id"], "#8b5cf6")


def prompt_box(text: str, titel: str = "Prompt für Claude Code") -> str:
    return (f'<div class="prompt"><div class="ph"><span>{e(titel)}</span>'
            f'<button class="kopieren" type="button">Kopieren</button></div><pre>{e(text)}</pre></div>')


def anreisser(a, n: int) -> str:
    """Deutscher Vorspann/Text von Claude, sonst der Original-Anreißer."""
    ki = a.get("ki") or {}
    text = ki.get("vorspann") or (ki.get("text") or "").split("\n")[0] or a["teaser"]
    return kuerzen(text, n)


def karte(a, r, gross=False) -> str:
    bild = f'<div class="img" style="background-image:url(\'{e(a["bild"])}\')"></div>' if a["bild"] else ""
    neu = '<span class="neu">NEU</span>' if a.get("neu") else ""
    return (f'<a class="card{" gross" if gross and a["bild"] else ""}" href="{e(link(a))}" target="_blank" rel="noopener">{bild}'
            f'<div class="cb"><div class="ct"><span>{e(a.get("quelle") or r["titel"])}</span>{neu}</div>'
            f'<h3>{e(schlagzeile(a))}</h3><p>{e(anreisser(a, 260 if gross else 170))}</p>'
            f'<div class="zeit">{e(rel_zeit(a.get("datum")))}</div></div></a>')


def werkstatt_html(r_werk, news) -> str:
    ws, auto, tipp = werkstatt_heute()
    if not ws:
        return ""
    schritte = "".join(f"<li><span>{e(s)}</span></li>" for s in ws["schritte"])
    teile = [f"""<section class="werkstatt" id="r-werkstatt" style="--c:#8b5cf6">
<div class="whead"><div><span class="eyebrow">🛠️ KI-Werkstatt · Workshop des Tages</span><h2>{e(ws['titel'])}</h2></div></div>
<div class="wgrid"><article class="wcard haupt mitbild">{aussehen.titelbild("werkstatt")}<div class="kt">
<div class="badges"><span class="badge lv">{e(ws['level'])}</span><span class="badge">⏱ {e(ws['dauer'])}</span><span class="badge">✳️ {e(ws['feature'])}</span></div>
<h3>Das baust du heute</h3><p>{e(ws['ziel'])}</p>
<ol class="schritte">{schritte}</ol>
{prompt_box(ws['prompt'])}
<a class="doku" href="{e(ws['link'])}" target="_blank" rel="noopener">Mehr dazu in der Anleitung →</a></div></article>
<div class="wside"><article class="wcard mitbild" style="--c:#0891b2">{aussehen.titelbild("automatisierung")}<div class="kt"><span class="eyebrow">⚡ Automatisierung des Tages</span>
<h3>{e(auto['titel'])}</h3><p>{e(auto['idee'])}</p><div class="werkzeug">Werkzeuge: {e(auto['werkzeuge'])}</div>
{prompt_box(auto['prompt'], 'Prompt zum Loslegen')}</div></article>
<article class="wcard tipp"><span class="eyebrow">💡 Profi-Tipp</span><h3>{e(tipp[0])}</h3><p>{e(tipp[1])}</p></article></div></div>"""]
    if news:
        teile.append(f'<div class="shead" style="margin-top:24px;--c:#8b5cf6"><span class="sicon">📚</span><h2>Neu: Anleitungen & Ideen aus dem Netz</h2>'
                     f'<span class="linie"></span></div><div class="grid">'
                     + "".join(karte(a, r_werk) for a in news) + "</div>")
    teile.append("</section>")
    return "\n".join(teile)


def solar_html(r, liste, angebote=()) -> str:
    tipp = werkstatt.solar_heute(dt.date.today().toordinal()) if werkstatt and hasattr(werkstatt, "solar_heute") else None
    ausr = getattr(werkstatt, "AUSRICHTUNGEN", {"Süd, senkrecht am Geländer": 0.7}) if werkstatt else {"Süd, senkrecht am Geländer": 0.7}
    basis = getattr(werkstatt, "ERTRAG_PRO_KWP", 1000) if werkstatt else 1000
    opts = "".join(f'<option value="{f}"{" selected" if "senkrecht" in n and "Süd" in n else ""}>{e(n)}</option>' for n, f in ausr.items())
    teile = [f"""<section class="sec" id="r-solar" style="--c:{farbe(r)}"><div class="shead"><span class="sicon">🌞</span>
<h2>{e(r['titel'])}</h2><span class="linie"></span><span class="anz">{len(liste)} Meldungen</span></div>
<div class="wgrid" style="margin-bottom:16px"><article class="wcard rechner"><span class="eyebrow" style="--c:#d97706">☀️ Ersparnis-Rechner</span>
<h3>Was bringt dir ein Balkonkraftwerk?</h3>
<div class="felder">
<label>Modulleistung <b><span id="wpw">900</span> Wp</b><input id="wp" type="range" min="300" max="2000" step="50" value="900"></label>
<label>Montage<select id="au">{opts}</select></label>
<label>Speicher<select id="sp"><option value="0" data-ev="35">ohne Speicher</option><option value="1" data-ev="55">1 kWh</option>
<option value="2" data-ev="70" selected>2 kWh</option><option value="5" data-ev="80">5 kWh</option></select></label>
<label>Eigenverbrauch <b><span id="evw">70</span> %</b><input id="ev" type="range" min="20" max="100" step="5" value="70"></label>
<label>Strompreis (€/kWh)<input id="pr" type="number" min="0.1" max="1" step="0.01" value="0.35"></label>
<label>Kaufpreis (€)<input id="kp" type="number" min="0" step="10" value="850"></label></div>
<div class="ergebnis"><div><small>Ertrag / Jahr</small><b id="r1">–</b></div><div><small>selbst genutzt</small><b id="r2">–</b></div>
<div class="gruen"><small>Ersparnis / Jahr</small><b id="r3">–</b></div><div><small>hat sich bezahlt nach</small><b id="r4">–</b></div></div>
<p class="werkzeug">Grobe Schätzung für den Raum Göppingen (ca. {basis} kWh pro kWp bei optimaler Lage, max. 800-W-Wechselrichter).
Genauer für deine Adresse: <a href="https://re.jrc.ec.europa.eu/pvg_tools/de/" target="_blank" rel="noopener" style="text-decoration:underline">PVGIS-Rechner der EU</a>.</p></article>
<div class="wside">{f'<article class="wcard tipp mitbild" style="background:linear-gradient(135deg,#f59e0b,#ea580c)">{aussehen.titelbild("solar")}<div class="kt"><span class="eyebrow">Solar-Tipp des Tages</span><h3>{e(tipp[0])}</h3><p>{e(tipp[1])}</p></div></article>' if tipp else ''}
<article class="wcard"><span class="eyebrow" style="--c:#16a34a">🔌 Passt zu deinem EcoTracker</span><p style="margin-top:8px;font-size:13.5px">
Angebote mit Speicher zeigt die Zeitung nur, wenn der Speicher den everHome EcoTracker am Stromzähler nutzen kann – ohne Smart Meter im Sicherungskasten.</p>
<ul class="ecol">{"".join(f"<li><b>{'✅' if st == 'ja' else '⚠️' if st == 'beta' else '❌'} {e(n)}</b> – {e(h)}</li>" for _, n, st, h in ECOTRACKER)}</ul>
<p class="werkzeug">Stand Nov. 2026 laut Herstellern und Tests. Vor dem Kauf auf <a href="https://everhome.cloud/de/kompatible-geraete-fuer-den-ecotracker" target="_blank" rel="noopener" style="text-decoration:underline">everhome.cloud</a> gegenprüfen.</p></article>
<article class="wcard"><span class="eyebrow" style="--c:#d97706">📋 Die Regeln 2026</span><p style="margin-top:8px">Bis <b>800 W</b> Wechselrichter und <b>2.000 Wp</b> Module:
keine Anmeldung beim Netzbetreiber, aber Eintrag im <b>Marktstammdatenregister</b> innerhalb eines Monats. Ein Speicher wird dort gesondert angemeldet.</p></article></div></div>
<script>(function(){{const B={basis},$=i=>document.getElementById(i);function rechne(){{const wp=+$('wp').value,f=+$('au').value,ev=+$('ev').value/100,
pr=+$('pr').value||0,kp=+$('kp').value||0;$('wpw').textContent=wp;$('evw').textContent=Math.round(ev*100);
const sp=+$('sp').value;let kwh=Math.min(wp/1000*B*f,sp?1800:1040);
let selbst=kwh*(0.35+Math.max(ev-0.35,0)*0.9);selbst=Math.min(selbst,1800);const eur=selbst*pr;$('r1').textContent=Math.round(kwh)+' kWh';
$('r2').textContent=Math.round(selbst)+' kWh';$('r3').textContent=Math.round(eur)+' €';$('r4').textContent=eur>0&&kp>0?(kp/eur).toFixed(1).replace('.',',')+' Jahren':'–';}}
['wp','au','ev','pr','kp'].forEach(i=>$(i).addEventListener('input',rechne));
$('sp').addEventListener('input',()=>{{$('ev').value=$('sp').selectedOptions[0].dataset.ev;rechne();}});rechne();}})();</script>"""]
    if werkstatt and hasattr(werkstatt, "ersparnis_anlage"):
        zeilen = ""
        for name, wp, sp, preis in werkstatt.ANLAGEN_BEISPIELE:
            x = werkstatt.ersparnis_anlage(wp, sp, preis)
            zeilen += (f"<tr><td>{e(name)}</td><td>{de_zahl(x['preis'])} €</td><td>{de_zahl(x['kwh'])} kWh</td><td>{de_zahl(x['selbst'])} kWh</td>"
                       f"<td class='gr'>{x['euro']} €</td><td><b>{de_zahl(x['jahre'], 1)} Jahre</b></td></tr>")
        teile.append(f"""<article class="wcard" style="margin-bottom:16px;overflow-x:auto"><span class="eyebrow" style="--c:#d97706">🔋 Rechenbeispiele nach Größe</span>
<h3>400 bis 2.000 Wp, mit und ohne Speicher – für {e(WOHNORT['name'])} / Göppingen</h3><table class="bsp"><tr><th>Anlage</th><th>Preis ca.</th><th>Ertrag/Jahr</th><th>selbst genutzt</th>
<th>Ersparnis/Jahr</th><th>lohnt sich nach</th></tr>{zeilen}</table><p class="werkzeug">Annahmen: ca. 1.000 kWh pro kWp bei optimaler Lage, Montage senkrecht am Südbalkon, 0,35 €/kWh, Haushalt ca. 3.000 kWh/Jahr, 800-W-Wechselrichter, Speicher mit ca. 230 Ladezyklen/Jahr und 10 % Verlust, typische Set-Preise Nov. 2026. Akkus halten ca. 8–15 Jahre.</p></article>""")
        gerechnet = angebote_durchrechnen(angebote)
        if gerechnet:
            zeilen = ""
            for a, w, x, art in sorted(gerechnet, key=lambda t: t[2]["jahre"]):
                lst = (f"{de_zahl(w['wp'])} Wp" if w["wp"] else "–") + (f" + {de_zahl(w['kwh'], 1)} kWh" if w["kwh"] else "")
                zeilen += (f"<tr><td><a href='{e(link(a))}' target='_blank' rel='noopener' style='text-decoration:underline'>{e(kuerzen(schlagzeile(a), 90))}</a>"
                           f"<br><small style='color:var(--tx3)'>{e(a.get('quelle') or '')} · {e(art)}</small></td><td>{lst}</td>"
                           f"<td>{de_zahl(w['preis'])} €</td><td class='gr'>{x['euro']} €</td><td><b>{de_zahl(x['jahre'], 1)} Jahre</b></td></tr>")
            teile.append(f"""<article class="wcard" style="margin-bottom:16px;overflow-x:auto"><span class="eyebrow" style="--c:#16a34a">🏷️ Aktuelle Angebote durchgerechnet</span>
<h3>Lohnt sich das Angebot? Sortiert nach Amortisation</h3><table class="bsp"><tr><th>Angebot</th><th>Leistung</th><th>Preis</th>
<th>Ersparnis/Jahr</th><th>lohnt sich nach</th></tr>{zeilen}</table>
<p class="werkzeug">Leistung, Speicher und Preis werden aus der Angebotsüberschrift gelesen – bitte vor dem Kauf prüfen (Versand, Halterung, Lieferumfang).
Reine Speicher-Angebote sind als Nachrüstung zu einer vorhandenen 1.000-Wp-Anlage gerechnet. Gleiche Annahmen wie oben.
Es stehen nur Angebote hier, die mit dem EcoTracker funktionieren (✅) oder eingeschränkt laufen (⚠️) – oder Sets ohne Speicher (☀️).</p></article>""")
    if liste:
        erste = max(liste[:3], key=lambda a: a["punkte"] + (4 if a["bild"] else 0))
        teile.append('<div class="grid">' + karte(erste, r, gross=True) + "".join(karte(a, r) for a in liste if a is not erste) + "</div>")
    teile.append("</section>")
    return "\n".join(teile)


AKZENT = {"gs": "#a90432", "national": "#0ea5e9", "bundesliga": "#e11d48", "europa": "#6366f1", "boxen": "#f97316",
          "welt": "#2563eb", "werkstatt": "#8b5cf6", "claude": "#d97757", "ki": "#14b8a6", "smarthome": "#0891b2",
          "tv": "#db2777", "gesundheit": "#16a34a", "balkon": "#eab308", "solar": "#f59e0b", "smartideen": "#0d9488", "tueftler": "#0891b2", "neuheiten": "#9333ea", "claudesmart": "#c2410c", "formel1": "#ff1801", "nachgebaut": "#4f46e5", "kimedizin": "#0e7490", "creami": "#db2777", "tvpi": "#be185d", "geraete": "#0369a1", "diabetes": "#15803d", "lokal": "#0f766e", "community": "#9333ea", "forschung": "#059669", "technik": "#64748b", "visionen": "#7c3aed",
          "erfinder": "#ea580c", "galvanik": "#0e7490", "kineu": "#0d9488", "prompts": "#7c3aed", "kialltag": "#2563eb", "appbau": "#db2777",
          "tvlook": "#9333ea", "angebote": "#dc2626", "druck3d": "#ea580c",
          "haare": "#b45309", "sexualitaet": "#be123c", "magen": "#0f766e"}
ICONS = {"gs": "🦁", "national": "🌍", "bundesliga": "⚽", "europa": "🏆", "boxen": "🥊", "welt": "🌐",
         "werkstatt": "🛠️", "claude": "✳️", "ki": "🤖", "smarthome": "🏠", "gesundheit": "🩺", "smartideen": "💡", "tueftler": "🔧", "neuheiten": "✨", "claudesmart": "🏠", "formel1": "🏎️", "nachgebaut": "🧩", "kimedizin": "🧠", "creami": "🍦", "tvpi": "🍓", "geraete": "🔌", "diabetes": "🩸", "lokal": "📍", "community": "🧑‍💻", "solar": "🌞", "balkon": "🏷️", "tv": "📽️", "forschung": "🧬",
         "technik": "⚙️", "visionen": "🚀", "erfinder": "💡", "galvanik": "🏭", "kineu": "🤖", "prompts": "✍️", "kialltag": "🔌",
         "appbau": "📱", "tvlook": "📺", "angebote": "🏷️", "druck3d": "🧊",
         "haare": "💇", "sexualitaet": "❤️", "magen": "🍽️"}


def bild_einbetten(ausgabe):
    """Lädt Fotos herunter und bettet sie ins Druck-HTML ein (PDF wird dadurch eigenständig)."""
    offen = [a for _, l in ausgabe for a in l if a["bild"].startswith("http")]

    def hole(a):
        daten, typ, _ = laden(a["bild"], 4_000_000)
        typ = typ.split(";")[0].strip()
        if not typ.startswith("image/") or len(daten) >= 4_000_000:
            raise ValueError("kein Bild")
        try:   # mit Pillow (optional) verkleinern -> PDF bleibt handlich
            import io
            from PIL import Image
            bild = Image.open(io.BytesIO(daten)).convert("RGB")
            bild.thumbnail((1000, 1000))
            puffer = io.BytesIO()
            bild.save(puffer, "JPEG", quality=72, optimize=True)
            daten, typ = puffer.getvalue(), "image/jpeg"
        except Exception:
            pass
        return a, f"data:{typ};base64," + base64.b64encode(daten).decode()

    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
        for fut in concurrent.futures.as_completed([pool.submit(hole, a) for a in offen]):
            try:
                a, uri = fut.result()
                a["bild_druck"] = uri
            except Exception:
                pass


def foto(a, r, klasse="foto", extra=""):
    src = a.get("bild_druck") or (a["bild"] if a["bild"].startswith("data:") else "")
    if src:
        return f'<div class="{klasse}" style="background-image:url(\'{src}\')">{extra}</div>'
    k = farbe(r)
    return (f'<div class="{klasse} leer" style="--a:{k};--b:#0f172a">{extra}'
            f'<span class="wort H">{e(r["titel"])}</span></div>')


def hat_foto(a) -> bool:
    return bool(a.get("bild_druck") or a["bild"].startswith("data:"))


def groesse(titel: str, basis: float) -> str:
    n = len(titel)
    faktor = 1.0 if n <= 45 else .86 if n <= 70 else .74 if n <= 100 else .64
    return f"font-size:{basis * faktor:.1f}pt"


MSN_CSS = """
body{background:linear-gradient(135deg,#c9d6ff 0%,#e2e2f5 35%,#f5e1ea 70%,#ffe9d6 100%) fixed;min-height:100vh}
@media(prefers-color-scheme:dark){body{background:linear-gradient(135deg,#0f172a,#1e1b4b 50%,#3b0d2a) fixed}}
.mkopf{position:sticky;top:0;z-index:30;background:color-mix(in srgb,var(--fl) 78%,transparent);backdrop-filter:blur(18px);
 -webkit-backdrop-filter:blur(18px);border-bottom:1px solid var(--rand)}
.mkin{max-width:1440px;margin:0 auto;padding:0 18px;display:flex;align-items:center;gap:14px;height:58px}
.mlogo{font:700 21px "Space Grotesk",Inter,sans-serif;letter-spacing:-.02em;white-space:nowrap}
.mlogo .b2{font-weight:400;background:linear-gradient(90deg,#8b5cf6,#ec4899,#f59e0b);-webkit-background-clip:text;background-clip:text;color:transparent}
.suche{flex:1;max-width:520px;margin:0 auto;display:flex;align-items:center;gap:8px;background:var(--fl);border:1px solid var(--rand);
 border-radius:999px;padding:0 14px;height:40px;box-shadow:0 1px 3px rgba(0,0,0,.06)}
.suche input{flex:1;border:0;background:transparent;font:inherit;color:var(--tx);outline:none}
.mtabs{max-width:1440px;margin:0 auto;padding:0 18px;display:flex;gap:4px;overflow-x:auto;scrollbar-width:none;height:46px;align-items:center}
.mtabs::-webkit-scrollbar{display:none}
.mtabs a{flex:0 0 auto;padding:7px 14px;border-radius:10px;font-weight:500;font-size:14.5px;color:var(--tx2);cursor:pointer}
.mtabs a:hover{background:var(--fl2);color:var(--tx)}
.mtabs a.an{background:color-mix(in srgb,#2563eb 12%,var(--fl));color:#2563eb;font-weight:600}
.mpanel{max-width:1440px;margin:16px auto 30px;padding:18px;background:color-mix(in srgb,var(--fl) 62%,transparent);
 backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-radius:22px;border:1px solid var(--rand)}
.tab{display:none}.tab.an{display:block}
.mgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));grid-auto-rows:minmax(318px,auto);grid-auto-flow:dense;gap:14px}
.mc{position:relative;background:var(--fl);border-radius:14px;overflow:hidden;display:flex;flex-direction:column;border:1px solid var(--rand);
 box-shadow:0 1px 2px rgba(0,0,0,.05);transition:box-shadow .15s,transform .15s}
.mc:hover{box-shadow:0 10px 28px rgba(15,23,42,.16);transform:translateY(-2px)}
.mc .mi{flex:0 0 185px;background:var(--fl2) center/cover}
.mc .mi.leer{display:flex;align-items:center;justify-content:center;font-size:54px;background:linear-gradient(135deg,var(--c),#0f172a)}
.mc .mb{padding:10px 14px 14px;display:flex;flex-direction:column;gap:6px;flex:1}
.ms{display:flex;align-items:center;gap:6px;font-size:12px;color:var(--tx3);white-space:nowrap;overflow:hidden}
.ms b{color:var(--tx2);font-weight:600;overflow:hidden;text-overflow:ellipsis}
.av{flex:0 0 18px;height:18px;border-radius:5px;background:var(--c);color:#fff;font:700 10.5px Inter,sans-serif;display:flex;align-items:center;justify-content:center}
.mc h3{font:600 16.5px/1.3 Inter,system-ui,sans-serif;letter-spacing:-.01em;display:-webkit-box;-webkit-line-clamp:6;-webkit-box-orient:vertical;overflow:hidden;flex:0 0 auto}
.mc .neu{position:absolute;top:10px;left:10px;background:#2563eb;color:#fff;font-size:10.5px;font-weight:700;padding:2px 8px;border-radius:999px}
.mc.ov{grid-column:span 2;min-height:318px}
.mc.ov .mi{position:absolute;inset:0;flex:none}
.mc.ov::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 35%,rgba(0,0,0,.82))}
.mc.ov .mb{position:absolute;left:0;right:0;bottom:0;z-index:2;padding:18px 20px}
.mc.ov h3{color:#fff;font-size:24px;-webkit-line-clamp:5}
@media(max-width:640px){.mc.ov{min-height:0}.mc.ov .mi{position:static;flex:0 0 210px}.mc.ov::after{display:none}.mc.ov .mb{position:static;padding:10px 14px 14px}.mc.ov h3{color:var(--tx);font-size:19px}.mc.ov .ms{color:var(--tx3)!important}.mc.ov .ms b{color:var(--tx2)!important}.mc.ov .kf{color:var(--c)!important}}.mc.ov .ms,.mc.ov .ms b{color:rgba(255,255,255,.85)}
.hero{grid-column:span 2;position:relative;border-radius:14px;overflow:hidden;background:#111;margin:0;display:block;min-height:0}
.hero .slide{position:absolute;inset:0;opacity:0;transition:opacity .6s;display:block}
.hero .slide.an{opacity:1;z-index:1}
.hero .slide .mi{position:absolute;inset:0;background:#333 center/cover}
.hero .slide::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 30%,rgba(0,0,0,.85))}
.hero .mb{position:absolute;left:0;right:0;bottom:22px;z-index:2;padding:0 22px;color:#fff}
.hero h2{font:700 26px/1.2 Inter,system-ui,sans-serif;letter-spacing:-.015em;margin-top:6px;text-shadow:0 1px 8px rgba(0,0,0,.4)}
.hero .ms,.hero .ms b{color:rgba(255,255,255,.88)}
.hpfeil{position:absolute;top:50%;transform:translateY(-50%);z-index:3;width:34px;height:52px;border:0;background:rgba(0,0,0,.45);color:#fff;
 font-size:20px;cursor:pointer;border-radius:6px}
.hpfeil.l{left:8px}.hpfeil.r{right:8px}
.punkte{position:absolute;bottom:8px;left:0;right:0;z-index:3;display:flex;justify-content:center;gap:5px}
.punkte i{width:7px;height:7px;border-radius:50%;background:rgba(255,255,255,.45)}.punkte i.an{background:#fff;width:18px;border-radius:4px}
.wg{background:var(--fl);border-radius:14px;border:1px solid var(--rand);padding:14px 16px;overflow:hidden;display:flex;flex-direction:column}
.wg h4{font:600 14px Inter,sans-serif;display:flex;align-items:center;gap:6px;margin-bottom:8px}
.wetterw{background:linear-gradient(160deg,#1e3a8a,#1e40af 45%,#0f172a);color:#fff;border:0}
.wetterw h4{color:#fff}
.wjetzt{display:flex;align-items:center;gap:10px}
.wjetzt b{font:300 46px Inter,sans-serif}.wjetzt .wtx{font-size:13px;opacity:.9;margin-left:auto;text-align:right;max-width:130px}
.wtage{display:grid;grid-template-columns:repeat(5,1fr);gap:4px;margin-top:auto;text-align:center;font-size:12px}
.wtage div{background:rgba(255,255,255,.08);border-radius:10px;padding:6px 0}
.wtage small{display:block;opacity:.75}.wtage .mn{opacity:.7}
.wsolar{font-size:12px;background:rgba(255,212,0,.16);border-radius:8px;padding:6px 8px;margin:8px 0}
.topst{grid-row:span 2}
.topst a{display:block;padding:9px 0;border-bottom:1px solid var(--rand)}
.topst a:last-child{border:0}
.topst a b{display:block;font-size:14px;line-height:1.3;font-weight:600}
.topst .ms{margin-bottom:3px}
.werkw{background:linear-gradient(135deg,#7c3aed,#db2777);color:#fff;border:0}
.werkw h4,.werkw p{color:#fff}.werkw .t{font:700 19px/1.2 "Space Grotesk",Inter,sans-serif;margin:4px 0 8px}
.wbtn{margin-top:auto;align-self:flex-start;background:#fff;color:#111;font-weight:600;font-size:13px;padding:7px 13px;border-radius:999px;cursor:pointer;border:0}
.solarw{background:linear-gradient(160deg,#f59e0b,#ea580c);color:#fff;border:0}.solarw h4{color:#fff}
.solarw .gross{font:300 40px Inter,sans-serif}
.heimat{display:grid;grid-template-columns:1.25fr 1.35fr 1fr;grid-template-areas:"w l m" "s l t";gap:14px;margin-bottom:14px}
.heimat .ht{grid-area:t}.heimat .hw{grid-area:w}.heimat .hl5{grid-area:l}.heimat .hm{grid-area:m}.heimat .hs{grid-area:s}
.heimat>div>.wg{height:100%}
.heimat .wetterw .wjetzt b{font-size:58px}.heimat .wetterw .wtage{margin-top:12px}
.terminw .tz{display:flex;gap:10px;padding:7px 0;border-bottom:1px solid var(--rand);font-size:13.5px}
.terminw .tz b{flex:0 0 108px;white-space:nowrap;color:#0f766e;font-size:12.5px}.terminw .tz span{flex:1}
.rgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:18px;margin-top:6px}
.creamiw{background:linear-gradient(135deg,#ec4899,#f59e0b);color:#fff;border:0;flex-direction:row;align-items:center;gap:6px}
.creamiw h4,.creamiw p{color:#fff}.creamiw .t{font:700 20px/1.2 "Space Grotesk",Inter,sans-serif;margin:4px 0 8px}
.cwbild{flex:0 0 auto;filter:drop-shadow(0 6px 10px rgba(0,0,0,.2))}
.creami{display:flex;flex-direction:column;gap:18px}
.chero{display:flex;align-items:center;gap:16px;justify-content:space-between;padding:26px 28px;border-radius:22px;color:#fff;overflow:hidden;
 background:linear-gradient(120deg,#ec4899 0%,#f472b6 35%,#fb923c 75%,#facc15 100%);box-shadow:0 12px 30px rgba(236,72,153,.3)}
.chero h2{font:800 34px/1.1 "Space Grotesk",Inter,sans-serif;margin:6px 0 8px}.chero p{max-width:520px;opacity:.95}
.chwaffeln{display:flex;flex-wrap:wrap;justify-content:flex-end;max-width:360px;filter:drop-shadow(0 6px 8px rgba(0,0,0,.18))}
.rezept{background:var(--fl);border-radius:20px;overflow:hidden;border:1px solid var(--rand);box-shadow:var(--schatten);display:flex;flex-direction:column}
.rezept.gross{flex-direction:row}.rezept.gross .rbild{flex:0 0 40%;min-height:340px}
.rbild{position:relative;display:flex;align-items:center;justify-content:center;padding:16px;min-height:180px}
.rbild.mitfoto{padding:0;overflow:hidden}.rfoto{width:100%;height:100%;min-height:200px;object-fit:cover;display:block}
.rezept.gross .rfoto{position:absolute;inset:0;height:100%}
.fquelle{position:absolute;left:0;right:0;bottom:0;font-size:10.5px;color:#fff;background:linear-gradient(transparent,rgba(0,0,0,.65));padding:14px 10px 5px;
 white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.chfoto{position:relative;flex:0 0 300px;height:190px;border-radius:16px;overflow:hidden;box-shadow:0 10px 24px rgba(0,0,0,.25)}
.hfoto{width:100%;height:100%;object-fit:cover;display:block}
.cwfoto{width:110px;height:110px;object-fit:cover;border-radius:50%;border:4px solid rgba(255,255,255,.7)}
.rbild svg{filter:drop-shadow(0 10px 14px rgba(0,0,0,.18))}
.rprog{position:absolute;left:14px;top:14px;color:#fff;font:700 12px Inter,sans-serif;padding:4px 10px;border-radius:999px}
.rtext{padding:18px 22px 22px;flex:1}.rtext h3{font:700 22px/1.2 "Space Grotesk",Inter,sans-serif;margin:6px 0 10px}
.rezept.gross .rtext h3{font-size:30px}
.rinfo{display:flex;flex-wrap:wrap;gap:6px}.rinfo span{font-size:12.5px;font-weight:600;padding:4px 10px;border-radius:999px;background:var(--fl2)}
.rezept .rk{display:block;margin:14px 0 6px;font-size:12px;text-transform:uppercase;letter-spacing:.08em;color:#be185d}
.zut{margin:0 0 4px 18px;font-size:14.5px;line-height:1.6}
.rschritte{margin:0 0 4px 20px;font-size:14.5px;line-height:1.55}.rschritte li{margin-bottom:3px}
.rtop{margin-top:12px;border-left:4px solid;border-radius:10px;padding:9px 12px;font-size:14px;color:#3b2416}
.ctipp{display:flex;gap:16px;align-items:center;padding:20px 24px;border-radius:20px;color:#fff;background:linear-gradient(135deg,#7c3aed,#db2777)}
.ctipp h3{font:700 21px "Space Grotesk",Inter,sans-serif;margin:4px 0 6px}.ctipp p{opacity:.95}
.ctico{flex:0 0 58px;height:58px;border-radius:50%;background:rgba(255,255,255,.2);display:flex;align-items:center;justify-content:center;font-size:30px}
.czw{font:700 21px "Space Grotesk",Inter,sans-serif;margin-top:6px}
.pgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:12px}
.pchip{background:var(--fl);border:1px solid var(--rand);border-radius:16px;padding:14px;display:flex;flex-direction:column;gap:4px}
.pchip span{font-size:28px}.pchip b{font-size:15px}.pchip small{color:var(--tx2);font-size:12.5px;line-height:1.35}
.tgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px}
.tkarte{background:var(--fl2);border-radius:14px;padding:12px 14px}.tkarte p{font-size:13.5px;color:var(--tx2);margin-top:4px}
@media(max-width:760px){.chfoto{flex-basis:auto;width:100%;height:180px}.rezept.gross{flex-direction:column}.rezept.gross .rbild{min-height:240px}.chero{flex-direction:column;align-items:flex-start;padding:22px}
 .chero h2{font-size:28px}.chwaffeln{justify-content:flex-start}.rezept.gross .rtext h3{font-size:24px}}
.aufklapp{margin-top:16px}.aufklapp summary{cursor:pointer;font:700 17px "Space Grotesk",Inter,sans-serif;list-style:none}
.aufklapp summary::after{content:" ▾";color:var(--tx3)}.aufklapp[open] summary{margin-bottom:10px}
.ecob{align-self:flex-start;font-size:11.5px;font-weight:700;padding:2px 8px;border-radius:999px;background:#dcfce7;color:#166534}
.ecob.beta{background:#fef3c7;color:#92400e}.ecob.ohne{background:#fef9c3;color:#713f12}
.ecol{list-style:none;margin:8px 0;display:flex;flex-direction:column;gap:5px;font-size:13px}
.kf{margin-top:auto;font-size:12.5px;font-weight:600;color:var(--c)}.mc.ov .kf{color:#fff}
.leser{position:fixed;inset:0;z-index:100;background:rgba(10,12,20,.6);backdrop-filter:blur(4px);overflow-y:auto;padding:30px 12px}
.leser[hidden]{display:none}
.lkarte{position:relative;max-width:720px;margin:0 auto;background:var(--fl);border-radius:18px;overflow:hidden;box-shadow:0 20px 60px rgba(0,0,0,.4)}
.lzu{position:absolute;top:10px;right:10px;z-index:2;width:38px;height:38px;border-radius:50%;border:0;background:rgba(0,0,0,.55);color:#fff;font-size:18px;cursor:pointer}
.lbild{aspect-ratio:16/9;background:var(--fl2) center/cover}
.ltext{padding:22px 24px 26px}.ldach{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#d0021b}
.ltext h2{font:700 26px/1.2 Inter,system-ui,sans-serif;margin:6px 0 12px}
.ltext p{font-size:16.5px;line-height:1.6;margin-bottom:12px}.ltext .lvs{font-weight:600}
.lfazit{background:color-mix(in srgb,#d0021b 9%,var(--fl));border-left:4px solid #d0021b;border-radius:8px;padding:12px 14px;margin:16px 0;font-size:15.5px}
.lfazit b{display:block;color:#d0021b;font-size:12px;letter-spacing:.08em;text-transform:uppercase;margin-bottom:4px}
.lfuss{font-size:13px;color:var(--tx3)}.lfuss a{color:#2563eb;font-weight:600}
.lokalw .lz{display:flex;gap:10px;align-items:center;padding:8px 0;border-bottom:1px solid var(--rand)}
.lokalw .lz:last-of-type{border:0}
.lokalw .ln{flex:0 0 24px;height:24px;border-radius:50%;background:#0f766e;color:#fff;font:700 13px Inter,sans-serif;display:flex;align-items:center;justify-content:center}
.lokalw .lb{flex:0 0 64px;height:46px;border-radius:8px;background:var(--fl2) center/cover}
.lokalw .lt b{display:block;font-size:14px;line-height:1.3;font-weight:600}.lokalw .lt small{color:var(--tx3);font-size:12px}
.lokalw .wbtn{background:#0f766e;color:#fff;margin-top:8px}
@media(max-width:1000px){.heimat{grid-template-columns:1fr 1fr;grid-template-areas:"w l" "s l" "m t"}}
@media(max-width:640px){.heimat{grid-template-columns:1fr;grid-template-areas:"w" "l" "t" "m" "s"}}
.muellw .mz{display:flex;align-items:center;gap:8px;padding:6px 0;border-bottom:1px solid var(--rand);font-size:13.5px}
.muellw .mz i{flex:0 0 12px;height:12px;border-radius:3px}.muellw .mz span{flex:1}.muellw .mz small{display:block;color:var(--tx2);font-size:11.5px}
.muellw .mz b{font-size:13px;white-space:nowrap}.muellw .mz.bald b{background:#d0021b;color:#fff;padding:2px 7px;border-radius:6px}
.muellw .raus{color:#d0021b;font-weight:700}.muellw .mfuss{font-size:12px;color:var(--tx2);margin-top:8px}.muellw .mfuss a{text-decoration:underline}
.sbalken{display:flex;align-items:flex-end;gap:2px;height:110px;margin:12px 0 18px}
.sbalken span{flex:1;background:#f59e0b;border-radius:3px 3px 0 0;position:relative;min-width:3px}
.sbalken span.heute{background:repeating-linear-gradient(45deg,#fbbf24,#fbbf24 4px,#fde68a 4px,#fde68a 8px);outline:1px dashed #d97706}
.sbalken em{position:absolute;bottom:-16px;left:0;right:0;text-align:center;font-size:9px;font-style:normal;color:var(--tx2)}
.sbalken.klein{height:46px;margin:6px 0 10px}.sbalken.klein span{background:rgba(255,255,255,.85)}.sbalken.klein span.heute{background:#fde68a}
.sbalken.klein em{display:none}
.rueckb{margin-top:16px}.rbnav{display:flex;gap:8px;align-items:center;margin:10px 0 12px}
.rbnav button{width:40px;height:40px;border-radius:50%;border:1px solid var(--rand);background:var(--fl2);font-size:22px;cursor:pointer;color:inherit}
.rbnav button:disabled{opacity:.35}.rbnav select{flex:1;max-width:240px;height:40px;border-radius:10px;font-size:15px;padding:0 10px}
.rueckb .ergebnis{grid-template-columns:repeat(auto-fit,minmax(120px,1fr))}
.rbtab{overflow-x:auto;margin-top:6px}.rbtab table{border-collapse:collapse;width:100%;font-size:12.5px;text-align:right}
.rbtab th,.rbtab td{padding:6px 5px;border-bottom:1px solid var(--rand);white-space:nowrap}.rbtab th{text-align:center;color:var(--tx2)}
.rbtab td[data-m]{cursor:pointer}.rbtab td[data-m]:hover,.rbtab td.an{background:#fde68a;color:#111;border-radius:6px}
.rbtab td.leer{color:var(--tx2);text-align:center}.rbtab td.sum{font-weight:700;background:var(--fl2)}
.monatk .ergebnis{grid-template-columns:repeat(auto-fit,minmax(120px,1fr))}
.zeitw{flex-direction:row;gap:14px;align-items:center}
.zeitw .cv{flex:0 0 120px;height:170px;border-radius:6px;background:#fff center/cover;box-shadow:0 8px 20px rgba(0,0,0,.25);transform:rotate(-2deg)}
.zeitw .btns{display:flex;flex-direction:column;gap:6px;margin-top:10px}
.zeitw .btns a{font-size:13px;font-weight:600;padding:7px 12px;border-radius:999px;background:var(--fl2);text-align:center}
.zeitw .btns a.rot{background:#d0021b;color:#fff}
.rkopf2{display:flex;align-items:center;gap:10px;margin:22px 4px 12px}
.rkopf2:first-child{margin-top:4px}
.rkopf2 h2{font:700 21px "Space Grotesk",Inter,sans-serif}.rkopf2 .linie{flex:1;height:1px;background:var(--rand)}
.mehr{display:block;margin:16px auto 0;font:600 14px Inter,sans-serif;padding:10px 22px;border-radius:999px;border:1px solid var(--rand);background:var(--fl);color:var(--tx);cursor:pointer}
.versteckt{display:none!important}
.leerhinweis{padding:30px;text-align:center;color:var(--tx3)}
@media(max-width:640px){.mgrid{grid-template-columns:1fr;grid-auto-rows:auto}.mc{min-height:300px}.mc .mi{flex-basis:190px}
 .hero,.mc.ov{grid-column:auto;min-height:340px}.topst{grid-row:auto}.suche{display:none}.mpanel{padding:10px;margin:10px 6px;border-radius:16px}
 .zeitw .cv{flex-basis:96px;height:136px}}
"""

MSN_JS = """
(function(){
 const tabs=[...document.querySelectorAll('.mtabs a')], panels=[...document.querySelectorAll('.tab')];
 function zeige(id){ if(!document.getElementById('t-'+id)) id='entdecken';
  tabs.forEach(t=>{const an=t.dataset.t===id;t.classList.toggle('an',an);if(an)t.parentNode.scrollLeft=t.offsetLeft-t.parentNode.clientWidth/2+t.offsetWidth/2;}); panels.forEach(p=>p.classList.toggle('an',p.id==='t-'+id));
  window.scrollTo({top:0}); }
 tabs.forEach(t=>t.addEventListener('click',e=>{e.preventDefault();history.replaceState(null,'','#'+t.dataset.t);zeige(t.dataset.t);}));
 document.querySelectorAll('[data-geh]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();history.replaceState(null,'','#'+b.dataset.geh);zeige(b.dataset.geh);}));
 zeige((location.hash||'#entdecken').slice(1));
 // Karussell
 const sl=[...document.querySelectorAll('.hero .slide')], pk=[...document.querySelectorAll('.punkte i')]; let i=0, tm;
 function geh(n){ if(!sl.length) return; i=(n+sl.length)%sl.length; sl.forEach((s,k)=>s.classList.toggle('an',k===i)); pk.forEach((p,k)=>p.classList.toggle('an',k===i)); }
 function auto(){ clearInterval(tm); tm=setInterval(()=>geh(i+1),6500); }
 document.querySelectorAll('.hpfeil').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();geh(i+(b.classList.contains('r')?1:-1));auto();}));
 pk.forEach((p,k)=>p.addEventListener('click',()=>{geh(k);auto();})); geh(0); auto();
 // Mehr laden
 document.querySelectorAll('.mehr').forEach(b=>b.addEventListener('click',()=>{
  b.previousElementSibling.querySelectorAll('.spaeter').forEach(x=>x.classList.remove('spaeter','versteckt')); b.remove();}));
 // Suche
 const q=document.getElementById('q');
 if(q) q.addEventListener('input',()=>{ const w=q.value.trim().toLowerCase();
  if(w){ zeige('alle'); }
  document.querySelectorAll('#t-alle .mc').forEach(c=>c.classList.toggle('versteckt',!!w && !c.dataset.s.includes(w)));
  if(!w) zeige('entdecken'); });
})();
"""

NAV = [("entdecken", "Entdecken", None), ("nachrichten", "Nachrichten", ["lokal", "welt"]),
       ("wissen", "Technik & Erfinder", ["technik", "erfinder", "visionen"]),
       ("galvanik", "⚙️ Bandgalvanik", ["galvanik"]),
       ("druck3d", "🧊 3D-Druck", ["druck3d"]),
       ("ki", "KI", ["kineu", "prompts", "kialltag", "appbau", "werkstatt", "claudesmart", "claude", "ki", "nachgebaut", "community", "tueftler"]),
       ("solar", "Solar", ["solar", "balkon"]), ("smarthome", "Smart Home", ["claudesmart", "geraete", "smartideen", "smarthome"]),
       ("tv", "TV & Beamer", ["neuheiten", "tv", "tvlook", "tvpi"]),
       ("angebote", "🏷️ Angebote", ["angebote"]),
       ("gesundheit", "Gesundheit & Lifestyle", ["diabetes", "kimedizin", "gesundheit", "forschung", "magen", "haare", "sexualitaet"]),   # Aziz 29.12.: Haarausfall vorletzte, Sexualität letzte
       ("creami", "🍦 Ninja CREAMi", ["creami"]),
       ("sport", "Sport", ["gs", "bundesliga", "formel1", "europa", "national", "boxen"]),
       ("zeitung", "📰 Zeitung", "zeitung")]


LESE = {}            # Kurzfassungen für die Lese-Ansicht der Webseite


def lese_schluessel(a, r) -> str:
    """Merkt die Kurzfassung (wenn Claude sie geschrieben hat) und gibt den Schlüssel dafür zurück."""
    ki = a.get("ki") or {}
    if len(ki.get("text") or "") < 250 or not (ki.get("fazit") or ki.get("vorspann")):   # nur echte Claude-Artikel
        return ""
    k = hashlib.sha1(f'{a["link"]}|{a["titel"]}'.encode()).hexdigest()[:10]
    LESE[k] = {"d": dachzeile(a, r), "t": schlagzeile(a), "v": ki.get("vorspann", ""), "x": ki["text"], "f": ki.get("fazit", ""),
               "q": a.get("quelle") or "", "z": rel_zeit(a.get("datum")), "l": link(a), "b": a["bild"]}
    return k


def eco_kachel(a) -> str:
    st = a.get("eco")
    if not st or not ist_angebot(a) or not eco_badge(st[0]):
        return ""
    return f'<span class="ecob {st[0]}" title="{e(st[2])}">{e(eco_badge(st[0]))}{" · " + e(st[1]) if st[1] else ""}</span>'


def bild_kachel(a, r, sofort=False) -> str:
    """Foto der Meldung; dahinter liegt ein farbiges Symbolbild, falls es fehlt oder nicht lädt."""
    img = (f'<img src="{e(a["bild"])}" alt="" loading="{"eager" if sofort else "lazy"}" decoding="async" referrerpolicy="no-referrer">'
           if a["bild"] else "")
    return f'<div class="mi" data-i="{ICONS.get(r["id"], "📰")}" style="--c:{farbe(r)}">{img}</div>'


def quelle_symbol(a, r) -> str:
    """Rundes Logo der Quelle wie bei Google News, sonst der Anfangsbuchstabe."""
    q = a.get("quelle") or r["titel"]
    host = urllib.parse.urlparse(a["link"]).netloc
    img = (f'<img src="https://www.google.com/s2/favicons?domain={e(host)}&amp;sz=64" alt="" loading="lazy" referrerpolicy="no-referrer">'
           if host and "news.google." not in host else "")
    return f'<span class="av" style="--c:{farbe(r)}">{e(q[:1].upper())}{img}</span>'


def mkarte(a, r, ov=False, spaeter=False) -> str:
    """Meldung als Karte im Google-Stil: großes Bild, Schlagzeile, kurzer Text, Quelle."""
    such = e(f'{schlagzeile(a)} {a["titel"]} {r["titel"]} {a.get("quelle", "")}'.lower())
    kl = "mc" + (" ov" if ov else "") + (" spaeter versteckt" if spaeter else "")
    lk = lese_schluessel(a, r)
    text = anreisser(a, 260 if ov else 150)
    return (f'<a class="{kl}" style="--c:{farbe(r)}" href="{e(link(a))}" target="_blank" rel="noopener" data-s="{such}"'
            f'{f" data-k={lk}" if lk else ""}>{bild_kachel(a, r)}'
            f'{"<span class=neu>NEU</span>" if a.get("neu") else ""}<div class="mb"><h3>{e(schlagzeile(a))}</h3>'
            f'{f"<p class=mt>{e(text)}</p>" if text else ""}{eco_kachel(a)}'
            f'<div class="ms">{quelle_symbol(a, r)}<b>{e(a.get("quelle") or r["titel"])}</b> · {e(rel_zeit(a.get("datum")))}'
            f'{" · 🌐 übersetzt" if a.get("uebersetzt_aus") else ""}</div>'
            f'{"<span class=kf>📖 Kurzfassung lesen</span>" if lk else ""}</div></a>')


def wetter_widget() -> str:
    if not WETTER:
        return ""
    h = WETTER[0]
    tage = "".join(f'<div><small>{"Heute" if i == 0 else WOCHENTAGE[w["datum"].weekday()][:2]}</small>{wetter_symbol(w["code"], "26px")}'
                   f'<b>{w["max"]}°</b> <span class="mn">{w["min"]}°</span></div>' for i, w in enumerate(WETTER[:5]))
    return (f'<div class="wg wetterw"><h4>📍 {e(WOHNORT["name"])}</h4><div class="wjetzt">{wetter_symbol(h.get("jetzt_code", h["code"]), "50px")}'
            f'<b>{h.get("jetzt", h["max"])}°</b><span class="wtx">{e(WETTER_TEXT.get(h["code"], ""))}, Regen {h["regen"]} %, '
            f'{de_zahl(h["sonne_h"], 1)} Std. Sonne</span></div><div class="wsolar">☀️ {BALKON_NAME} heute: ca. <b>{de_zahl(h["solar_kwh"], 1)} kWh</b> '
            f'(≈ {de_zahl(h["solar_kwh"] * 0.35, 2)} €)</div><div class="wtage">{tage}</div></div>').replace(".", ",", 0)


def termine_widget() -> str:
    if not TERMINE:
        return ""
    zeilen = "".join(f'<a class="tz" href="{e(t["link"])}" target="_blank" rel="noopener"><b>{e(wann_zeit(t["zeit"]))}</b>'
                     f'<span>{e(t["titel"])}{" · " + e(t["mehr"]) if t["mehr"] else ""}</span></a>' for t in TERMINE[:7])
    return (f'<div class="wg terminw"><h4>📅 Termine in Ebersbach</h4>{zeilen}'
            f'<p class="mfuss"><a href="https://www.ebersbach.de/veranstaltung" target="_blank" rel="noopener">Alle Veranstaltungen der Stadt →</a></p></div>')


def lokal_widget(liste, r) -> str:
    if not liste:
        return ""
    zeilen = "".join(
        f'<a class="lz" href="{e(link(a))}" target="_blank" rel="noopener"><span class="ln">{i}</span>'
        + (f'<span class="lb"><img src="{e(a["bild"])}" alt="" loading="lazy" referrerpolicy="no-referrer"></span>' if a["bild"] else "")
        + f'<span class="lt"><b>{e(schlagzeile(a))}</b><small>{e(a.get("quelle") or "")} · {e(rel_zeit(a.get("datum")))}</small></span></a>'
        for i, a in enumerate(liste[:5], start=1))
    return (f'<div class="wg lokalw"><h4>📍 Top 5 aus Ebersbach & Göppingen</h4>{zeilen}'
            f'<button class="wbtn" data-geh="nachrichten">Mehr Nachrichten →</button></div>')


# Farben je Sorte: (Eis, dunklerer Rand, Topping-Farben, Hintergrund)
EIS_FARBEN = [
    (["schoko-banane"], "#9b6a43", "#6e4a2e", ["#ffe066", "#3b2416"], "#fff4dc"),
    (["lebkuchen"], "#6b4430", "#4a2e20", ["#f6a04d", "#ffffff"], "#f7e6d6"),
    (["schoko", "cookies"], "#6b3e26", "#4a2a19", ["#f5e6c8", "#3b2416"], "#f3e3d3"),
    (["erdbeer"], "#f7a8c4", "#e07aa0", ["#e63946", "#2a9d8f"], "#ffe4ee"),
    (["himbeer"], "#e86a92", "#c44a73", ["#ffffff", "#7b2d4a"], "#ffe0ea"),
    (["heidelbeer"], "#9a86cf", "#7461ad", ["#3d348b", "#ffffff"], "#ece8fb"),
    (["mango"], "#ffb347", "#e8922a", ["#ffffff", "#ffd166"], "#fff0d9"),
    (["ananas"], "#ffe27a", "#e7c24f", ["#d62828", "#2a9d8f"], "#fff9d8"),
    (["banane"], "#fff0a8", "#e2cf72", ["#7a4a24", "#ffd166"], "#fffbe0"),
    (["pfirsich"], "#ffc69a", "#eea46e", ["#c97b4a", "#ffffff"], "#fff0e4"),
    (["pistazie"], "#b9dc98", "#8fbb6c", ["#5a8f3c", "#ffffff"], "#ecf7e3"),
    (["sahlep"], "#f4e9d6", "#d9c7a8", ["#9c6b3c", "#6aa84f"], "#f9f1e4"),
    (["zitrone"], "#fff59d", "#e3d65f", ["#9ccc65", "#ffffff"], "#fffde3"),
    (["kaffee"], "#b08463", "#8a6244", ["#3b2416", "#f5e6c8"], "#f4ebe2"),
    (["kokos"], "#fffdf6", "#e4ddcb", ["#c9b38a", "#ffffff"], "#f3f0e8"),
    (["haselnuss", "nougat"], "#a8714a", "#7f5232", ["#d9a066", "#3b2416"], "#f5e7da"),
    (["caramel", "karamell"], "#e0b07a", "#c28b52", ["#8c5a2b", "#ffffff"], "#fbeedd"),
    (["spekulatius"], "#d4975f", "#b07440", ["#8c5a2b", "#f5e6c8"], "#f8ead9"),
    (["bratapfel"], "#ecc08f", "#d29d63", ["#b5651d", "#c1121f"], "#fbeee0"),
    (["protein", "vanille"], "#fbefc9", "#e3cf93", ["#e63946", "#457b9d", "#ffd166"], "#fff8e1"),
]


def eis_farbe(name: str):
    n = name.lower()
    for woerter, eis, rand, top, hg in EIS_FARBEN:
        if any(w in n for w in woerter):
            return eis, rand, top, hg
    return "#fbefc9", "#e3cf93", ["#e63946", "#457b9d"], "#fff8e1"


def eis_svg(name: str, hoehe: int = 180) -> str:
    """Gezeichnete Softeis-Waffel in der Farbe der Sorte (keine fremden Fotos nötig)."""
    eis, rand, top, hg = eis_farbe(name)
    import random
    zufall = random.Random(name)
    streusel = "".join(
        f'<rect x="{zufall.uniform(62, 138):.0f}" y="{zufall.uniform(48, 108):.0f}" width="7" height="2.6" rx="1.3" '
        f'fill="{zufall.choice(top)}" transform="rotate({zufall.randint(0, 179)} {zufall.uniform(62, 138):.0f} {zufall.uniform(48, 108):.0f})"/>'
        for _ in range(16))
    punkte = "".join(f'<circle cx="{zufall.uniform(20, 180):.0f}" cy="{zufall.uniform(10, 190):.0f}" r="{zufall.uniform(2, 5):.1f}" '
                     f'fill="#fff" opacity=".55"/>' for _ in range(10))
    return f"""<svg viewBox="0 0 200 200" style="height:{hoehe}px;width:auto;display:block" aria-hidden="true">
<defs><linearGradient id="w{abs(hash(name))%9999}" x1="0" x2="1"><stop offset="0" stop-color="#e9b46b"/><stop offset="1" stop-color="#c98a3e"/></linearGradient></defs>
{punkte}
<path d="M68 112 L100 190 L132 112 Z" fill="url(#w{abs(hash(name))%9999})" stroke="#a8702f" stroke-width="2" stroke-linejoin="round"/>
<path d="M76 122 L120 152 M84 116 L127 140 M73 136 L112 166 M118 118 L82 160 M128 124 L92 176 M104 116 L76 140" stroke="#a8702f" stroke-width="1.6" opacity=".7"/>
<ellipse cx="100" cy="110" rx="38" ry="12" fill="{eis}" stroke="{rand}" stroke-width="2"/>
<path d="M58 108 Q58 86 100 86 Q142 86 142 108 Q142 118 100 118 Q58 118 58 108 Z" fill="{eis}" stroke="{rand}" stroke-width="2"/>
<path d="M66 88 Q66 68 100 68 Q134 68 134 88 Q134 98 100 98 Q66 98 66 88 Z" fill="{eis}" stroke="{rand}" stroke-width="2"/>
<path d="M76 70 Q76 52 100 52 Q124 52 124 70 Q124 79 100 79 Q76 79 76 70 Z" fill="{eis}" stroke="{rand}" stroke-width="2"/>
<path d="M88 54 Q90 36 100 30 Q104 40 112 46 Q114 56 100 58 Q88 58 88 54 Z" fill="{eis}" stroke="{rand}" stroke-width="2"/>
<path d="M72 92 Q86 98 100 94 M80 74 Q92 80 104 76 M64 110 Q82 116 98 112" stroke="#fff" stroke-width="3" opacity=".45" fill="none" stroke-linecap="round"/>
{streusel}</svg>"""


def rezept_karte(rz, gross=False) -> str:
    name, programm, _, zutaten, schritt, topping = rz
    eis, rand, top, hg = eis_farbe(name)
    z = "".join(f"<li>{e(x)}</li>" for x in zutaten)
    prog = programm.split(": ")[-1]
    foto = foto_html(name)
    bild = (f'<div class="rbild{" mitfoto" if foto else ""}" style="background:radial-gradient(circle at 30% 20%,#fff 0,{hg} 55%,{eis} 140%)">'
            f'{foto or eis_svg(name, 230 if gross else 150)}<span class="rprog" style="background:{rand}">{e(prog)}</span></div>')
    inhalt = (f'<div class="rtext"><span class="eyebrow" style="--c:#db2777">{"🍦 Softeis des Tages" if gross else "🍨 Noch eine Idee"}</span>'
              f'<h3>{e(name)}</h3><div class="rinfo"><span>🥄 {len(zutaten)} {"Zutat" if len(zutaten) == 1 else "Zutaten"}</span><span>❄️ 24 Std.</span><span>🍦 bis 4 Waffeln</span></div>'
              f'<b class="rk">Zutaten für 1 Becher (480 ml)</b><ul class="zut">{z}</ul>'
              f'<b class="rk">So geht\'s</b><ol class="rschritte"><li>{e(schritt)}</li><li>In den Swirl-Becher bis höchstens zur Fülllinie füllen.</li>'
              f'<li>24 Stunden gerade einfrieren.</li><li>Programm <b>{e(prog)}</b> wählen und zapfen.</li></ol>'
              f'<div class="rtop" style="background:{hg};border-color:{rand}">✨ <b>Topping:</b> {e(topping)}</div></div>')
    return f'<article class="rezept{" gross" if gross else ""}">{bild}{inhalt}</article>'


CREAMI_FOTOS = {}    # Rezeptname -> {"url", "autor", "lizenz", "seite"}


def creami_fotos_holen():
    """Holt die Foto-Adressen und Urheberangaben von Wikimedia Commons (einmal pro Woche, sonst aus dem Zwischenspeicher)."""
    global CREAMI_FOTOS
    if not creami or not hasattr(creami, "BILDER"):
        return
    pfad = BASIS / "creami_fotos.json"
    try:
        alt = json.loads(pfad.read_text("utf-8"))
    except Exception:
        alt = {}
    namen = dict(creami.BILDER, **{"_titel": creami.TITELBILD})
    frisch = alt.get("_stand", "") >= (dt.date.today() - dt.timedelta(days=7)).isoformat()
    if frisch and all(n in alt for n in namen):
        CREAMI_FOTOS = alt
        return
    neu = {"_stand": dt.date.today().isoformat()}
    datei_zu_name = {"File:" + d: n for n, d in namen.items()}
    titel = list(datei_zu_name)
    try:
        for i in range(0, len(titel), 40):
            url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
                "action": "query", "format": "json", "titles": "|".join(titel[i:i + 40]), "prop": "imageinfo",
                "iiprop": "url|extmetadata", "iiurlwidth": 900})
            req = urllib.request.Request(url, headers={"User-Agent": "MorgenKnaller/1.0 (https://github.com/Postmen1971/zeitung)"})
            with urllib.request.urlopen(req, timeout=25) as r:
                daten = json.loads(r.read().decode())
            norm = {x["to"]: x["from"] for x in daten.get("query", {}).get("normalized", [])}
            for seite in daten.get("query", {}).get("pages", {}).values():
                if "imageinfo" not in seite:
                    continue
                ii = seite["imageinfo"][0]
                m = ii.get("extmetadata", {})
                name = datei_zu_name.get(norm.get(seite["title"], seite["title"]))
                if name:
                    neu[name] = {"url": ii.get("thumburl") or ii["url"], "seite": ii.get("descriptionurl", ""),
                                 "autor": saeubern(m.get("Artist", {}).get("value", ""))[:60] or "unbekannt",
                                 "lizenz": m.get("LicenseShortName", {}).get("value", "")}
        pfad.write_text(json.dumps(neu, ensure_ascii=False), "utf-8")
        CREAMI_FOTOS = neu
        print(f"  CREAMi-Fotos: {len(neu) - 1} von {len(namen)} von Wikimedia Commons geladen")
    except Exception as ex:
        print(f"  CREAMi-Fotos nicht abrufbar ({type(ex).__name__}) – nehme gespeicherte")
        CREAMI_FOTOS = alt


def foto_html(name: str, klasse: str = "rfoto") -> str:
    f = CREAMI_FOTOS.get(name)
    if not f:
        return ""
    return (f'<img class="{klasse}" src="{e(f["url"])}" alt="{e(name)}" loading="lazy">'
            f'<a class="fquelle" href="{e(f["seite"])}" target="_blank" rel="noopener">Foto: {e(f["autor"])} · {e(f["lizenz"])} · Wikimedia Commons</a>')


PROG_SYMBOL = {"Ice Cream": "🍦", "Light Ice Cream": "🪶", "Frozen Yoghurt": "🥣", "Fruiti": "🍓", "Soft Serve Gelato": "🍨", "CreamiFit": "💪"}


def creami_html() -> str:
    if not creami:
        return ""
    jetzt = dt.date.today()
    rz, weitere, tipp = creami.heute(jetzt.toordinal(), jetzt.month)
    progs = "".join(f'<div class="pchip"><span>{PROG_SYMBOL.get(n, "🍦")}</span><b>{e(n)}</b><small>{e(t)}</small></div>'
                    for n, t in creami.PROGRAMME_SOFTEIS)
    anleitung = "".join(f"<li><span>{e(x)}</span></li>" for x in creami.KURZANLEITUNG)
    alle_tipps = "".join(f'<div class="tkarte"><b>💡 {e(t)}</b><p>{e(x)}</p></div>' for t, x in creami.TIPPS)
    eiswaffeln = "".join(f'<span title="{e(r[0])}">{eis_svg(r[0], 64)}</span>' for r in creami.REZEPTE[:9])
    return f"""<section class="creami">
<div class="chero"><div class="chtext"><span class="eyebrow" style="--c:#fff">🍦 Ninja CREAMi Scoop & Swirl</span>
<h2>Softeis selbst gemacht</h2><p>Jeden Tag ein neues Rezept, ein Profi-Tipp und alles zur Maschine – für einen 480-ml-Becher.</p></div>
{('<div class="chfoto">' + foto_html("_titel", "hfoto") + '</div>') if CREAMI_FOTOS.get("_titel") else f'<div class="chwaffeln">{eiswaffeln}</div>'}</div>
{rezept_karte(rz, True)}
<div class="ctipp"><div class="ctico">💡</div><div><span class="eyebrow" style="--c:#fff">Tipp des Tages</span><h3>{e(tipp[0])}</h3><p>{e(tipp[1])}</p></div></div>
<h3 class="czw">🍨 Noch mehr Ideen für heute</h3>
<div class="rgrid">{"".join(rezept_karte(x) for x in weitere)}</div>
<h3 class="czw">🎛️ Die 6 Softeis-Programme</h3>
<div class="pgrid">{progs}</div><p class="werkzeug">Außerdem: {e(creami.PROGRAMME_SCOOP)}.</p>
<details class="wcard aufklapp"><summary>📘 Kurzanleitung: So machst du Softeis</summary><ol class="schritte">{anleitung}</ol>
<p class="werkzeug">Für Zusammenbau und Reinigung gilt die Anleitung von Ninja, die dem Gerät beiliegt.</p></details>
<details class="wcard aufklapp"><summary>💡 Alle {len(creami.TIPPS)} Tipps für die Maschine</summary><div class="tgrid">{alle_tipps}</div></details>
<details class="wcard aufklapp"><summary>📚 Alle {len(creami.REZEPTE)} Rezepte</summary><div class="rgrid">{"".join(rezept_karte(x) for x in creami.REZEPTE)}</div></details>
</section>"""


# ════════════════════════════════════════════════════════════════════
#  BANDGALVANIK & TÄGLICHE IDEEN (Aziz 08.12.2026)
# ════════════════════════════════════════════════════════════════════

def galvanik_html() -> str:
    """Rubrik Bandgalvanik auf der Webseite – jeden Tag andere Inhalte: Tipp des Tages, 9 weitere Tipps aus
    anderen Stationen, je 2 zu Fehlersuche, Grundmaterial, Wartung, Labor, Kosten, Team, Sicherheit, 2 Neuheiten, Station des Tages."""
    if not galvanik or not hasattr(galvanik, "tagesprogramm"):
        return ""
    p = galvanik.tagesprogramm(dt.date.today().toordinal())
    haupt, station = p["haupt"], p["station"]
    pruef_html = "".join(f"<li><span>{e(x)}</span></li>" for x in p["pruef"])

    def karte_t(t, symbol, farbe_, thema="", variante=0):
        if not t:
            return ""
        bild = aussehen.titelbild(thema, variante) if thema else ""
        return (f'<div class="tkarte{" mitbild" if bild else ""}" style="border-left:4px solid {farbe_}">{bild}<div class="kt">'
                f'<span class="eyebrow" style="--c:{farbe_}">{"" if bild else symbol + " "}{e(t[0])}</span>'
                f'<b style="display:block;margin-top:3px">{e(t[1])}</b><p>{e(t[2])}</p></div></div>')
    weitere = "".join(karte_t(t, "💡", "#0e7490") for t in p["weitere"])
    themen = [("fehler", "🔍", "#7c3aed"), ("material", "🧱", "#b45309"), ("wartung", "🔧", "#475569"), ("labor", "🧪", "#0891b2"),
              ("kosten", "💶", "#15803d"), ("team", "🤝", "#c2410c"), ("sicherheit", "⚠️", "#dc2626")]
    zweite = p.get("zweite", {})
    spezial = "".join(karte_t(p.get(k), sym, f, k) + karte_t(zweite.get(k), sym, f, k, 1) for k, sym, f in themen)
    art_farbe = {"Praxis": "#16a34a", "Neu": "#2563eb", "Forschung": "#9333ea"}
    neu_html = "".join(
        f'<article class="wcard mitbild">{aussehen.titelbild("neuheit", i)}<div class="kt"><span class="eyebrow" style="--c:{art_farbe.get(x[3], "#2563eb")}">'
        f'{e(x[3])}</span><h3>{e(x[0])}</h3><p>{e(x[1])}</p><p style="margin-top:6px"><b>Für uns:</b> {e(x[2])}</p></div></article>'
        for i, x in enumerate(p["neu"]))
    linie = "".join(
        f'<div class="pchip" style="{"" if aktiv else "opacity:.55"}"><span>{i + 1}</span><b>{e(name)}</b>'
        f'<small>{e(rolle)}</small></div>'
        for i, (name, rolle, aktiv) in enumerate(galvanik.LINIE))
    sicher = "".join(f"<li><span>{e(x)}</span></li>" for x in galvanik.SICHERHEIT)
    gruppen = {}
    for st, t, x in galvanik.TIPPS:
        gruppen.setdefault(st, []).append((t, x))
    alle = "".join(f'<div class="tkarte"><b>{e(t)}</b><p><i>{e(st)}</i> – {e(x)}</p></div>'
                   for st, liste in gruppen.items() for t, x in liste)
    alle_neu = "".join(f'<div class="tkarte"><b>{e(x[0])}</b> <i>({e(x[3])})</i><p>{e(x[1])} <b>Für uns:</b> {e(x[2])}</p></div>'
                       for x in galvanik.INNOVATIONEN)
    return f"""<section class="galvanik" style="display:flex;flex-direction:column;gap:18px;margin:6px 0 10px">
<div class="wgrid"><article class="wcard haupt mitbild">{aussehen.titelbild("galvanik")}<div class="kt">
<span class="eyebrow" style="--c:#0e7490">Bandgalvanik · Tipp des Tages · {e(haupt[0])}</span><h3>{e(haupt[1])}</h3><p>{e(haupt[2])}</p></div></article>
<div class="wside"><article class="wcard tipp" style="background:linear-gradient(135deg,#0e7490,#334155)">
<span class="eyebrow">✅ Station des Tages: {e(station[0])}</span><p style="margin:4px 0 8px">{e(station[1])}</p>
<ol class="schritte">{pruef_html}</ol></article></div></div>
<h3 class="czw">🚀 Neu & außergewöhnlich – könnte das was für uns sein?</h3>
<div class="rgrid">{neu_html}</div>
<h3 class="czw">🔍 Heute: Fehlersuche, Material, Wartung, Labor, Kosten, Team & Sicherheit</h3>
<div class="tgrid">{spezial}</div>
<h3 class="czw">💡 Heute noch {len(p["weitere"])} Tipps aus anderen Stationen</h3>
<div class="tgrid">{weitere}</div>
<details class="wcard aufklapp"><summary>🔁 Unsere Linie – von der Vorbehandlung bis zum Zinn</summary><div class="pgrid">{linie}</div></details>
<details class="wcard aufklapp" style="border-left:6px solid #dc2626"><summary>⚠️ Sicherheit beim Gold-Stripper (Cyanid)</summary><ol class="schritte">{sicher}</ol></details>
<details class="wcard aufklapp"><summary>🚀 Alle {len(galvanik.INNOVATIONEN)} Neuheiten & Ideen</summary><div class="tgrid">{alle_neu}</div></details>
<details class="wcard aufklapp"><summary>💡 Alle {len(galvanik.TIPPS)} Tipps nach Station</summary><div class="tgrid">{alle}</div></details>
<p class="werkzeug">Jeden Tag andere Tipps und Neuheiten. Allgemeine Praxis – verbindlich sind die Datenblätter der Lieferanten und eure Betriebsanweisungen.
Neue Techniken vor einer Einführung immer mit Lieferanten und Technik klären.</p>
</section>"""


def ideen_karte(rid: str) -> str:
    """Tägliche Karte für Prompt-Tipps, App-Ideen und TV-Look (Webseite)."""
    if not ideen:
        return ""
    tag = dt.date.today().toordinal()
    if rid == "prompts":
        t = ideen.heute(ideen.PROMPT_TIPPS, tag)
        return (f'<div class="wgrid" style="margin:10px 0"><article class="wcard haupt mitbild">{aussehen.titelbild("prompts")}<div class="kt"><span class="eyebrow" style="--c:#7c3aed">'
                f'✍️ Prompt-Tipp des Tages · für ChatGPT, Claude & Gemini</span><h3>{e(t[0])}</h3><p>{e(t[1])}</p>'
                f'{prompt_box(t[2], "Zum Ausprobieren")}</div></article><div class="wside"><article class="wcard tipp" '
                f'style="background:linear-gradient(135deg,#7c3aed,#ec4899)"><span class="eyebrow">💡 Morgen kommt</span>'
                f'<h3>{e(ideen.heute(ideen.PROMPT_TIPPS, tag + 1)[0])}</h3><p>Jeden Tag ein neuer Tipp, wie du von jeder KI bessere Antworten bekommst.</p>'
                f'</article></div></div>')
    if rid == "appbau":
        t = ideen.heute(ideen.APP_IDEEN, tag)
        return (f'<div class="wgrid" style="margin:10px 0"><article class="wcard haupt mitbild">{aussehen.titelbild("appbau")}<div class="kt"><span class="eyebrow" style="--c:#db2777">'
                f'📱 App-Idee des Tages</span><h3>{e(t[0])}</h3><p>{e(t[1])}</p>'
                f'{prompt_box(t[2], "So lässt du sie dir von der KI bauen")}</div></article><div class="wside"><article class="wcard tipp" '
                f'style="background:linear-gradient(135deg,#db2777,#f97316)"><span class="eyebrow">🚀 So geht es</span>'
                f'<p>Prompt kopieren, in ChatGPT oder Claude einfügen, Fragen beantworten – die fertige Datei aufs Handy schicken '
                f'und im Browser öffnen. Morgen: {e(ideen.heute(ideen.APP_IDEEN, tag + 1)[0])}.</p></article></div></div>')
    if rid == "tvlook":
        t = ideen.heute(ideen.TV_TIPPS, tag)
        return (f'<div class="wgrid" style="margin:10px 0"><article class="wcard haupt mitbild">{aussehen.titelbild("tvlook")}<div class="kt"><span class="eyebrow" style="--c:#9333ea">'
                f'📺 TV-Tipp des Tages · neuer Look für den Fernseher</span><h3>{e(t[0])}</h3><p>{e(t[1])}</p></div></article>'
                f'<div class="wside"><article class="wcard tipp" style="background:linear-gradient(135deg,#9333ea,#db2777)">'
                f'<span class="eyebrow">💡 Morgen kommt</span><h3>{e(ideen.heute(ideen.TV_TIPPS, tag + 1)[0])}</h3>'
                f'<p>Launcher, weniger Werbung, mehr Ordnung – für Google TV, Android TV und Fire TV.</p></article></div></div>')
    return ""


STAND_3D = {"Gedruckt": ("✅ Wirklich gedruckt", "#16a34a"), "Entwurf": ("🖥️ Bisher nur Entwurf", "#2563eb"),
            "Offen": ("❔ Druck nicht bestätigt", "#64748b")}


DRUCK3D_FOTOS = {}    # Projekttitel -> Bildadresse (nur Bilder, die wirklich laden)


def druck3d_fotos_holen():
    """Sucht zu jedem 3D-Projekt (außer X-Beiträgen) das Bild und prüft, ob es lädt. Treffer werden 7 Tage gemerkt."""
    global DRUCK3D_FOTOS
    if not druck3d:
        return
    pfad = BASIS / "druck3d_fotos.json"
    try:
        alt = json.loads(pfad.read_text("utf-8"))
    except Exception:
        alt = {}
    grenze = (dt.date.today() - dt.timedelta(days=7)).isoformat()

    def hole(x):
        fest, v = druck3d.BILDER.get(x[0], ""), alt.get(x[0])
        if v and v["stand"] >= grenze and v.get("fest", "") == fest:
            return v
        yt = re.search(r"youtube\.com/watch\?v=([\w-]{11})", x[5])
        url = fest or (f"https://i.ytimg.com/vi/{yt.group(1)}/hqdefault.jpg" if yt else
                       meta_wert(laden(x[5], 400_000)[0].decode("utf-8", "replace"), "og:image", "twitter:image"))
        if not url:
            raise ValueError("kein Bild auf der Seite")
        typ = laden(url, 2000)[1]
        if not typ.startswith(("image/", "video/")):
            raise ValueError(typ[:30])
        return {"url": url, "stand": dt.date.today().isoformat(), "fest": fest}

    liste, neu, fehlt = [x for x in druck3d.PROJEKTE if not druck3d.ist_x(x)], {}, []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        for x, fut in [(x, pool.submit(hole, x)) for x in liste]:
            try:
                neu[x[0]] = fut.result()
            except Exception as ex:
                if x[0] in alt:
                    neu[x[0]] = alt[x[0]]      # kurzer Aussetzer: das alte Bild behalten
                else:
                    fehlt.append(f"{x[0]} ({type(ex).__name__} {ex})"[:110])
    DRUCK3D_FOTOS = {k: v["url"] for k, v in neu.items()}
    try:
        pfad.write_text(json.dumps(neu, ensure_ascii=False), "utf-8")
    except OSError:
        pass
    print(f"  3D-Druck-Bilder: {len(neu)} von {len(liste)} geladen" + "".join(f"\n    ohne Bild: {f}" for f in fehlt))


def ist_video(url: str) -> bool:
    return url.split("?")[0].endswith(".mp4")


def druck3d_bild(x) -> str:
    """Bild (oder kurzes Video) eines Projekts mit Nachweis; ohne Treffer leer."""
    url = DRUCK3D_FOTOS.get(x[0], "")
    if not url:
        return ""
    medium = (f'<video src="{e(url)}" autoplay muted loop playsinline preload="metadata"></video>' if ist_video(url) else
              f'<img src="{e(url)}" alt="{e(x[0])}" loading="lazy" referrerpolicy="no-referrer" onerror="this.parentElement.classList.add(\'weg\')">')
    return f'<div class="kb">{medium}<span class="bq">Bild: {e(x[2])}</span></div>'


def druck3d_html() -> str:
    """Rubrik 3D-Druck auf der Webseite: jeden Tag 6 andere KI-Projekte, dazu ein Prompt zum Nachbauen."""
    if not druck3d:
        return ""
    p = druck3d.tagesprogramm(dt.date.today().toordinal())

    def projekt(x):
        text, f = STAND_3D[x[4]]
        foto = druck3d_bild(x)
        return (f'<article class="wcard{" mitbild" if foto else ""}">{foto}<div class="kt"><span class="eyebrow" style="--c:{f}">{text}</span>'
                f'<h3>{e(x[0])}</h3><p>{e(x[1])}</p><p style="margin-top:8px;font-size:13.5px"><b>Von:</b> {e(x[2])} · <b>Mit:</b> {e(x[3])}</p>'
                f'<p style="margin-top:8px"><a href="{e(x[5])}" target="_blank" rel="noopener" style="color:{f};font-weight:700">Projekt ansehen →</a></p></div></article>')

    def beitrag(x):
        # offizielle Einbettung von X: zeigt den Originalbeitrag mit Bild oder Video
        return (f'<div><h3 style="font-size:18px">{e(x[0])}</h3><p style="font-size:14px;color:var(--tx2);margin:4px 0 0">{e(x[1])}</p>'
                f'<blockquote class="twitter-tweet" data-lang="de" data-dnt="true" data-conversation="none">'
                f'<a href="{e(x[5].replace("https://x.com/", "https://twitter.com/"))}">Beitrag von {e(x[2])} auf X ansehen →</a></blockquote></div>')
    n = p["nachbau"]
    alle = "".join(f'<div class="tkarte" style="padding:0;overflow:hidden">{druck3d_bild(x)}<div style="padding:10px 14px 12px"><b><a href="{e(x[5])}" target="_blank" rel="noopener">{e(x[0])}</a></b> <i>({e(STAND_3D[x[4]][0])})</i>'
                   f'<p>{e(x[1])}</p></div></div>' for x in druck3d.PROJEKTE)
    return f"""<section class="druck3d" style="display:flex;flex-direction:column;gap:18px;margin:6px 0 10px">
<h3 class="czw">🧊 Heute {len(p["projekte"]) + len(p["x"])} Projekte: Das haben andere mit KI gebaut</h3>
<div class="rgrid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr))">{"".join(projekt(x) for x in p["projekte"])}</div>
<h3 class="czw">📸 Direkt von den Machern auf X</h3>
<div class="rgrid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr))">{"".join(beitrag(x) for x in p["x"])}</div>
<script async src="https://platform.twitter.com/widgets.js" charset="utf-8"></script>
<article class="wcard haupt"><span class="eyebrow" style="--c:#ea580c">🛠️ Zum Selbermachen · Idee des Tages</span><h3>{e(n[0])}</h3><p>{e(n[1])}</p>
{prompt_box(n[2], "Prompt für Claude 3D Builds")}</article>
<details class="wcard aufklapp"><summary>🧊 Alle {len(druck3d.PROJEKTE)} Projekte</summary><div class="tgrid">{alle}</div></details>
</section>"""


def druck3d_widget() -> str:
    """Kachel auf der Startseite: die Projekte von heute."""
    if not druck3d:
        return ""
    prog = druck3d.tagesprogramm(dt.date.today().toordinal())
    p = prog["projekte"]
    x0 = next((x for x in p if DRUCK3D_FOTOS.get(x[0]) and not ist_video(DRUCK3D_FOTOS[x[0]])), None)
    grund = (f"linear-gradient(rgba(20,10,40,.3),rgba(20,10,40,.85)),url('{e(DRUCK3D_FOTOS[x0[0]])}') center/cover" if x0
             else "linear-gradient(135deg,#ea580c,#7c3aed)")
    return (f'<div class="wg werkw" style="background:{grund}"><h4>🧊 3D-Druck mit KI · heute</h4>'
            f'<div class="t">{e((x0 or p[0])[0])}</div><p style="font-size:13px;opacity:.92">und {len(p) + len(prog["x"]) - 1} weitere Projekte</p>'
            '<button class="wbtn" data-geh="druck3d">Alle ansehen →</button></div>')


def druck3d_seite(kopf, r_d, news) -> str:
    """PDF-Seite 3D-Druck: Projekte des Tages, Prompt zum Nachbauen, Meldungen."""
    if not druck3d:
        return ""
    p = druck3d.tagesprogramm(dt.date.today().toordinal())
    x0, n = p["projekte"][0], p["nachbau"]

    def kasten(x):
        return (f'<div class="kasten"><div class="kk">{e(STAND_3D[x[4]][0].split(" ", 1)[1])}</div><div class="ki"><h4 class="H">{e(x[0])}</h4>'
                f'<p>{e(x[1])}</p><p><b>Von:</b> {e(x[2])} · <b>Mit:</b> {e(x[3])}</p></div></div>')
    rest = p["projekte"][1:]
    s = [f"""<div class="seite">{kopf}<div class="dach" style="margin-bottom:2.5mm">3D-Druck mit KI · Projekt des Tages · {e(STAND_3D[x0[4]][0].split(" ", 1)[1])}</div>
{hl(x0[0], 'rot', 26, 'h1')}
<p class="ziel" style="margin-top:3mm">{e(x0[1])} <b>Von:</b> {e(x0[2])} · <b>Mit:</b> {e(x0[3])}</p>
<div class="wgrid" style="margin-top:3mm"><div>{"".join(kasten(x) for x in rest[::2])}</div>
<div>{"".join(kasten(x) for x in rest[1::2])}
<div class="kasten gelb"><div class="kk">Zum Selbermachen</div><div class="ki"><h4 class="H">{e(n[0])}</h4><p>{e(n[1])}</p>
<div class="prompt"><span class="pk">Prompt für Claude 3D Builds</span>{e(n[2])}</div></div></div></div></div>"""]
    if news:
        s.append('<section class="wnews">')
        for a in news[:3]:
            s.append(f'<article><div class="dach">{neu_tag(a)}{e(dachzeile(a, r_d))}</div>'
                     f'<h4 class="H">{e(schlagzeile(a))}</h4>{text_html(a, 80)}</article>')
        s.append("</section>")
    s.append("</div>")
    return "\n".join(s)


def lifestyle_html(rid: str) -> str:
    """Gesundheit > Lifestyle: Beitrag des Tages, Vorschau auf morgen und alle Beiträge zum Thema."""
    if not lifestyle:
        return ""
    tag, f, name = dt.date.today().toordinal(), AKZENT[rid], lifestyle.THEMEN[rid]
    kopf = ""
    if rid == next(iter(lifestyle.THEMEN)):
        sprung = "".join(f'<button class="wbtn" style="background:{AKZENT[i]};color:#fff" onclick="document.getElementById(\'ls-{i}\')'
                         f'.scrollIntoView({{behavior:\'smooth\'}})">{ICONS[i]} {e(n)}</button>' for i, n in lifestyle.THEMEN.items())
        kopf = (f'<div class="rkopf2"><span class="sicon" style="--c:#be123c">🌿</span><h2>Lifestyle</h2></div>'
                f'<div style="display:flex;flex-wrap:wrap;gap:10px;margin:0 2px 12px">{sprung}</div>'
                f'<p class="ms" style="white-space:normal;margin:10px 4px">🩺 {e(lifestyle.HINWEIS)}</p>')
    t, m = lifestyle.heute(rid, tag), lifestyle.heute(rid, tag + 1)
    alle = "".join(f'<div class="tkarte"><i>{e(x[0])}</i><br><b>{e(x[1])}</b><p>{e(x[2])}</p><p><a href="{e(x[4])}" target="_blank" rel="noopener" '
                   f'style="color:{f};font-weight:700">{e(x[3])} →</a></p></div>' for x in lifestyle.WISSEN[rid])
    return (f'{kopf}<div id="ls-{rid}" style="scroll-margin-top:130px"><h3 class="czw">{ICONS[rid]} {e(name)}</h3>'
            f'<div class="wgrid" style="margin:10px 0"><article class="wcard haupt mitbild">{aussehen.titelbild(rid)}<div class="kt">'
            f'<span class="eyebrow" style="--c:{f}">{e(t[0])}</span><h3>{e(t[1])}</h3><p>{e(t[2])}</p>'
            f'<p style="margin-top:8px"><a href="{e(t[4])}" target="_blank" rel="noopener" style="color:{f};font-weight:700">Quelle: {e(t[3])} →</a></p>'
            f'</div></article><div class="wside"><article class="wcard tipp" style="background:linear-gradient(135deg,{f},#7c3aed)">'
            f'<span class="eyebrow">💡 Morgen kommt</span><h3>{e(m[1])}</h3><p>{e(m[0])}</p></article></div></div>'
            f'<details class="wcard aufklapp"><summary>{ICONS[rid]} Alle {len(lifestyle.WISSEN[rid])} Beiträge zu {e(name)}</summary>'
            f'<div class="tgrid">{alle}</div></details></div>')


def kuratiert_pdf(rid: str) -> str:
    """PDF: Tipp des Tages, wenn eine Rubrik heute keine Meldungen hat (sonst stünde dort nur „keine Meldungen“)."""
    if lifestyle and rid in lifestyle.WISSEN:
        t = lifestyle.heute(rid, dt.date.today().toordinal())
        return (f'<div class="kasten"><div class="kk">{e(t[0])}</div><div class="ki"><h4 class="H">{e(t[1])}</h4>'
                f'<p>{e(t[2])}</p><p><b>Quelle:</b> {e(t[3])}</p></div></div>')
    if not ideen:
        return ""
    tag = dt.date.today().toordinal()
    if rid == "prompts":
        t = ideen.heute(ideen.PROMPT_TIPPS, tag)
        return (f'<div class="kasten"><div class="kk">Prompt-Tipp des Tages</div><div class="ki"><h4 class="H">{e(t[0])}</h4>'
                f'<p>{e(t[1])}</p><div class="prompt"><span class="pk">Zum Ausprobieren</span>{e(t[2])}</div></div></div>')
    if rid == "appbau":
        t = ideen.heute(ideen.APP_IDEEN, tag)
        return (f'<div class="kasten gelb"><div class="kk">App-Idee des Tages</div><div class="ki"><h4 class="H">{e(t[0])}</h4>'
                f'<p>{e(t[1])}</p><div class="prompt"><span class="pk">Prompt für ChatGPT oder Claude</span>{e(kuerzen(t[2], 260))}</div></div></div>')
    if rid == "tvlook":
        t = ideen.heute(ideen.TV_TIPPS, tag)
        return (f'<div class="kasten"><div class="kk">TV-Tipp des Tages</div><div class="ki"><h4 class="H">{e(t[0])}</h4>'
                f'<p>{e(t[1])}</p></div></div>')
    return ""


def galvanik_seite(seitennr, kopf, r_g, news) -> str:
    """PDF-Seite Bandgalvanik – wechselt täglich: Tipp des Tages, Neuheit, Fehlersuche, Material, weitere Tipps, Meldungen."""
    if not galvanik or not hasattr(galvanik, "tagesprogramm"):
        return ""
    p = galvanik.tagesprogramm(dt.date.today().toordinal())
    haupt, station = p["haupt"], p["station"]
    pruef_html = "".join(f"<li><span>{e(x)}</span></li>" for x in p["pruef"])
    nx = p["neu"][0]

    def kasten(t, titel):
        if not t:
            return ""
        return (f'<div class="kasten"><div class="kk">{e(titel)}</div><div class="ki"><h4 class="H">{e(t[1])}</h4>'
                f'<p>{e(t[2])}</p></div></div>')
    weitere = "".join(f'<p><b>{e(t[0])}: {e(t[1])}.</b> {e(t[2])}</p>' for t in p["weitere"][:2])
    s = [f"""<div class="seite">{kopf}<div class="dach">Bandgalvanik · Tipp des Tages · {e(haupt[0])}</div>
{hl(haupt[1], 'rot', 26, 'h1')}
<div class="wgrid" style="margin-top:3mm"><div><p class="ziel">{e(haupt[2])}</p>
<div class="kasten gelb"><div class="kk">Neu & außergewöhnlich · {e(nx[3])}</div><div class="ki"><h4 class="H">{e(nx[0])}</h4><p>{e(nx[1])}</p><p><b>Für uns:</b> {e(nx[2])}</p></div></div>
{kasten(p["fehler"], "Fehlersuche des Tages")}
{kasten(p.get("labor"), "Labor & Analytik")}</div>
<div><div class="kasten"><div class="kk">Station des Tages: {e(station[0])}</div><div class="ki"><p>{e(station[1])}</p><ol class="schritte">{pruef_html}</ol></div></div>
{kasten(p["material"], "Grundmaterial CuNi2Si / CuSn6")}
<div class="kasten"><div class="kk">Noch mehr Tipps</div><div class="ki">{weitere}</div></div></div></div>"""]
    if news:
        s.append('<section class="wnews">')
        for a in news[:3]:
            s.append(f'<article><div class="dach">{neu_tag(a)}{e(dachzeile(a, r_g))}</div>'
                     f'<h4 class="H">{e(schlagzeile(a))}</h4>{text_html(a, 110)}</article>')
        s.append("</section>")
    s.append("</div>")
    return "\n".join(s)


def creami_widget() -> str:
    if not creami:
        return ""
    jetzt = dt.date.today()
    rz, _, _ = creami.heute(jetzt.toordinal(), jetzt.month)
    f = CREAMI_FOTOS.get(rz[0])
    bildchen = f'<img class="cwfoto" src="{e(f["url"])}" alt="">' if f else eis_svg(rz[0], 120)
    return (f'<div class="wg creamiw"><div class="cwbild">{bildchen}</div><div><h4>🍦 Softeis des Tages</h4><div class="t">{e(rz[0])}</div>'
            f'<p style="font-size:13px;opacity:.92">Programm {e(rz[1].split(": ")[-1])} · {len(rz[3])} {"Zutat" if len(rz[3]) == 1 else "Zutaten"}</p>'
            f'<button class="wbtn" data-geh="creami">Zum Rezept →</button></div></div>')


def muell_widget() -> str:
    naechste = muell_naechste()
    if not naechste:
        return ""
    zeilen = ""
    for t in naechste:
        name, farbe_, sym = MUELL_ARTEN[t["art"]]
        diff = (t["datum"] - dt.date.today()).days
        hinweis = ' <span class="raus">heute Abend rausstellen!</span>' if diff == 1 else (' <span class="raus">heute!</span>' if diff == 0 else "")
        extra = f'<small>{e(t["zeit"])} {e(t["ort"])}</small>' if (t["zeit"] or t["ort"]) else ""
        zeilen += (f'<div class="mz{" bald" if diff <= 1 else ""}"><i style="background:{farbe_}"></i><span>{sym} {e(name)}{hinweis}{extra}</span>'
                   f'<b>{e(wann(t["datum"]))}</b></div>')
    woche = [t for t in MUELL if (t["datum"] - dt.date.today()).days <= 7]
    return (f'<div class="wg muellw"><h4>🗑️ Abfuhr {e(WOHNORT["name"].split()[0])} · Stadtmitte</h4>{zeilen}'
            f'<p class="mfuss">Diese Woche: {len(woche)} Abholung(en) · Tonnen bis 6 Uhr bereitstellen · '
            f'<a href="https://awb-gp.de/abfallabholung/abfuhrtermine" target="_blank" rel="noopener">alle Termine (AWB)</a></p></div>')


def balken_html(b, klein=False) -> str:
    hoch = max((t["kwh"] for t in b["tage"]), default=1) or 1
    return '<div class="sbalken' + (" klein" if klein else "") + '">' + "".join(
        f'<span class="{"heute" if t["status"] == "erwartet" else ""}" style="height:{max(4, t["kwh"] / hoch * 100):.0f}%" '
        f'title="{t["datum"].day}.: {t["kwh"]:.1f} kWh"><em>{t["datum"].day}</em></span>' for t in b["tage"]) + "</div>"


def solar_monat_widget() -> str:
    b = solar_bilanz()
    if not b:
        return ""
    bisher = (f'1.–{b["bis_tag"]}. {b["monat"][:3]}.: <b>{de_zahl(b["bisher"], 1)} kWh</b> erzeugt<br>' if b["bis_tag"] else "")
    return (f'<div class="wg solarw"><h4>🌞 Balkonkraftwerk im {e(b["monat"])}</h4><div class="gross">{de_zahl(b["summe"], 1)} kWh</div>'
            f'<p style="font-size:13px">{bisher}heute {"bis jetzt" if b["abends"] else "erwartet"}: <b>+{de_zahl(b["heute"], 1)} kWh</b><br>'
            f'Monat bisher ≈ <b>{de_zahl(b["euro"], 2)} €</b> gespart'
            + "".join(f'<br>ganzer {e(b["monat"])} {j}: {de_zahl(v, 1)} kWh' for j, v in gleicher_monat_frueher()[-1:])
            + f'</p>{balken_html(b, True)}'
            f'<button class="wbtn" data-geh="solar">Monatsbilanz & Rechner →</button></div>')


def solar_rueckblick_html() -> str:
    monate = solar_monate()
    if not monate:
        return ""
    jahre = sorted({k[:4] for k in monate})
    kurz = [m[:3] for m in MONATE]
    kopf = "".join(f"<th>{m}</th>" for m in kurz)
    zeilen = ""
    for j in jahre:
        zellen, summe = "", 0.0
        for mi in range(1, 13):
            k = f"{j}-{mi:02d}"
            if k in monate:
                v = sum(monate[k]); summe += v
                zellen += f'<td data-m="{k}">{de_zahl(v)}</td>'
            else:
                zellen += "<td class=leer>–</td>"
        zeilen += f"<tr><th>{j}</th>{zellen}<td class=sum>{de_zahl(summe)}<small> kWh</small><br><small>≈ {de_zahl(summe * 0.35)} €</small></td></tr>"
    daten = json.dumps(monate, separators=(",", ":"))
    return f"""<div class="wcard rueckb"><span class="eyebrow" style="--c:#d97706">🗓️ Rückblick seit Januar 2024 · {e(WOHNORT['name'])}</span>
<div class="rbnav"><button id="rbz" aria-label="Monat zurück">‹</button><select id="rbs"></select><button id="rbv" aria-label="Monat vor">›</button></div>
<div class="ergebnis"><div class="gruen"><small>Monatssumme</small><b id="rb1">–</b></div><div><small>gespart (0,35 €/kWh)</small><b id="rb2">–</b></div>
<div><small>bester Tag</small><b id="rb3">–</b></div><div><small>Ø pro Tag</small><b id="rb4">–</b></div></div>
<div class="sbalken" id="rbb"></div>
<div class="rbtab"><table><tr><th></th>{kopf}<th>Jahr</th></tr>{zeilen}</table></div>
<p class="werkzeug">Alle Werte in kWh, berechnet aus der gemessenen Sonneneinstrahlung in {e(WOHNORT['name'])} für ein {BALKON_NAME} (senkrecht am Balkon).
Auf einen Monat in der Tabelle tippen, um ihn oben anzuzeigen. Der laufende Monat endet mit gestern.</p></div>
<script>(function(){{const D={daten},M={json.dumps(MONATE)},K=Object.keys(D).sort(),$=i=>document.getElementById(i);
const z=n=>n.toLocaleString('de-DE',{{maximumFractionDigits:1,minimumFractionDigits:1}});
K.forEach(k=>{{const o=document.createElement('option');o.value=k;o.textContent=M[+k.slice(5)-1]+' '+k.slice(0,4);$('rbs').appendChild(o)}});
let i=K.length-1;function zeig(){{const k=K[i],w=D[k],s=w.reduce((a,b)=>a+b,0),h=Math.max(...w,0.1);$('rbs').value=k;
$('rb1').textContent=z(s)+' kWh';$('rb2').textContent=(s*0.35).toLocaleString('de-DE',{{style:'currency',currency:'EUR'}});
const b=w.indexOf(Math.max(...w));$('rb3').textContent=(b+1)+'. · '+z(w[b])+' kWh';$('rb4').textContent=z(s/w.length)+' kWh';
$('rbb').innerHTML=w.map((v,t)=>'<span style="height:'+Math.max(4,v/h*100)+'%" title="'+(t+1)+'.: '+z(v)+' kWh"><em>'+(t+1)+'</em></span>').join('');
$('rbz').disabled=i==0;$('rbv').disabled=i==K.length-1;
document.querySelectorAll('.rbtab td[data-m]').forEach(td=>td.classList.toggle('an',td.dataset.m==k))}}
$('rbz').onclick=()=>{{if(i>0){{i--;zeig()}}}};$('rbv').onclick=()=>{{if(i<K.length-1){{i++;zeig()}}}};
$('rbs').onchange=()=>{{i=K.indexOf($('rbs').value);zeig()}};
document.querySelectorAll('.rbtab td[data-m]').forEach(td=>td.onclick=()=>{{i=K.indexOf(td.dataset.m);zeig();$('rbs').scrollIntoView({{block:'center',behavior:'smooth'}})}});
zeig()}})();</script>"""


def solar_monat_html() -> str:
    b = solar_bilanz()
    if not b:
        return ""
    vm = b["vormonat"]
    vm_txt = f'<div><small>{e(vm[0])} gesamt</small><b>{de_zahl(vm[1], 1)} kWh</b></div>' if vm else ""
    return f"""<section class="sec" style="--c:#f59e0b"><div class="shead"><span class="sicon">📈</span>
<h2>Monatsbilanz {e(b['monat'])} – {BALKON_NAME}</h2><span class="linie"></span></div>
<div class="wcard monatk"><div class="ergebnis">
<div><small>bisher (1.–{b['bis_tag']}.)</small><b>{de_zahl(b['bisher'], 1)} kWh</b></div>
<div><small>heute {'bis jetzt' if b['abends'] else 'erwartet'}</small><b>+{de_zahl(b['heute'], 1)} kWh</b></div>
<div class="gruen"><small>Monat gesamt</small><b>{de_zahl(b['summe'], 1)} kWh</b></div>
<div><small>gespart (0,35 €/kWh)</small><b>{de_zahl(b['euro'], 2)} €</b></div>{vm_txt}</div>
{balken_html(b)}
<p class="werkzeug">Bester Tag: {b['bester']['datum'].day}. {e(b['monat'])} mit {de_zahl(b['bester']['kwh'], 1)} kWh. Vergangene Tage nach der tatsächlich
gemessenen Sonneneinstrahlung in {e(WOHNORT['name'])} (Open-Meteo), heute als Vorhersage – der Abendlauf rechnet den Tag mit den echten Werten nach.
Grobe Schätzung für 2.000 Wp senkrecht am Balkon; den genauen Wert zeigt dein Wechselrichter.</p></div>{solar_rueckblick_html()}</section>"""


LESER_WEB_JS = """
(function(){const L=document.getElementById('leser'),I=document.getElementById('linhalt');
const esc=t=>(t||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
document.addEventListener('click',ev=>{const a=ev.target.closest('a[data-k]');if(!a||!LESE[a.dataset.k])return;ev.preventDefault();
 const d=LESE[a.dataset.k];
 I.innerHTML=(d.b?'<div class="lbild" style="background-image:url(&quot;'+esc(d.b)+'&quot;)"></div>':'')+'<div class="ltext"><div class="ldach">'+esc(d.d)+'</div><h2>'+esc(d.t)+'</h2>'
  +(d.v?'<p class="lvs">'+esc(d.v)+'</p>':'')+d.x.split(/\\n+/).filter(Boolean).map(p=>'<p>'+esc(p)+'</p>').join('')
  +(d.f?'<div class="lfazit"><b>Fazit</b>'+esc(d.f)+'</div>':'')
  +'<div class="lfuss">'+esc(d.q)+' · '+esc(d.z)+' · <a href="'+esc(d.l)+'" target="_blank" rel="noopener">Originalartikel öffnen →</a></div></div>';
 L.hidden=false;document.body.style.overflow='hidden';L.scrollTop=0;});
function zu(){L.hidden=true;document.body.style.overflow='';}
L.addEventListener('click',ev=>{if(ev.target===L||ev.target.closest('.lzu'))zu();});
addEventListener('keydown',ev=>{if(ev.key==='Escape')zu();});})();
"""


def html_bauen(ausgabe, fehler, demo=False, pdf_name="", leser=False, download_name="zeitung.pdf") -> str:
    LESE.clear()
    heute = dt.datetime.now()
    nach_id = {r["id"]: (r, l) for r, l in ausgabe}
    alle = [(r, a) for r, l in ausgabe for a in l]
    neu = sum(1 for _, a in alle if a.get("neu"))

    # ── Entdecken: beste Meldungen aller Rubriken gemischt ──
    def wert(x):
        return x[1]["punkte"] + (4 if x[1]["bild"] else 0)
    mix, rub_zahl = [], {}
    for r, a in sorted(alle, key=wert, reverse=True):
        if rub_zahl.get(r["id"], 0) >= 4 or r["id"] == "lokal" or r.get("nur_rubrik"):
            continue
        rub_zahl[r["id"]] = rub_zahl.get(r["id"], 0) + 1
        mix.append((r, a))
    hero = [x for x in mix if x[1]["bild"]][:6]
    rest = [x for x in mix if x not in hero]
    ws, _, _ = werkstatt_heute()

    slides = "".join(
        f'<a class="slide" href="{e(link(a))}" target="_blank" rel="noopener">{bild_kachel(a, r, sofort=n == 0)}'
        f'<div class="mb"><div class="ms">{quelle_symbol(a, r)}'
        f'<b>{e(a.get("quelle") or "")}</b> · {e(rel_zeit(a.get("datum")))} · {ICONS.get(r["id"], "")} {e(r["titel"])}</div>'
        f'<h2>{e(schlagzeile(a))}</h2></div></a>' for n, (r, a) in enumerate(hero))
    punkte = "".join("<i></i>" for _ in hero)
    hero_html = (f'<div class="hero">{slides}<button class="hpfeil l" aria-label="zurück">‹</button>'
                 f'<button class="hpfeil r" aria-label="weiter">›</button><div class="punkte">{punkte}</div></div>') if hero else ""
    top = "".join(f'<a href="{e(link(a))}" target="_blank" rel="noopener"><span><span class="ms">{quelle_symbol(a, r)}'
                  f'<b>{e(a.get("quelle") or "")}</b> · {e(rel_zeit(a.get("datum")))}</span><b>{e(schlagzeile(a))}</b></span>{bild_kachel(a, r)}</a>'
                  for r, a in sorted((x for x in alle if not x[0].get("nur_rubrik")), key=lambda x: x[1]["datum"] or dt.datetime.min.replace(tzinfo=dt.timezone.utc), reverse=True)[:6])
    werk_w = (f'<div class="wg werkw">{aussehen.titelbild("werkstatt")}<h4>KI-Werkstatt · heute</h4><div class="t">{e(ws["titel"])}</div>'
              f'<p style="font-size:13px;opacity:.92">{e(ws["level"])} · {e(ws["dauer"])} · fertiger Prompt zum Kopieren</p>'
              f'<button class="wbtn" data-geh="ki">Zum Workshop →</button></div>') if ws else ""
    solar_w = solar_monat_widget()
    zeit_w = ""
    if pdf_name:
        cover = f'<a class="cv" href="lesen.html" style="background-image:url(\'seiten/mini-01.jpg\')"></a>' if leser else ""
        zeit_w = (f'<div class="wg zeitw">{cover}<div><h4>📰 Die Zeitung von heute</h4><p style="font-size:13px;color:var(--tx2)">'
                  f'{len(PDF_SEITEN) + 1} Seiten im Boulevard-Format</p><div class="btns">'
                  f'{"<a class=rot href=lesen.html>Durchblättern</a>" if leser else ""}'
                  f'<a href="{e(pdf_name)}" download="{e(download_name)}">⬇ PDF herunterladen</a></div></div></div>')

    kacheln = []
    for i, (r, a) in enumerate(rest):
        kacheln.append(mkarte(a, r, ov=(i in (7, 18)), spaeter=i >= 26))
    # Widgets an MSN-typische Stellen einsetzen
    for pos, w in sorted([(1, f'<div class="wg topst"><h4>🔥 Gerade eben</h4><div class="tl">{top}</div></div>'),
                          (3, druck3d_widget()), (5, werk_w), (8, creami_widget()), (10, zeit_w)], reverse=True):
        if w:
            kacheln.insert(min(pos, len(kacheln)), w)
    r_lok, l_lok = nach_id.get("lokal", (None, []))
    heimat = (f'<div class="heimat"><div class="hw">{wetter_widget() or "<div class=wg>Wetter heute nicht verfügbar</div>"}</div>'
              f'<div class="hl5">{lokal_widget(l_lok, r_lok)}</div><div class="hm">{muell_widget()}</div><div class="hs">{solar_w}</div>'
              f'<div class="ht">{termine_widget()}</div></div>')
    entdecken = (f'<section class="tab" id="t-entdecken">{hero_html}{heimat}<div class="mgrid">{"".join(kacheln)}</div>'
                 f'{"<button class=mehr>Mehr laden</button>" if len(rest) > 26 else ""}</section>')

    # ── Rubrik-Reiter ──
    tabs_html = []
    for tid, name, ids in NAV[1:]:
        if ids == "zeitung":
            if not zeit_w:
                continue
            inhalt = (f'<div class="mgrid" style="grid-auto-rows:auto">{zeit_w.replace("wg zeitw", "wg zeitw")}</div>'
                      if zeit_w else '<p class="leerhinweis">Heute keine PDF-Ausgabe.</p>')
            tabs_html.append(f'<section class="tab" id="t-zeitung">{inhalt}</section>')
            continue
        teile = []
        for rid in ids:
            if rid not in nach_id:
                continue
            r, liste = nach_id[rid]
            if rid == "werkstatt":
                teile.append(werkstatt_html(r, []))
            if rid == "creami":
                teile.append(creami_html())
            if rid == "galvanik":
                teile.append(galvanik_html())
            if rid == "druck3d":
                teile.append(druck3d_html())
            if rid == "angebote" and neo2:
                teile.append(neo2.karte())
            if rid in ("prompts", "appbau", "tvlook"):
                teile.append(ideen_karte(rid))
            if lifestyle and rid in lifestyle.WISSEN:
                teile.append(lifestyle_html(rid))
            if rid == "claudesmart" and werkstatt and hasattr(werkstatt, "claude_smart_heute"):
                t = werkstatt.claude_smart_heute(dt.date.today().toordinal())
                teile.append(f'<div class="wgrid" style="margin:10px 0"><article class="wcard haupt mitbild">{aussehen.titelbild("claudesmart")}<div class="kt"><span class="eyebrow" style="--c:#c2410c">'
                             f'🏠 Claude steuert dein Zuhause · Tipp des Tages</span><h3>{e(t[0])}</h3><p>{e(t[1])}</p>'
                             f'{prompt_box(t[2], "Prompt für Claude")}</div></article><div class="wside"><article class="wcard tipp" '
                             f'style="background:linear-gradient(135deg,#c2410c,#d97706)"><span class="eyebrow">💡 Morgen kommt</span>'
                             f'<h3>{e(werkstatt.claude_smart_heute(dt.date.today().toordinal() + 1)[0])}</h3>'
                             f'<p>Jeden Tag ein neuer Tipp für Tuya, SwitchBot, Home Assistant und deinen EcoTracker.</p></article></div></div>')
            if rid == "solar":
                teile.append(solar_monat_html())
                teile.append(solar_html(r, [], nach_id.get("balkon", (None, []))[1]))
            if rid == "tueftler" and werkstatt and hasattr(werkstatt, "tueftel_heute"):
                t = werkstatt.tueftel_heute(dt.date.today().toordinal())
                teile.append(f'<div class="wgrid" style="margin:10px 0"><article class="wcard tipp" style="background:linear-gradient(135deg,#0891b2,#7c3aed)">'
                             f'<span class="eyebrow">🔧 Tüftel-Idee des Tages · {e(t[3])}</span><h3>{e(t[0])}</h3><p>{e(t[1])}</p>'
                             f'<p style="margin-top:6px"><b>Du brauchst:</b> {e(t[2])}</p><p style="margin-top:6px;opacity:.85">Tipp: Lass dir den Code '
                             f'von Claude schreiben – „Bau mir Schritt für Schritt: {e(t[0])}“.</p></article></div>')
            if not liste:
                continue
            if rid == "diabetes":
                teile.append('<p class="ms" style="white-space:normal;margin:10px 4px">🩺 Meldungen und Studien aus der Presse, '
                             'von Claude zusammengefasst – keine medizinische Beratung. Neue Mittel und Studien bitte immer '
                             'mit dem Arzt besprechen.</p>')
            teile.append(f'<div class="rkopf2"><span class="sicon" style="--c:{farbe(r)}">{ICONS.get(rid, "•")}</span>'
                         f'<h2>{e(r["titel"])}</h2><span class="linie"></span></div><div class="mgrid rub">'
                         + "".join(mkarte(a, r, ov=(j == 0)) for j, a in enumerate(liste)) + "</div>")
        tabs_html.append(f'<section class="tab" id="t-{tid}">{"".join(teile)}</section>')
    # Suche: alle Meldungen
    tabs_html.append('<section class="tab" id="t-alle"><div class="mgrid">' + "".join(mkarte(a, r) for r, a in alle) + "</div></section>")

    nav = "".join(f'<a href="#{tid}" data-t="{tid}">{e(name)}</a>' for tid, name, ids in NAV if ids != "zeitung" or zeit_w)
    teil1, teil2 = ZEITUNG_NAME.split("-")[0], "-".join(ZEITUNG_NAME.split("-")[1:])
    fehl = ""
    if fehler:
        fehl = "<details><summary>{} Quelle(n) heute nicht erreichbar</summary><ul>{}</ul></details>".format(
            len(fehler), "".join(f"<li>{e(x)}</li>" for x in fehler))
    return f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light dark">
<title>{e(ZEITUNG_NAME)} – {e(datum_heute())}</title>{FONTS}<style>{CSS}{MSN_CSS}{aussehen.CSS}</style></head><body>
<header class="mkopf"><div class="mkin"><a class="mlogo" href="#entdecken" data-geh="entdecken">{e(teil1)}<span class="b2">{e(teil2)}</span></a>
<label class="suche">🔎<input id="q" type="search" placeholder="Meldungen durchsuchen …" autocomplete="off"></label>
{'<a class="btn" href="lesen.html">📰 Zeitung lesen</a>' if leser else ''}</div>
<nav class="mtabs">{nav}</nav></header>
<main class="mpanel"><div class="mstand">{e(datum_heute())} · {len(alle)} Meldungen · {neu} neu{" · DEMO" if demo else ""}</div>
{entdecken}{"".join(tabs_html)}</main>
<footer><div class="wrap">{e(ZEITUNG_NAME)} · erstellt {heute.strftime('%d.%m.%Y, %H:%M Uhr')} aus RSS-Feeds. Alle Meldungen führen zur Originalquelle.{fehl}</div></footer>
<div class="leser" id="leser" hidden><div class="lkarte"><button class="lzu" aria-label="Schließen">✕</button><div id="linhalt"></div></div></div>
<script>const LESE={json.dumps(LESE, ensure_ascii=False).replace("</", "<\\/")};{JS}{MSN_JS}{LESER_WEB_JS}{aussehen.JS}</script></body></html>"""



# ════════════════════════════════════════════════════════════════════
#  PDF-ZEITUNG – klassischer Boulevard-Look mit Artikeln
# ════════════════════════════════════════════════════════════════════

FONTS_DRUCK = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
               '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Roboto+Condensed:wght@400;700;900'
               '&family=Roboto:wght@400;700&family=PT+Serif:wght@400;700&family=JetBrains+Mono&display=swap" rel="stylesheet">')

DRUCK_CSS = """
@font-face{font-family:"KnallerFett";font-weight:400;src:local("Anton"),local("Impact"),local("DejaVu Sans Condensed Bold"),local("DejaVuSansCondensed-Bold"),local("Arial Black")}
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:Roboto,Arial,Helvetica,sans-serif;color:#111;background:#fff;font-size:8.4pt;line-height:1.33;hyphens:auto;-webkit-hyphens:auto}
a{color:inherit;text-decoration:none}
.H{font-family:Anton,KnallerFett,Impact,sans-serif;font-weight:400;text-transform:uppercase;line-height:.95;letter-spacing:.1px;hyphens:manual}
.C{font-family:"Roboto Condensed","Arial Narrow",Arial,sans-serif}
.seite{width:210mm;height:297mm;padding:7mm 8mm 6mm;display:flex;flex-direction:column;overflow:hidden;page-break-after:always;break-after:page;position:relative}
.seite:last-child{page-break-after:auto;break-after:auto}
.dach{font-family:"Roboto Condensed",Arial,sans-serif;font-weight:900;color:#d0021b;text-transform:uppercase;font-size:8.5pt;letter-spacing:.2px;margin-bottom:.8mm}
.neu{background:#d0021b;color:#fff;padding:0 1.2mm;margin-right:1.2mm;font-size:7pt}
/* Schlagzeilen-Varianten */
.hl span{padding:.2mm 1.6mm;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.hl.rot span{background:#d0021b;color:#fff}
.hl.gelb span{background:#ffd400;color:#111}
.hl.schwarz span{background:#111;color:#fff}
.hl.rotschrift{color:#d0021b}
/* Fotos */
figure{position:relative;overflow:hidden;background:#222}
.foto{width:100%;height:100%;background:#333 center/cover no-repeat}
.foto.leer{background:repeating-linear-gradient(-45deg,var(--a) 0 6mm,var(--b) 6mm 12mm);display:flex;align-items:center;justify-content:center}
.foto.leer .wort{color:#fff;font-size:22pt;opacity:.9;transform:rotate(-6deg);text-shadow:.8mm .8mm 0 rgba(0,0,0,.35)}
figcaption{position:absolute;left:0;right:0;bottom:0;background:rgba(0,0,0,.62);color:#fff;font:700 6.4pt "Roboto Condensed",Arial,sans-serif;padding:.8mm 2mm}
.stoerer{position:absolute;top:4mm;right:4mm;width:24mm;height:24mm;border-radius:50%;background:#ffd400;color:#d0021b;
 display:flex;align-items:center;justify-content:center;text-align:center;font-size:12pt;line-height:.95;transform:rotate(-12deg);
 box-shadow:.8mm .8mm 0 rgba(0,0,0,.35);padding:2mm}
/* Artikeltext */
.txt p{margin-bottom:1.4mm}
.txt p.lead{font-weight:700;font-size:9.2pt;line-height:1.3}
.txt p:last-child::after{content:" ■";color:#d0021b;font-size:7pt}
.quelle{font:700 6.6pt "Roboto Condensed",Arial,sans-serif;color:#777;text-transform:uppercase;margin-top:.6mm}
/* Titelseite */
.mast{display:flex;align-items:stretch;gap:4mm;border-bottom:1.6mm solid #111;padding-bottom:2.5mm}
.logo{background:#d0021b;color:#fff;width:46mm;height:30mm;display:flex;flex-direction:column;justify-content:center;align-items:center;
 font-size:23pt;line-height:.92;text-align:center}
.mastmid{flex:1;display:flex;flex-direction:column;justify-content:space-between}
.slogan{font-weight:900;color:#d0021b;font-size:9pt;letter-spacing:.6px}
.anrisse div{font-size:8pt;font-weight:700;padding:.5mm 0;border-bottom:.2mm solid #ddd;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.anrisse b{color:#d0021b;text-transform:uppercase;font-weight:900;margin-right:1.5mm}
.mastinfo{text-align:right;font-size:8pt;line-height:1.4;display:flex;flex-direction:column;justify-content:space-between}
.mastinfo b{font-size:10pt;white-space:nowrap}.preis{font-family:Anton,KnallerFett,Impact,sans-serif;font-size:13pt;color:#d0021b}
.aufm{margin-top:3mm}
.aufm h1{margin:1mm 0 3mm}
.aufmgrid{display:grid;grid-template-columns:1.55fr 1fr;gap:4mm;height:86mm}
.aufmgrid .txt{overflow:hidden;column-count:1}
.reihe{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;border-top:1.2mm solid #111;margin-top:3mm;padding-top:2.5mm;flex:1;min-height:0}
.reihe article{overflow:hidden;display:flex;flex-direction:column}
.reihe figure{height:25mm;margin-bottom:1.5mm;flex:0 0 auto}
.reihe h3{font-size:13pt;margin-bottom:1.2mm}
.reihe .txt{font-size:7.9pt;overflow:hidden;flex:1;min-height:0}
.seitehinweis{margin-top:1mm;flex:0 0 auto;font:900 7pt "Roboto Condensed",Arial,sans-serif;color:#d0021b;text-transform:uppercase}
.tfuss{display:grid;grid-template-columns:1.2fr 1fr;gap:4mm;margin-top:2.5mm;height:33mm}
.wbox{background:#ffd400;padding:2.5mm 3mm;position:relative;overflow:hidden}
.wbox .klein{font:900 7pt "Roboto Condensed",Arial,sans-serif;color:#d0021b;letter-spacing:.4px}
.wbox .H{font-size:14pt;margin:1mm 0}
.wbox p{font-size:7.8pt}
.inhalt{border:.5mm solid #111;padding:1.6mm 2.5mm;font:7.2pt "Roboto Condensed",Arial,sans-serif;overflow:hidden}
.inhalt b{display:block;font-family:Anton,KnallerFett,Impact,sans-serif;font-weight:400;font-size:9pt;margin-bottom:.5mm}
.inhalt div{display:flex;justify-content:space-between;gap:2mm;border-bottom:.2mm dotted #999;padding:.1mm 0;white-space:nowrap;overflow:hidden}
.inhalt div span{overflow:hidden;text-overflow:ellipsis}
.inhalt i{font-style:normal;font-weight:900;color:#d0021b}
/* Innenseiten */
.kopf{display:flex;align-items:center;gap:3mm;border-bottom:1mm solid #111;padding-bottom:1.5mm;margin-bottom:3mm;font:8pt "Roboto Condensed",Arial,sans-serif}
.kopf .rubrik{background:#d0021b;color:#fff;font-size:15pt;padding:.8mm 3mm}
.kopf .kname{font-family:Anton,KnallerFett,Impact,sans-serif;font-size:10pt;color:#d0021b;margin-left:auto}
.kopf .snr{font-size:15pt;background:#111;color:#fff;padding:.6mm 2.5mm}
.block{display:flex;flex-direction:column;min-height:0;overflow:hidden}
.block + .block{border-top:1.2mm solid #111;padding-top:2.5mm;margin-top:2.5mm}
.label{display:flex;align-items:center;gap:2mm;margin-bottom:1.6mm}
.label b{font-family:Anton,KnallerFett,Impact,sans-serif;font-weight:400;font-size:11pt;color:#fff;background:var(--k);padding:.4mm 2.5mm;text-transform:uppercase}
.label span{flex:1;height:.6mm;background:var(--k)}
.haupt h2{margin-bottom:2mm}
.voll{flex:1}
.voll .hauptgrid{display:grid;grid-template-columns:1.25fr 1fr;gap:4mm;height:88mm}
.voll .hauptgrid .txt{overflow:hidden}
.vier{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:3mm 5mm;margin-top:3mm;border-top:.4mm solid #111;padding-top:2.5mm;flex:1;min-height:0}
.vier article{overflow:hidden;display:grid;grid-template-columns:36mm 1fr;gap:3mm;border-bottom:.3mm solid #ccc;padding-bottom:2mm}
.vier article.ohne{grid-template-columns:1fr}
.vier figure{height:30mm}
.vier h3{font-size:12.5pt;margin-bottom:1mm}
.vier .txt{font-size:8pt;overflow:hidden}
.halb{flex:1}
.halb .hauptgrid{display:grid;grid-template-columns:1fr 1fr;gap:4mm;height:56mm}
.halb .txt{overflow:hidden}
.zwei{display:grid;grid-template-columns:1fr 1fr;gap:5mm;margin-top:3.5mm;flex:1;min-height:0;border-top:.3mm solid #999;padding-top:2mm}
.zwei article{overflow:hidden}
.zwei h3{font-size:11pt;margin-bottom:1mm}
.zwei .txt{font-size:7.9pt}
.drittel{flex:1}
.drittel .hauptgrid{display:grid;grid-template-columns:62mm 1fr;gap:4mm;flex:1;min-height:0}
.drittel figure{height:100%}
.drittel .txt{overflow:hidden;font-size:8pt}
.drittel h2{margin-bottom:1.5mm}
.drittel .nebenbei{font-size:7.6pt;border-top:.3mm dotted #999;margin-top:1.5mm;padding-top:1mm}
.drittel .nebenbei b{font-family:"Roboto Condensed",Arial,sans-serif;font-weight:900}
.leerbox{color:#888;font-style:italic;padding:3mm 0}
.impressum{font:6.4pt "Roboto Condensed",Arial,sans-serif;color:#777;border-top:.3mm solid #999;padding-top:1mm;margin-top:2mm}
/* Werkstatt-Seite */
.wtitel{margin:1mm 0 3mm}
.wgrid{display:grid;grid-template-columns:1.25fr 1fr;gap:5mm}
.ziel{font-weight:700;font-size:10pt;line-height:1.3;margin-bottom:3mm}
.badges{display:flex;gap:1.5mm;margin-bottom:3mm}
.badge{background:#111;color:#fff;font:700 7.5pt "Roboto Condensed",Arial,sans-serif;padding:.6mm 2mm}
.badge.g{background:#ffd400;color:#111}
.schritte{list-style:none;counter-reset:s;display:flex;flex-direction:column;gap:2mm;margin-bottom:3mm}
.schritte li{counter-increment:s;display:flex;gap:2.5mm;font-size:8.8pt;line-height:1.35}
.schritte li::before{content:counter(s);flex:0 0 6mm;height:6mm;background:#d0021b;color:#fff;font-family:Anton,KnallerFett,Impact,sans-serif;
 font-size:10pt;display:flex;align-items:center;justify-content:center}
.prompt{background:#111;color:#f5f5f5;padding:3mm;font:7.8pt/1.45 "JetBrains Mono",Consolas,monospace;white-space:pre-wrap;border-left:2mm solid #ffd400}
.prompt .pk{display:block;font:900 7pt "Roboto Condensed",Arial,sans-serif;color:#ffd400;text-transform:uppercase;margin-bottom:1mm}
.kasten{border:.6mm solid #111;margin-bottom:3mm}
.kasten .kk{background:#d0021b;color:#fff;font-family:Anton,KnallerFett,Impact,sans-serif;font-size:11pt;padding:.6mm 2.5mm;text-transform:uppercase}
.kasten .ki{padding:2.5mm}
.kasten h4{font-size:12pt;margin-bottom:1.2mm}
.kasten p{font-size:8.2pt;margin-bottom:1.5mm}
.kasten.gelb{background:#ffd400;border-color:#ffd400}.kasten.gelb .kk{background:#111}
.wnews{border-top:1.2mm solid #111;margin-top:4mm;padding-top:2.5mm;display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;flex:1;min-height:0;overflow:hidden}
.wnews article{overflow:hidden}
.wnews h4{font-size:10.5pt;margin-bottom:1mm}
.wnews .txt{font-size:7.6pt}
/* Solar-Seite */
.sgrid{display:grid;grid-template-columns:1.15fr 1fr;gap:5mm;margin-top:2mm}
.halbspalte .txt{font-size:8.2pt}
/* Solar-Tabelle */
.angtab td{font-size:7pt}.angtab i{color:#777;font-style:normal}
.tab .rot{color:#d0021b}
.tab{width:100%;border-collapse:collapse;font:7.2pt "Roboto Condensed",Arial,sans-serif}
.tab th{text-align:left;background:#111;color:#fff;padding:.8mm 1.2mm;font-weight:700}
.tab td{padding:.9mm 1.2mm;border-bottom:.2mm solid #ccc}
.tab tr:nth-child(odd) td{background:#fffbe0}
.fussnote{font-size:6.6pt!important;color:#555;margin-top:1.5mm}
.deals{display:grid;grid-template-columns:repeat(3,1fr);gap:2.5mm 4mm}
.deals article{border-left:1.2mm solid #ffd400;padding-left:2mm;overflow:hidden;max-height:24mm}
.deals h4{font-size:9.5pt;margin-bottom:.6mm}
.deals p{font-size:7.4pt}
/* ===== Bild-Look: Serifen-Text, schwarze Schlagzeilen, wenig Farbe ===== */
body{font-family:"PT Serif",Georgia,"Times New Roman",serif;font-size:8pt;line-height:1.3}
.S{font-family:"PT Serif",Georgia,serif;font-weight:700;line-height:1.08;letter-spacing:-.1px}
.G{font-family:Anton,KnallerFett,Impact,sans-serif;font-weight:400;line-height:.9;letter-spacing:-.6px;color:#111;hyphens:manual}
.vier h3.H,.zwei h3.H,.deals h4.H,.wnews h4.H,.reihe h3.H{font-family:"PT Serif",Georgia,serif;font-weight:700;text-transform:none;line-height:1.1}
.kopf{border-bottom:none;padding-bottom:0;margin-bottom:2mm;align-items:flex-end}
.kopf .rubrik{background:none;color:#111;font-size:22pt;padding:0;line-height:.9}
.kopf .kname{font-size:9pt}
.kopf .snr{background:#d0021b}
.kopf + *{border-top:.9mm solid #111;padding-top:2mm}
.label b{background:#d0021b}.label span{background:#111;height:.4mm}
.dach{color:#d0021b}
/* Titelseite */
.tb{padding:6mm 7mm 5mm}
.tb-oben{display:grid;grid-template-columns:42mm 1fr 46mm;gap:3mm;height:46mm}
.tb-datum{font-size:7pt;font-weight:900;letter-spacing:.3px;margin-bottom:.8mm}
.tb-logo .logo{width:42mm;height:33mm;font-size:21pt}
.tb-slogan{font-size:6pt;font-weight:900;color:#d0021b;text-transform:uppercase;margin-top:.8mm;line-height:1.2}
.tb-portraits{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:27mm 1fr;gap:1.5mm}
.tb-portraits figure{height:27mm}
.tb-portraits figcaption{display:none}
.pcap{position:absolute;left:0;bottom:0;right:0;background:rgba(0,0,0,.7);color:#fff;font-size:5.8pt;font-weight:700;padding:.4mm 1mm;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tb-ph{grid-column:1/-1;font-size:13.5pt;overflow:hidden}
.sh{font-size:6.5pt;font-weight:900;color:#d0021b;text-transform:uppercase;white-space:nowrap}
.tb-anz{border:.5mm solid #111;padding:2mm 2.5mm;background:#fff6c9;display:flex;flex-direction:column;gap:1mm;overflow:hidden}
.anzk{font-size:6.5pt;font-weight:900;color:#fff;background:#d0021b;align-self:flex-start;padding:.2mm 1.5mm}
.tb-anz .H{font-size:12.5pt;text-transform:none;line-height:1}
.tb-anz p{font-size:7pt}.anzf{margin-top:auto;font-size:7.5pt;font-weight:900;color:#d0021b}
.tb-dach{margin-top:2.5mm;font-size:8.5pt;font-weight:900;color:#d0021b;text-transform:uppercase}
.tb .G{margin:.5mm 0 2.5mm}
.tb-haupt{display:grid;grid-template-columns:40mm 1fr 47mm;grid-template-rows:minmax(0,1fr);gap:3mm;flex:1;min-height:0;border-top:.9mm solid #111;padding-top:2mm}
.tb-links{border-right:.3mm solid #111;padding-right:2.5mm;overflow:hidden;display:flex;flex-direction:column;font-size:7.3pt;line-height:1.28}
.kn{margin-bottom:1.5mm;hyphens:auto;flex:0 1 auto;overflow:hidden;min-height:0}.kn b{color:#d0021b;font-family:"Roboto Condensed",Arial,sans-serif;font-weight:900}
.kn .kt{font-weight:700}.kn i{font-style:normal;font-family:"Roboto Condensed",Arial,sans-serif;font-weight:900;font-size:6.3pt;color:#d0021b}
.zitat{border-top:.9mm solid #d0021b;padding-top:1mm;margin:1mm 0 2mm;flex:0 0 auto}
.zq{font-family:Anton,KnallerFett,Impact,sans-serif;color:#d0021b;font-size:30pt;line-height:1;height:7mm;overflow:hidden}
.zitat .S{font-size:9.5pt}.zk{font-size:6pt;font-weight:900;margin-top:.8mm}
.kitipp{border:.4mm solid #111;padding:1.5mm;font-size:7pt;flex:0 0 auto}.kitipp .kk{background:#111;color:#fff;font-weight:900;font-size:7pt;
 margin:-1.5mm -1.5mm 1mm;padding:.4mm 1.5mm}.kitipp b{font-size:8pt}
.tb-mitte{display:flex;flex-direction:column;min-height:0;overflow:hidden}
.tb-mitte figure{height:74mm;flex:0 0 auto}
.tb-mitte .vs{font-size:12pt;margin:2mm 0 1.5mm}
.txt2{column-count:2;column-gap:3.5mm;column-rule:.2mm solid #bbb;font-size:7.9pt;overflow:hidden;flex:1;min-height:0}
.txt2 p{margin-bottom:1.2mm}.txt2 .quelle{break-inside:avoid}
.tb-rechts{border-left:.3mm solid #111;padding-left:2.5mm;overflow:hidden;display:flex;flex-direction:column;gap:2mm}
.rotlabel{background:#d0021b;color:#fff;font-size:7pt;font-weight:900;padding:.3mm 1.6mm;text-transform:uppercase}
.serie h3{font-size:13pt;margin:1mm 0 1.5mm}.serie .txt{font-size:7.5pt;margin-top:1.5mm}
.gv{display:grid;grid-template-columns:1fr 1fr;gap:1.5mm}
.gv>div{border:.4mm solid #111;font-size:6.6pt;line-height:1.2;overflow:hidden}
.gv .gk{color:#fff;font-weight:900;font-size:7pt;text-align:center;padding:.4mm 0}
.gv .gw .gk{background:#2e7d32}.gv .vl .gk{background:#c62828}
.gvb{height:16mm;background:#ddd center/cover}.gv p{padding:1mm}
.wetter{border:.4mm solid #111;font-family:"Roboto Condensed",Arial,sans-serif}
.wk{background:#0d47a1;color:#fff;font-weight:900;font-size:7pt;padding:.4mm 1.5mm}
.wt{display:grid;grid-template-columns:15mm 9mm 1fr auto auto;align-items:center;gap:1mm;font-size:7pt;padding:0 1.5mm;border-bottom:.2mm solid #ddd}
.wt b{font-size:10pt}.wt .mn{color:#666}.wt .rg{color:#1e88e5;font-size:6.5pt}
.solarz{font-size:6.8pt;padding:1mm 1.5mm;background:#fff6c9}
.muell{border:.4mm solid #111;border-top:0;font-size:7pt}
.muell .mk{background:#2e7d32;color:#fff;font-weight:900;padding:.4mm 1.5mm}
.mzd{display:grid;grid-template-columns:3mm 1fr auto;gap:1.2mm;align-items:center;padding:.3mm 1.5mm;border-bottom:.2mm solid #ddd}
.mzd i{height:3mm;border-radius:.5mm}.mzd b{font-weight:900}.mzd.bald b{background:#d0021b;color:#fff;padding:0 1mm}
.monatd .mzahlen{display:grid;grid-template-columns:repeat(4,1fr);gap:1.5mm;text-align:center}
.monatd .mzahlen small{display:block;font-size:6pt;color:#555}.monatd .mzahlen b{font-size:11pt}
.monatd .mzahlen .rotb{background:#d0021b;color:#fff}.monatd .mzahlen .rotb small{color:#fff}
.vgl{font-size:7pt;margin:0 0 1mm}
.fazit{border-left:1.2mm solid #d0021b;background:#fff3f3;padding:1mm 2mm;font-weight:700}
.projliste{column-count:2;column-gap:5mm;column-rule:.2mm solid #bbb;font-size:7.2pt;line-height:1.25;padding-left:5mm;overflow:hidden;flex:1;min-height:0}
.projliste li{break-inside:avoid;margin-bottom:1.6mm}.projliste li::marker{font-family:Anton,KnallerFett,Impact,sans-serif;color:#d0021b;font-size:9pt}
.projliste b{font-size:8.6pt}.projliste .pq{color:#d0021b;font-weight:900;font-size:6.2pt;text-transform:uppercase}
.dbalken{display:flex;align-items:flex-end;gap:.4mm;height:14mm;margin:1.5mm 0 3.5mm}
.dbalken span{flex:1;background:#f5a300;position:relative}
.dbalken span.hz{background:repeating-linear-gradient(45deg,#f5a300,#f5a300 .6mm,#ffe08a .6mm,#ffe08a 1.2mm)}
.dbalken em{position:absolute;bottom:-3mm;left:-1mm;right:-1mm;text-align:center;font-size:4.8pt;font-style:normal}
.tb-banner{background:#111;color:#fff;display:flex;align-items:center;gap:3mm;padding:2mm 3mm;margin-top:2mm}
.tb-banner .G{color:#fff;font-size:19pt;text-transform:uppercase;flex:1;line-height:.95}
.tb-banner .bd{color:#ffd400;font-weight:900;font-size:7.5pt;text-transform:uppercase}
.tb-banner .bs{background:#ffd400;color:#111;font-weight:900;font-size:8pt;padding:.5mm 2mm;white-space:nowrap}
.tb-inhalt{font-size:6.6pt;margin-top:1.2mm;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.tb-inhalt b{color:#d0021b}
/* ===== Boulevard kräftiger ===== */
.dachbox{display:inline-block;align-self:flex-start;background:#d0021b;color:#fff;font-weight:900;font-size:8pt;text-transform:uppercase;
 padding:.5mm 2mm;margin-bottom:1.2mm;letter-spacing:.2px}
.G{margin-bottom:2mm}
.stoerer{width:27mm;height:27mm;font-size:13pt;background:#ffd400;color:#d0021b;border:.8mm solid #d0021b;top:5mm;right:5mm}
.v-haupt{display:flex;flex-direction:column}
.v-bild figure{height:92mm}
.v-unter{display:grid;grid-template-columns:1fr 52mm;gap:4mm;margin-top:2.5mm;height:62mm}
.v-text{overflow:hidden}.v-text .vs,.h-text .vs{font-size:10pt;margin-bottom:1.5mm}
.spalten2{column-count:2;column-gap:3mm;column-rule:.2mm solid #bbb;font-size:7.5pt;line-height:1.28}
.spalten2 p{margin-bottom:1mm}
.kkbox{border:.6mm solid #d0021b;overflow:hidden;font-size:7.2pt;line-height:1.25}
.kkk{background:#d0021b;color:#fff;font-size:12pt;padding:.6mm 2mm;margin-bottom:1.5mm}
.kkbox .kn{padding:0 2mm;margin-bottom:1.3mm}
.v-drei{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;border-top:1.4mm solid #d0021b;margin-top:3mm;padding-top:2.5mm;flex:1;min-height:0}
.v-drei article{overflow:hidden;border-right:.2mm solid #bbb;padding-right:3mm}.v-drei article:last-child{border:0}
.v-drei figure{height:30mm;margin-bottom:1.5mm}.v-drei h3{margin:.5mm 0 1.2mm}.v-drei .txt{font-size:7.5pt}
.h-grid{display:grid;grid-template-columns:1.1fr 1fr;gap:3.5mm;height:62mm}
.h-grid figure{height:62mm}.h-text{overflow:hidden}
.zwei h3.S{margin-bottom:1mm}
.d-grid{display:grid;grid-template-columns:66mm 1fr;gap:3.5mm;flex:1;min-height:0}
.d-grid figure{height:100%}.d-text{overflow:hidden;font-size:7.5pt}
.block{border-top:none}.block + .block{border-top:1.4mm solid #d0021b}
.label b{font-size:12pt}
.tb-dach{display:inline-block;background:#d0021b;color:#fff;padding:.5mm 2mm;align-self:flex-start}
.tb-dach .neu{background:#fff;color:#d0021b}
.tb-haupt{border-top:1.4mm solid #d0021b}
.sh{background:#d0021b;color:#fff;padding:0 1.2mm}
.tb-banner .bd{background:#d0021b;color:#fff;padding:.4mm 1.5mm}
.tb-mitte figure{height:80mm}
"""


# Schriften fürs PDF: werden einmal heruntergeladen (Google Fonts, freie OFL-Lizenz) und fest eingebettet
SCHRIFTEN = {"Anton-Regular.ttf": ("Anton", "400", "ofl/anton/Anton-Regular.ttf"),
             "PT_Serif-Regular.ttf": ("PT Serif", "400", "ofl/ptserif/PT_Serif-Web-Regular.ttf"),
             "PT_Serif-Bold.ttf": ("PT Serif", "700", "ofl/ptserif/PT_Serif-Web-Bold.ttf"),
             "RobotoCondensed.ttf": ("Roboto Condensed", "100 900", "ofl/robotocondensed/RobotoCondensed%5Bwght%5D.ttf")}


def schriften_css() -> str:
    ordner = BASIS / "fonts"
    ordner.mkdir(exist_ok=True)
    css = []
    for datei, (familie, gewicht, pfad) in SCHRIFTEN.items():
        f = ordner / datei
        if not f.exists():
            try:
                daten = laden("https://raw.githubusercontent.com/google/fonts/main/" + pfad)[0]
                if len(daten) > 10_000:
                    f.write_bytes(daten)
            except Exception:
                continue
        if f.exists():
            css.append(f'@font-face{{font-family:"{familie}";font-weight:{gewicht};src:url("{f.resolve().as_uri()}") format("truetype")}}')
    if len(css) < len(SCHRIFTEN):
        print(f"  Schriften: {len(css)}/{len(SCHRIFTEN)} eingebettet (Rest kommt über Google Fonts)")
    return "".join(css)


def hl(titel: str, stil: str, basis: float, tag: str = "h2") -> str:
    """Boulevard-Schlagzeile: schwarz, rot/gelb/schwarz hinterlegt oder rote Schrift."""
    gr = groesse(titel, basis)
    if stil in ("rot", "gelb", "schwarz"):
        return f'<{tag} class="H hl {stil}" style="{gr}"><span>{e(titel)}</span></{tag}>'
    return f'<{tag} class="H{" hl rotschrift" if stil == "rotschrift" else ""}" style="{gr}">{e(titel)}</{tag}>'


def text_html(a, woerter: int, lead=True) -> str:
    teile = []
    vs = vorspann(a)
    if lead and vs:
        teile.append(f'<p class="lead">{e(vs)}</p>')
    for p in artikel_absaetze(a, woerter):
        teile.append(f"<p>{e(p)}</p>")
    if not teile:
        teile.append('<p>Mehr dazu in der Originalmeldung.</p>')
    fz = (a.get("ki") or {}).get("fazit")
    if fz:
        teile.append(f'<p class="fazit"><b>FAZIT:</b> {e(fz)}</p>')
    teile.append(f'<div class="quelle">Quelle: {e(a.get("quelle") or "")} · {e(zeit_text(a.get("datum")))}</div>')
    return '<div class="txt">' + "".join(teile) + "</div>"


def bild(a, r, stoerer: str = "") -> str:
    src = a.get("bild_druck") or (a["bild"] if a["bild"].startswith("data:") else "")
    st = f'<div class="stoerer H">{e(stoerer)}</div>' if stoerer else ""
    if src:
        return (f'<figure><div class="foto" style="background-image:url(\'{src}\')"></div>{st}'
                f'<figcaption>Foto: {e(a.get("quelle") or r["titel"])}</figcaption></figure>')
    k = farbe(r)
    return f'<figure><div class="foto leer" style="--a:{k};--b:#111"><span class="wort H">{e(r["dach"])}</span></div>{st}</figure>'


STILE = ["plain", "plain", "rot", "plain", "schwarz"]


def werkstatt_seite(seitennr, kopf, r_werk, news) -> str:
    ws, auto, tipp = werkstatt_heute()
    if not ws:
        return ""
    schritte = "".join(f"<li><span>{e(x)}</span></li>" for x in ws["schritte"])
    s = [f"""<div class="seite">{kopf}<div class="dach">Workshop des Tages · {e(ws['feature'])}</div>
{hl(ws['titel'], 'rot', 26, 'h1').replace('<h1 class="', '<h1 class="wtitel ')}
<div class="wgrid"><div><div class="badges"><span class="badge">{e(ws['level'])}</span><span class="badge g">Dauer: {e(ws['dauer'])}</span></div>
<p class="ziel">{e(ws['ziel'])}</p><ol class="schritte">{schritte}</ol>
<div class="prompt"><span class="pk">Dein Prompt für Claude Code (auf der Webseite zum Kopieren)</span>{e(ws['prompt'])}</div></div>
<div><div class="kasten"><div class="kk">Automatisierung des Tages</div><div class="ki"><h4 class="H">{e(auto['titel'])}</h4>
<p>{e(auto['idee'])}</p><p><b>Werkzeuge:</b> {e(auto['werkzeuge'])}</p>
<div class="prompt" style="border-left-color:#d0021b"><span class="pk">Prompt</span>{e(kuerzen(auto['prompt'], 240))}</div></div></div>
<div class="kasten gelb"><div class="kk">Profi-Tipp</div><div class="ki"><h4 class="H">{e(tipp[0])}</h4><p>{e(tipp[1])}</p></div></div></div></div>"""]
    if news:
        s.append('<section class="wnews">')
        for a in news[:3]:
            s.append(f'<article><div class="dach">{neu_tag(a)}{e(dachzeile(a, r_werk))}</div>'
                     f'<h4 class="H">{e(schlagzeile(a))}</h4>{text_html(a, 130)}</article>')
        s.append("</section>")
    s.append("</div>")
    return "\n".join(s)


SOLAR_BEISPIELE = [("1 Modul · 450 Wp · senkrecht nach Süden", 450, "Süd, senkrecht am Geländer"),
                   ("2 Module · 900 Wp · senkrecht nach Süden", 900, "Süd, senkrecht am Geländer"),
                   ("2 Module · 900 Wp · schräg nach Süden", 900, "Süd, schräg (ca. 30°)"),
                   ("4 Module · 1.800 Wp · Ost/West schräg", 1800, "Ost oder West, schräg")]


def solar_seite(seitennr, kopf, r_solar, solar_news, r_balkon, deals) -> str:
    tipp = werkstatt.solar_heute(dt.date.today().toordinal()) if werkstatt and hasattr(werkstatt, "solar_heute") else None
    s = [f"""<div class="seite">{kopf}<div class="dach">Sonnenstrom vom Balkon · Ideen, Angebote und Meldungen aus {e(REGION[0])} & Umgebung</div>
{hl("Sonne vom Balkon: So viel kannst du sparen", "gelb", 28, "h1")}<div class="sgrid">"""]
    if solar_news:
        a = solar_news[0]
        s.append(f"""<article class="haupt halbspalte"><div class="dach">{neu_tag(a)}{e(dachzeile(a, r_solar))}</div>
{hl(schlagzeile(a), 'plain', 16)}<figure style="height:46mm;margin:1.5mm 0 2mm">{bild(a, r_solar)[8:-9]}</figure>{text_html(a, 110)}</article>""")
    else:
        s.append("<div></div>")
    zeilen = ""
    if werkstatt and hasattr(werkstatt, "ersparnis_anlage"):
        for name, wp, sp, preis in werkstatt.ANLAGEN_BEISPIELE:
            x = werkstatt.ersparnis_anlage(wp, sp, preis)
            zeilen += (f"<tr><td>{e(name)}</td><td>{de_zahl(x['preis'])} €</td><td>{de_zahl(x['kwh'])}</td><td>{de_zahl(x['selbst'])}</td>"
                       f"<td><b>{x['euro']} €</b></td><td><b class='rot'>{de_zahl(x['jahre'], 1)} J.</b></td></tr>")
    s.append(f"""<div>{monat_kasten_druck()}<div class="kasten"><div class="kk">Rechenbeispiele {e(WOHNORT['name'].split()[0])}/Göppingen</div><div class="ki"><table class="tab">
<tr><th>Anlage</th><th>Preis ca.</th><th>kWh/ Jahr</th><th>selbst genutzt</th><th>Ersparnis/ Jahr</th><th>lohnt nach</th></tr>{zeilen}</table>
<p class="fussnote">Annahmen: ca. 1.000 kWh pro kWp bei optimaler Lage, Montage senkrecht am Südbalkon, 0,35 €/kWh, Haushalt ca. 3.000 kWh/Jahr, 800-W-Wechselrichter, Speicher mit ca. 230 Ladezyklen/Jahr und 10 % Verlust, typische Set-Preise Nov. 2026. Akkus halten ca. 8–15 Jahre. Eigene Werte: Rechner auf der Webseite.</p></div></div>
{f'<div class="kasten gelb"><div class="kk">Solar-Tipp des Tages</div><div class="ki"><h4 class="H">{e(tipp[0])}</h4><p>{e(tipp[1])}</p></div></div>' if tipp else ''}</div></div>""")
    gerechnet = angebote_durchrechnen(deals)
    if gerechnet:
        s.append('<div class="label" style="--k:#16a34a;margin-top:3mm"><b>Angebote durchgerechnet</b><span></span></div><table class="tab angtab">'
                 '<tr><th>Angebot</th><th>Leistung</th><th>Preis</th><th>Ersparnis/Jahr</th><th>lohnt nach</th></tr>')
        for a, w, x, art in sorted(gerechnet, key=lambda t: t[2]["jahre"])[:6]:
            lst = (f"{de_zahl(w['wp'])} Wp" if w["wp"] else "–") + (f" + {de_zahl(w['kwh'], 1)} kWh" if w["kwh"] else "")
            s.append(f"<tr><td><a href='{e(link(a))}'>{e(kuerzen(schlagzeile(a), 80))}</a> <i>({e(art)})</i></td><td>{lst}</td>"
                     f"<td>{de_zahl(w['preis'])} €</td><td><b>{x['euro']} €</b></td><td><b class='rot'>{de_zahl(x['jahre'], 1)} J.</b></td></tr>")
        s.append("</table>")
    rest = [a for a in deals if not any(a is g[0] for g in gerechnet)]
    if rest:
        s.append('<div class="label" style="--k:#eab308;margin-top:3mm"><b>Weitere Angebote</b><span></span></div><div class="deals">')
        for a in rest[:3]:
            s.append(f'<article><div class="dach">{neu_tag(a)}{e(a.get("quelle") or "")}</div>'
                     f'<h4 class="H">{e(schlagzeile(a))}</h4><p>{e(" ".join(artikel_absaetze(a, 18)))}</p></article>')
        s.append("</div>")
    if len(solar_news) > 1:
        s.append('<div class="zwei" style="flex:1">')
        for a in solar_news[1:3]:
            s.append(f'<article><div class="dach">{neu_tag(a)}{e(dachzeile(a, r_solar))}</div>'
                     f'{hl(schlagzeile(a), "plain", 11, "h3")}{text_html(a, 60, lead=False)}</article>')
        s.append("</div>")
    s.append("</div>")
    return "\n".join(s)


def monat_zeile() -> str:
    b = solar_bilanz()
    if not b:
        return ""
    return (f'<br>{e(b["monat"])}: {de_zahl(b["bisher"], 1)} kWh bisher + {de_zahl(b["heute"], 1)} heute = '
            f'<b>{de_zahl(b["summe"], 1)} kWh</b> (≈ {de_zahl(b["euro"], 2)} €)')


def monat_kasten_druck() -> str:
    b = solar_bilanz()
    if not b:
        return ""
    hoch = max((t["kwh"] for t in b["tage"]), default=1) or 1
    balken = "".join(f'<span class="{"hz" if t["status"] == "erwartet" else ""}" style="height:{max(4, t["kwh"] / hoch * 100):.0f}%">'
                     f'<em>{t["datum"].day}</em></span>' for t in b["tage"])
    return (f'<div class="kasten monatd"><div class="kk">Monatsbilanz {e(b["monat"])} · dein {BALKON_NAME}</div><div class="ki">'
            f'<div class="mzahlen C"><div><small>bisher 1.–{b["bis_tag"]}.</small><b>{de_zahl(b["bisher"], 1)} kWh</b></div>'
            f'<div><small>heute {"bis jetzt" if b["abends"] else "erwartet"}</small><b>+{de_zahl(b["heute"], 1)}</b></div>'
            f'<div class="rotb"><small>Monat gesamt</small><b>{de_zahl(b["summe"], 1)} kWh</b></div>'
            f'<div><small>gespart</small><b>{de_zahl(b["euro"], 2)} €</b></div></div><div class="dbalken">{balken}</div>'
            + (f'<p class="vgl C">Zum Vergleich ganzer {e(b["monat"])}: ' + " · ".join(f"<b>{j}: {de_zahl(v, 1)} kWh</b>" for j, v in gleicher_monat_frueher())
               + "</p>" if gleicher_monat_frueher() else "")
            + f'<p class="fussnote">Vergangene Tage aus der gemessenen Sonneneinstrahlung in {e(WOHNORT["name"])}, heute Vorhersage (gestreift). '
            f'Grobe Schätzung – genau zeigt es dein Wechselrichter.</p></div></div>')


def druck_bauen(ausgabe, demo=False) -> str:
    heute = dt.datetime.now()
    r_nach_id = {r["id"]: (r, l) for r, l in ausgabe}
    auf_r, auf = aufmacher_finden([(r, l) for r, l in ausgabe if r["id"] != "werkstatt" and not r.get("nur_rubrik")])
    benutzt = {id(auf)} if auf else set()
    nr = heute.timetuple().tm_yday
    seite_von = {}
    for n, ids in enumerate(PDF_SEITEN, start=2):
        for i in ids:
            seite_von[i] = n

    s = [f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>{e(ZEITUNG_NAME)} – {e(datum_heute())}</title>
<style>{schriften_css()}</style>{FONTS_DRUCK}<style>{DRUCK_CSS}</style></head><body>"""]

    # ── Titelseite – Aufbau wie eine echte Boulevard-Titelseite ──
    GEWINN = ["gewinnt", "sieg", "siegt", "rekord", "durchbruch", "triumph", "meister", "jubel", "rettet", "feiert",
              "kazandı", "galibiyet", "zafer", "bestpreis", "tiefstpreis", "erfolg", "geschafft"]
    VERLUST = ["verliert", "niederlage", "pleite", "rückruf", "streik", "absturz", "kaybetti", "mağlubiyet", "scheitert",
               "entlassen", "insolvenz", "panne", "ausfall", "sperre", "teurer", "warnt", "blamage", "aus für"]
    pool = []
    for r, l in ausgabe:
        if r["id"] == "werkstatt" or r.get("nur_rubrik"):      # Sexualität steht nur in ihrer Rubrik, nicht auf der Titelseite
            continue
        pool += [(r, a) for a in l[:5] if a is not auf]
    pool.sort(key=lambda x: x[1]["punkte"] + (3 if x[1]["bild"] else 0), reverse=True)

    def nimm(bed, anzahl, rubriken_einmal=True):
        out, rub = [], set()
        for r, a in pool:
            if id(a) in benutzt or not bed(r, a) or (rubriken_einmal and r["id"] in rub):
                continue
            out.append((r, a)); benutzt.add(id(a)); rub.add(r["id"])
            if len(out) == anzahl:
                break
        return out

    def enthaelt(a, woerter):
        t = f" {schlagzeile(a)} {a['titel']} ".lower()
        return any(w in t for w in woerter)

    gewinner = nimm(lambda r, a: enthaelt(a, GEWINN), 1)
    verlierer = nimm(lambda r, a: enthaelt(a, VERLUST), 1)
    oben = nimm(lambda r, a: hat_foto(a), 3)
    rechts = nimm(lambda r, a: hat_foto(a), 1)
    banner = nimm(lambda r, a: True, 1)
    kurz = nimm(lambda r, a: True, 5, rubriken_einmal=False)
    ws, _, tipp = werkstatt_heute()
    seite = lambda r: seite_von.get(r["id"], "")

    def riesen_groesse(t):
        return max(30, min(84, 2650 / max(len(t), 1)))

    logo = "".join(f"<span>{e(w)}</span>" for w in ZEITUNG_NAME.replace("-", " ").split())
    s.append(f"""<div class="seite tb"><div class="tb-oben"><div class="tb-logo"><div class="tb-datum C">{e(datum_heute().upper())}</div>
<div class="logo H">{logo}</div><div class="tb-slogan C">Unabhängig · Persönlich · Nr. {nr} · 0,00 €{" · DEMO" if demo else ""}</div></div>
<div class="tb-portraits">""")
    for r, a in oben:
        s.append(f'<figure>{bild(a, r)[8:-9]}<span class="pcap C">{e(dachzeile(a, r))}</span></figure>')
    if oben:
        r0, a0 = oben[0]
        s.append(f'<div class="tb-ph S">{e(schlagzeile(a0))} <span class="sh C">Seite {seite(r0)}</span></div>')
    s.append("</div>")
    if ws:
        s.append(f"""<div class="tb-anz"><div class="anzk C">KI-WERKSTATT · SEITE {seite_von.get('werkstatt', 2)}</div>
<div class="H">{e(ws['titel'])}</div><p>{e(ws['level'])} · {e(ws['dauer'])} · mit fertigem Prompt für Claude Code</p>
<div class="anzf C">Heute selbst ausprobieren!</div></div>""")
    else:
        s.append("<div></div>")
    s.append("</div>")

    if auf:
        g = schlagzeile(auf)
        s.append(f'<div class="tb-dach C">{neu_tag(auf)}{e(dachzeile(auf, auf_r))}</div>'
                 f'<h1 class="G" style="font-size:{riesen_groesse(g):.0f}pt">{e(g)}</h1>')

    # Hauptzone: Kurzmeldungen | Aufmacher | Serie + Gewinner/Verlierer + Wetter
    s.append('<div class="tb-haupt"><aside class="tb-links">')
    for r, a in kurz:
        s.append(f'<p class="kn"><b>{e(dachzeile(a, r))}</b> – <span class="kt">{e(schlagzeile(a))}.</span> '
                 f'{e(" ".join(artikel_absaetze(a, 11)))} <i>S. {seite(r)}</i></p>')
    s.append(f'<div class="zitat"><div class="zq">“</div><div class="S">{e(SPRUECHE[heute.toordinal() % len(SPRUECHE)])}</div>'
             f'<div class="zk C">SPRUCH DES TAGES</div></div>')
    if tipp:
        s.append(f'<div class="kitipp"><div class="kk C">KI-TIPP</div><b>{e(tipp[0])}</b><p>{e(kuerzen(tipp[1], 110))}</p></div>')
    s.append("</aside>")
    if auf:
        s.append(f"""<section class="tb-mitte">{bild(auf, auf_r, stoerer=("NEU!" if auf.get("neu") else auf_r["dach"] + "!"))}<div class="vs S">{e(vorspann(auf) or kuerzen(auf['teaser'], 140))}</div>
<div class="txt2">{''.join(f'<p>{e(p)}</p>' for p in artikel_absaetze(auf, 170))}
<div class="quelle">Quelle: {e(auf.get('quelle') or '')} · mehr auf Seite {seite(auf_r)}</div></div></section>""")
    s.append('<aside class="tb-rechts">')
    for r, a in rechts:
        s.append(f"""<div class="serie"><span class="rotlabel C">{e(r['dach'])}</span><h3 class="S">{e(schlagzeile(a))}</h3>
<figure style="height:34mm">{bild(a, r)[8:-9]}</figure><div class="txt">{''.join(f'<p>{e(p)}</p>' for p in artikel_absaetze(a, 45))}</div>
<div class="sh C">Seite {seite(r)}</div></div>""")
    if gewinner or verlierer:
        s.append('<div class="gv">')
        for titel, liste, kl in (("GEWINNER", gewinner, "gw"), ("VERLIERER", verlierer, "vl")):
            if liste:
                r, a = liste[0]
                th = f'<div class="gvb" style="background-image:url(\'{a.get("bild_druck") or a["bild"]}\')"></div>' if hat_foto(a) else ""
                s.append(f'<div class="{kl}"><div class="gk C">{titel}</div>{th}<p><b>{e(schlagzeile(a))}</b></p></div>')
            else:
                s.append("<div></div>")
        s.append("</div>")
    if WETTER:
        tage = ["Heute", "Morgen", "Übermorgen"]
        zeilen = "".join(f'<div class="wt"><span>{tage[i] if i < 3 else w["datum"].strftime("%a")}</span>{wetter_symbol(w["code"], "8mm")}'
                         f'<b>{w["max"]}°</b><span class="mn">{w["min"]}°</span><span class="rg">{w["regen"]} %</span></div>'
                         for i, w in enumerate(WETTER[:2]))
        h0 = WETTER[0]
        s.append(f"""<div class="wetter"><div class="wk C">WETTER {e(WOHNORT['name'].split()[0].upper())}</div>{zeilen}
<div class="solarz C">Heute {e(WETTER_TEXT.get(h0['code'], ''))}, {h0['sonne_h']:.1f} Std. Sonne.<br><b>Dein {BALKON_NAME}: ca. {h0['solar_kwh']:.1f} kWh</b>
(≈ {h0['solar_kwh'] * 0.35:.2f} €){monat_zeile()}</div></div>""")
    naechste = muell_naechste()[:3]
    if naechste:
        s.append('<div class="muell C"><div class="mk">MÜLL EBERSBACH</div>' + "".join(
            f'<div class="mzd{" bald" if (t["datum"] - dt.date.today()).days <= 1 else ""}"><i style="background:{MUELL_ARTEN[t["art"]][1]}"></i>'
            f'<span>{e(MUELL_ARTEN[t["art"]][0].replace(" (blaue Tonne)", ""))}</span><b>{e(wann(t["datum"]))}</b></div>'
            for t in naechste) + "</div>")
    s.append("</aside></div>")

    for r, a in banner:
        s.append(f'<div class="tb-banner"><span class="bd C">{e(r["dach"])}</span><span class="G">{e(schlagzeile(a))}</span>'
                 f'<span class="bs C">Seite {seite(r)}</span></div>')

    def seiten_name(ids):
        if ids == ["werkstatt"]:
            return "KI-Werkstatt"
        if ids == ["solar", "balkon"]:
            return "Solar & Angebote"
        return " · ".join(r_nach_id[i][0]["titel"] for i in ids if i in r_nach_id)

    s.append('<div class="tb-inhalt C"><b>HEUTE:</b> ' + " &nbsp;|&nbsp; ".join(
        f'<b>{n}</b> {e(seiten_name(ids))}' for n, ids in enumerate(PDF_SEITEN, start=2)) + "</div></div>")

    # ── Innenseiten ──
    for seitennr, ids in enumerate(PDF_SEITEN, start=2):
        erste = r_nach_id.get(ids[0], (None, None))[0]
        rubrik = ("KI-WERKSTATT" if ids == ["werkstatt"] else "SOLAR" if ids == ["solar", "balkon"]
                  else "BANDGALVANIK" if ids == ["galvanik"] else "LIFESTYLE" if "haare" in ids else (erste["dach"] if erste else ""))
        kopf = (f'<header class="kopf"><span class="rubrik H">{e(rubrik)}</span><span class="kname">{e(ZEITUNG_NAME)}</span>'
                f'<span>{e(datum_heute())}</span><span class="snr H">{seitennr}</span></header>')
        if ids == ["werkstatt"]:
            r_w, news = r_nach_id.get("werkstatt", (None, []))
            s.append(werkstatt_seite(seitennr, kopf, r_w, news))
            continue
        if ids == ["galvanik"]:
            r_g, news = r_nach_id.get("galvanik", ({"titel": "Bandgalvanik", "dach": "BANDGALVANIK", "id": "galvanik"}, []))
            s.append(galvanik_seite(seitennr, kopf, r_g, news))
            continue
        if ids == ["druck3d"]:
            r_d, news = r_nach_id.get("druck3d", ({"titel": "3D-Druck mit KI", "dach": "3D-DRUCK MIT KI", "id": "druck3d"}, []))
            s.append(druck3d_seite(kopf, r_d, news))
            continue
        if ids == ["solar", "balkon"]:
            r_s, sn = r_nach_id.get("solar", ({"titel": "Solar", "dach": "SOLAR", "id": "solar"}, []))
            r_b, dl = r_nach_id.get("balkon", ({"titel": "Angebote", "dach": "SOLAR", "id": "balkon"}, []))
            s.append(solar_seite(seitennr, kopf, r_s, sn, r_b, dl))
            continue
        art = {1: "voll", 2: "halb"}.get(len(ids), "drittel")
        s.append(f'<div class="seite">{kopf}')
        for bi, rid in enumerate(ids):
            if rid not in r_nach_id:
                continue
            r, liste = r_nach_id[rid]
            liste = [a for a in liste if id(a) not in benutzt] or liste
            k = farbe(r) if r["id"] == "gs" else "#d0021b"
            label = f'<div class="label"><b>{e(r["titel"])}</b><span></span></div>' if art != "voll" else ""
            s.append(f'<section class="block {art}" style="--k:{k}">{label}')
            if not liste:
                s.append((kuratiert_pdf(rid) or '<p class="leerbox">Heute keine Meldungen in dieser Rubrik.</p>') + '</section>')
                continue
            if rid == "community":
                s.append('<ol class="projliste">' + "".join(
                    f'<li><b class="S">{e(schlagzeile(a))}</b> <span class="pq C">{e(a.get("quelle") or "")}</span>'
                    + (f'<br>{e(" ".join(artikel_absaetze(a, 20)))}' if artikel_absaetze(a, 20) else "") + "</li>"
                    for a in liste[:15]) + "</ol></section>")
                continue
            top = max(liste[:3], key=lambda a: a["punkte"] + (4 if a["bild"] else 0))
            rest = [a for a in liste if a is not top]
            stil = STILE[(seitennr + bi) % len(STILE)]
            def riese(t, faktor, lo, hi):
                return f"font-size:{max(lo, min(hi, faktor / max(len(t), 1))):.0f}pt"

            def kurz_box(items, titel="KURZ & KNAPP"):
                if not items:
                    return ""
                return ('<aside class="kkbox"><div class="kkk H">' + titel + '</div>' + "".join(
                    f'<p class="kn"><b>{e(dachzeile(a, r))}</b> – <span class="kt">{e(schlagzeile(a))}.</span> '
                    f'{e(" ".join(artikel_absaetze(a, 16)))}</p>' for a in items) + "</aside>")

            stoerer = "NEU!" if top.get("neu") else (r["dach"] + "!")
            if art == "voll":
                g = schlagzeile(top)
                s.append(f"""<article class="v-haupt"><div class="dachbox C">{e(dachzeile(top, r))}</div>
<h2 class="G" style="{riese(g, 2300, 24, 46)}">{e(g)}</h2>
<div class="v-bild">{bild(top, r, stoerer=stoerer)}</div>
<div class="v-unter"><div class="v-text"><div class="vs S">{e(vorspann(top))}</div><div class="spalten2">{''.join(f'<p>{e(p)}</p>' for p in artikel_absaetze(top, 170))}
<div class="quelle">Quelle: {e(top.get('quelle') or '')}</div></div></div>{kurz_box(rest[3:7])}</div></article><div class="v-drei">""")
                for j, a in enumerate(rest[:3]):
                    stil_k = "rot" if j == 1 else "plain"
                    kopf_k = (f'<h3 class="S hl rot" style="font-size:11.5pt"><span>{e(schlagzeile(a))}</span></h3>' if stil_k == "rot"
                              else f'<h3 class="S" style="font-size:12pt">{e(schlagzeile(a))}</h3>')
                    s.append(f"""<article>{bild(a, r) if hat_foto(a) else ''}<div class="dach">{neu_tag(a)}{e(dachzeile(a, r))}</div>
{kopf_k}<div class="txt">{''.join(f'<p>{e(p)}</p>' for p in artikel_absaetze(a, 45 if hat_foto(a) else 90))}</div></article>""")
                s.append("</div>")
            elif art == "halb":
                g = schlagzeile(top)
                s.append(f"""<div class="dachbox C">{e(dachzeile(top, r))}</div><h2 class="G" style="{riese(g, 1500, 17, 30)}">{e(g)}</h2>
<div class="h-grid">{bild(top, r, stoerer=stoerer if top.get('neu') else '')}<div class="h-text"><div class="vs S">{e(vorspann(top))}</div>
<div class="spalten2">{''.join(f'<p>{e(p)}</p>' for p in artikel_absaetze(top, 95))}</div></div></div><div class="zwei">""")
                for j, a in enumerate(rest[:2]):
                    kopf_k = (f'<h3 class="S hl rot" style="font-size:10.5pt"><span>{e(schlagzeile(a))}</span></h3>' if j == 0
                              else f'<h3 class="S" style="font-size:11pt">{e(schlagzeile(a))}</h3>')
                    s.append(f'<article><div class="dach">{neu_tag(a)}{e(dachzeile(a, r))}</div>{kopf_k}'
                             f'<div class="txt">{"".join(f"<p>{e(p)}</p>" for p in artikel_absaetze(a, 45))}</div></article>')
                s.append("</div>")
            else:
                g = schlagzeile(top)
                neben = rest[0] if rest else None
                nb = (f'<div class="nebenbei"><b>{e(schlagzeile(neben))}.</b> {e(" ".join(artikel_absaetze(neben, 26)))}</div>'
                      if neben else "")
                s.append(f"""<div class="dachbox C">{e(dachzeile(top, r))}</div><h2 class="G" style="{riese(g, 1100, 13, 22)}">{e(g)}</h2>
<div class="d-grid">{bild(top, r, stoerer=stoerer if top.get('neu') else '')}<div class="d-text"><div class="spalten2">{''.join(f'<p>{e(p)}</p>' for p in artikel_absaetze(top, 75))}</div>{nb}</div></div>""")
            s.append("</section>")
        if seitennr == len(PDF_SEITEN) + 1:
            s.append(f'<div class="impressum">{e(ZEITUNG_NAME)} wird automatisch aus RSS-Feeds erstellt '
                     f'({heute.strftime("%d.%m.%Y, %H:%M Uhr")}). Artikel: von Claude (KI) in eigenen Worten aus den genannten Quellen zusammengefasst – '
                     f'Angaben ohne Gewähr, Fotos gehören den Quellen. Gesundheitsmeldungen ersetzen keine ärztliche Beratung. Nur für den privaten Gebrauch.</div>')
        s.append("</div>")
    s.append("</body></html>")
    return "\n".join(s)


# ════════════════════════════════════════════════════════════════════
#  BLÄTTER-LESER – die PDF-Zeitung im Browser umblättern
# ════════════════════════════════════════════════════════════════════

def seiten_bilder(pdf_datei: Path, ordner: Path, dpi: int = 150):
    """Macht aus jeder PDF-Seite ein JPG (+ Vorschaubild). Nutzt PyMuPDF, sonst pdftoppm."""
    ziel = ordner / "seiten"
    if ziel.exists():
        shutil.rmtree(ziel)
    ziel.mkdir(parents=True)
    try:
        import fitz  # PyMuPDF
        doc = fitz.open(str(pdf_datei))
        for n, seite in enumerate(doc, start=1):
            seite.get_pixmap(dpi=dpi).save(str(ziel / f"seite-{n:02d}.png"))
    except ImportError:
        if not shutil.which("pdftoppm"):
            print("⚠ Für den Blätter-Leser fehlt PyMuPDF (pip install pymupdf) oder pdftoppm.")
            return []
        subprocess.run(["pdftoppm", "-r", str(dpi), "-png", str(pdf_datei), str(ziel / "roh")],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
        for f in sorted(ziel.glob("roh-*.png")):
            f.rename(ziel / f"seite-{int(f.stem.split('-')[-1]):02d}.png")
    seiten, minis = [], []
    for f in sorted(ziel.glob("seite-*.png")):
        try:   # als JPG speichern (kleiner) + Vorschaubild
            from PIL import Image
            bild = Image.open(f).convert("RGB")
            gross = f.with_suffix(".jpg")
            bild.save(gross, "JPEG", quality=80, optimize=True)
            mini = f.with_name(f.stem.replace("seite", "mini") + ".jpg")
            bild.thumbnail((240, 340))
            bild.save(mini, "JPEG", quality=70)
            f.unlink()
            seiten.append(f"seiten/{gross.name}")
            minis.append(f"seiten/{mini.name}")
        except Exception:
            seiten.append(f"seiten/{f.name}")
            minis.append(f"seiten/{f.name}")
    return list(zip(seiten, minis))


LESER_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;background:#1b1d22;color:#fff;font:14px/1.4 Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;overflow:hidden}
a{color:inherit;text-decoration:none}
.leiste{position:fixed;left:0;right:0;top:0;height:54px;display:flex;align-items:center;gap:8px;padding:0 12px;
 background:rgba(20,22,27,.92);backdrop-filter:blur(10px);z-index:10;border-bottom:1px solid rgba(255,255,255,.08)}
.leiste .titel{font-weight:700;flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.leiste .titel span{color:#ff4d5e}
.k{display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 12px;border-radius:10px;background:rgba(255,255,255,.08);
 color:#fff;font-weight:600;font-size:13px;border:0;cursor:pointer;white-space:nowrap}
.k:hover{background:rgba(255,255,255,.16)}.k.rot{background:#d0021b}.k.rot:hover{background:#e3122c}
.buehne{position:fixed;top:54px;bottom:92px;left:0;right:0;display:flex;align-items:center;justify-content:center;perspective:2600px}
.buch{position:relative;display:flex}
.buch .s{position:relative;background:#fff center/contain no-repeat;box-shadow:0 20px 60px rgba(0,0,0,.55)}
.buch .s.leer{background:transparent;box-shadow:none}
.buch .s.links::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,0) 85%,rgba(0,0,0,.18));pointer-events:none}
.buch .s.rechts::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.18),rgba(0,0,0,0) 15%);pointer-events:none}
.blatt{position:absolute;top:0;transform-style:preserve-3d;transform-origin:left center;transition:transform .75s cubic-bezier(.45,.05,.3,1);z-index:5}
.blatt .f,.blatt .b{position:absolute;inset:0;background:#fff center/contain no-repeat;backface-visibility:hidden;-webkit-backface-visibility:hidden}
.blatt .b{transform:rotateY(180deg)}
.blatt .f::after,.blatt .b::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.22),rgba(0,0,0,0) 30%);opacity:.0;transition:opacity .75s}
.blatt.dreht .f::after,.blatt.dreht .b::after{opacity:1}
.pfeil{position:fixed;top:50%;transform:translateY(-50%);width:46px;height:46px;border-radius:50%;border:0;background:rgba(255,255,255,.12);
 color:#fff;font-size:22px;cursor:pointer;z-index:6}
.pfeil:hover{background:rgba(255,255,255,.25)}.pfeil.l{left:12px}.pfeil.r{right:12px}
.pfeil[disabled]{opacity:.2;cursor:default}
.leiste2{position:fixed;left:0;right:0;bottom:0;height:92px;background:rgba(20,22,27,.95);display:flex;align-items:center;gap:8px;
 padding:0 12px;overflow-x:auto;border-top:1px solid rgba(255,255,255,.08);scrollbar-width:thin}
.mini{flex:0 0 auto;width:52px;height:74px;background:#fff center/cover;border-radius:4px;opacity:.55;cursor:pointer;border:2px solid transparent;position:relative}
.mini.an{opacity:1;border-color:#ff4d5e}
.mini span{position:absolute;bottom:-1px;right:2px;font-size:10px;font-weight:700;color:#111;text-shadow:0 0 3px #fff}
.nr{font-variant-numeric:tabular-nums;color:#aab;font-size:13px;white-space:nowrap}
.lupe{position:fixed;inset:0;background:#111;z-index:30;overflow:auto;display:none;-webkit-overflow-scrolling:touch}
.lupe.an{display:block}
.lupe img{display:block;width:100%;max-width:1400px;margin:0 auto 12px}
.lupe .zu{position:fixed;top:12px;right:12px;z-index:31}
.hinweis{position:fixed;bottom:104px;left:50%;transform:translateX(-50%);background:rgba(0,0,0,.7);padding:8px 14px;border-radius:999px;font-size:12.5px;white-space:nowrap;
 transition:opacity .6s;pointer-events:none}
@media(max-width:640px){.hinweis{font-size:11px;bottom:90px}.leiste .k .t{display:none}.pfeil{display:none}.leiste2{height:80px}.buehne{bottom:80px}.mini{width:44px;height:62px}}
"""

LESER_JS = r"""
const P = SEITEN, M = MINIS, n = P.length;
const buch = document.querySelector('.buch'), nrEl = document.querySelector('.nr');
const L = document.querySelector('.pfeil.l'), R = document.querySelector('.pfeil.r');
P.forEach(u => { const i = new Image(); i.src = u; });
let doppel = false, v = 0, laeuft = false, W = 0, H = 0;
const ansicht = k => doppel ? (k === 0 ? [null, 0] : [2*k-1, 2*k < n ? 2*k : null]) : [k];
const anzahl = () => doppel ? Math.floor(n/2) + 1 : n;
const bg = (el, s) => { if (s === null || s === undefined) { el.classList.add('leer'); el.style.backgroundImage = 'none'; }
  else { el.classList.remove('leer'); el.style.backgroundImage = `url('${P[s]}')`; } };
function masse(){
  doppel = innerWidth > innerHeight && innerWidth >= 900;
  const b = document.querySelector('.buehne').getBoundingClientRect();
  const maxH = b.height - 24, maxW = (b.width - (innerWidth < 640 ? 16 : 130)) / (doppel ? 2 : 1);
  H = Math.min(maxH, maxW * 297/210); W = H * 210/297;
}
function bauen(){
  masse();
  buch.innerHTML = '';
  (doppel ? ['links','rechts'] : ['einzel']).forEach(c => { const d = document.createElement('div'); d.className = 's ' + c;
    d.style.width = W + 'px'; d.style.height = H + 'px'; buch.appendChild(d); });
  zeigen();
}
function zeigen(){
  const a = ansicht(v), s = buch.querySelectorAll('.s');
  a.forEach((x, i) => bg(s[i], x));
  const seiten = a.filter(x => x !== null);
  nrEl.textContent = `Seite ${seiten.map(x => x+1).join('–')} / ${n}`;
  document.querySelectorAll('.mini').forEach((m, i) => m.classList.toggle('an', seiten.includes(i)));
  const akt = document.querySelector('.mini.an'); if (akt) akt.scrollIntoView({inline:'center', block:'nearest', behavior:'smooth'});
  L.disabled = v === 0; R.disabled = v >= anzahl() - 1;
  history.replaceState(null, '', '#s' + (seiten[0] + 1));
}
function blatt(vorne, hinten, start, ende, fertig){
  const b = document.createElement('div'); b.className = 'blatt';
  b.style.width = W + 'px'; b.style.height = H + 'px'; b.style.left = doppel ? W + 'px' : '0px';
  b.innerHTML = '<div class="f"></div><div class="b"></div>';
  bg(b.querySelector('.f'), vorne); bg(b.querySelector('.b'), hinten);
  if (hinten === null) b.querySelector('.b').style.background = '#f4f1ea';
  b.style.transition = 'none'; b.style.transform = `rotateY(${start}deg)`;
  buch.appendChild(b); b.getBoundingClientRect();
  b.style.transition = ''; b.classList.add('dreht'); b.style.transform = `rotateY(${ende}deg)`;
  let ok = false; const zu = () => { if (ok) return; ok = true; fertig(); b.remove(); laeuft = false; };
  b.addEventListener('transitionend', zu); setTimeout(zu, 900);
}
function vor(){
  if (laeuft || v >= anzahl() - 1) return; laeuft = true;
  const alt = ansicht(v), neu = ansicht(v + 1), s = buch.querySelectorAll('.s');
  if (doppel){ bg(s[1], neu[1]); blatt(alt[1], neu[0], 0, -180, () => { v++; zeigen(); }); }
  else { bg(s[0], neu[0]); blatt(alt[0], null, 0, -180, () => { v++; zeigen(); }); }
}
function zurueck(){
  if (laeuft || v <= 0) return; laeuft = true;
  const alt = ansicht(v), neu = ansicht(v - 1), s = buch.querySelectorAll('.s');
  if (doppel){ bg(s[0], neu[0]); blatt(neu[1], alt[0], -180, 0, () => { v--; zeigen(); }); }
  else { blatt(neu[0], null, -180, 0, () => { v--; zeigen(); }); }
}
function springen(seite){ v = doppel ? Math.floor((seite + 1) / 2) : seite; zeigen(); }
R.onclick = vor; L.onclick = zurueck;
addEventListener('keydown', e => { if (e.key === 'ArrowRight' || e.key === ' ') vor(); if (e.key === 'ArrowLeft') zurueck();
  if (e.key === 'Escape') lupe(false); });
let x0 = null, y0 = null;
buch.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, {passive:true});
buch.addEventListener('touchend', e => { if (x0 === null) return; const dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
  if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) (dx < 0 ? vor : zurueck)(); x0 = null; });
let ct; buch.addEventListener('click', e => { const r = buch.getBoundingClientRect(), rechts = e.clientX - r.left > r.width / 2;
  clearTimeout(ct); ct = setTimeout(() => (rechts ? vor : zurueck)(), 240); });
buch.addEventListener('dblclick', () => { clearTimeout(ct); lupe(true); });
document.querySelectorAll('.mini').forEach((m, i) => m.onclick = () => springen(i));
const LU = document.querySelector('.lupe');
function lupe(an){ if (an){ const a = ansicht(v).filter(x => x !== null);
  LU.querySelector('.bilder').innerHTML = a.map(x => `<img src="${P[x]}" alt="Seite ${x+1}">`).join(''); }
  LU.classList.toggle('an', an); }
document.querySelector('.lupeauf').onclick = () => lupe(true);
LU.querySelector('.zu').onclick = () => lupe(false);
let tw; addEventListener('resize', () => { clearTimeout(tw); tw = setTimeout(() => { const s = ansicht(v).find(x => x !== null) || 0; bauen(); springen(s); }, 150); });
const start = parseInt((location.hash.match(/s(\d+)/) || [])[1] || '1') - 1;
bauen(); if (start > 0) springen(Math.min(start, n - 1));
setTimeout(() => { const h = document.querySelector('.hinweis'); if (h) h.style.opacity = 0; }, 3500);
"""


def lesen_bauen(seiten, pdf_name: str, download_name: str) -> str:
    bilder = [s for s, _ in seiten]
    minis = "".join(f'<div class="mini" style="background-image:url(\'{e(m)}\')" title="Seite {i}"><span>{i}</span></div>'
                    for i, (_, m) in enumerate(seiten, start=1))
    js = LESER_JS.replace("SEITEN", json.dumps(bilder)).replace("MINIS", json.dumps([m for _, m in seiten]))
    return f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(ZEITUNG_NAME)} lesen – {e(datum_heute())}</title><style>{LESER_CSS}</style></head><body>
<div class="leiste"><a class="k" href="index.html" title="Zur Webseite">←<span class="t"> Webseite</span></a>
<div class="titel"><span>{e(ZEITUNG_NAME)}</span> · {e(datum_heute())}</div>
<button class="k lupeauf" title="Vergrößern">🔍<span class="t"> Zoom</span></button>
<a class="k" href="{e(pdf_name)}" target="_blank" rel="noopener" title="PDF im Browser öffnen">📄<span class="t"> PDF öffnen</span></a>
<a class="k rot" href="{e(pdf_name)}" download="{e(download_name)}" title="PDF herunterladen">⬇<span class="t"> Download</span></a></div>
<div class="buehne"><div class="buch"></div></div>
<button class="pfeil l" title="Zurück (←)">‹</button><button class="pfeil r" title="Weiter (→)">›</button>
<div class="leiste2"><span class="nr"></span>{minis}</div>
<div class="hinweis">Wischen oder tippen zum Umblättern · Doppeltipp = Zoom</div>
<div class="lupe"><button class="k rot zu">✕ Schließen</button><div class="bilder"></div></div>
<script>{js}</script></body></html>"""


def browser_finden():
    if os.environ.get("CHROME"):
        return os.environ["CHROME"]
    for n in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome",
              "msedge", "microsoft-edge"):
        p = shutil.which(n)
        if p:
            return p
    for p in (r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"):
        if Path(p).exists():
            return p
    return None


def pdf_drucken(html_datei: Path, pdf_datei: Path) -> bool:
    browser = browser_finden()
    if not browser:
        print("⚠ Kein Chrome/Chromium/Edge gefunden – PDF übersprungen (Pfad über Umgebungsvariable CHROME setzbar).")
        return False
    with tempfile.TemporaryDirectory() as profil:
        cmd = [browser, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
               "--no-pdf-header-footer", "--print-to-pdf-no-header", "--run-all-compositor-stages-before-draw",
               "--virtual-time-budget=15000", f"--user-data-dir={profil}",
               f"--print-to-pdf={pdf_datei}", html_datei.resolve().as_uri()]
        try:
            subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
        except (OSError, subprocess.TimeoutExpired) as ex:
            print(f"⚠ PDF fehlgeschlagen: {ex}")
            return False
    return pdf_datei.exists() and pdf_datei.stat().st_size > 1000


# ════════════════════════════════════════════════════════════════════

def main():
    ap = argparse.ArgumentParser(description=f"{ZEITUNG_NAME} – persönliche Tageszeitung aus RSS")
    ap.add_argument("--ausgabe", default=str(BASIS / "ausgaben"), help="Ordner für die Ausgabe")
    ap.add_argument("--pdf", action="store_true", help="zusätzlich PDF-Zeitung erzeugen")
    ap.add_argument("--oeffnen", action="store_true", help="danach öffnen (PDF, sonst Webseite)")
    ap.add_argument("--demo", action="store_true", help="Platzhalter statt echter Feeds")
    args = ap.parse_args()

    global WETTER, SOLAR_MONAT
    wcache = BASIS / "wetter_cache.json"
    try:
        WETTER = wetter_demo() if args.demo else wetter_holen()
        if args.demo:
            SOLAR_MONAT = solar_demo()
        elif WETTER:
            wcache.write_text(json.dumps(WETTER, default=str), "utf-8")
    except Exception as ex:
        print(f"  Wetter nicht verfügbar: {type(ex).__name__} – nehme die letzte Vorhersage")
        try:
            alt = json.loads(wcache.read_text("utf-8"))
            for w in alt:
                w["datum"] = dt.date.fromisoformat(w["datum"])
            WETTER = [w for w in alt if w["datum"] >= dt.date.today()]
        except Exception:
            WETTER = []
    b = solar_bilanz()
    if b:
        print(f"  Balkonkraftwerk {b['monat']}: bisher {b['bisher']:.1f} kWh (1.–{b['bis_tag']}.), heute erwartet {b['heute']:.1f} kWh, "
              f"Summe {b['summe']:.1f} kWh ≈ {b['euro']:.2f} €")
    muell_demo() if args.demo else muell_holen()
    termine_demo() if args.demo else termine_holen()
    if not args.demo:
        creami_fotos_holen()
        druck3d_fotos_holen()
    if neo2:
        neo2.demo() if args.demo else neo2.holen(BASIS / "neo2_preise.json")
    if args.demo:
        ausgabe, fehler = demo_sammeln()
    else:
        youtube_feeds_ergaenzen()
        ausgabe, fehler = zeitung_sammeln()
        alle_feeds = sum(len(r["feeds"]) for r in RESSORTS)
        if len(fehler) > alle_feeds * 0.4:
            print(f"✖ {len(fehler)} von {alle_feeds} Quellen nicht erreichbar (z. B. vorübergehende Sperre) – "
                  "Ausgabe wird NICHT veröffentlicht, die letzte vollständige bleibt online.", *fehler[:5], sep="\n   ")
            return 1
        anreichern(ausgabe)
        bilder_pruefen(ausgabe)
        artikel_schreiben(ausgabe)
        maschinell_uebersetzen(ausgabe)
    for i, (r, l) in enumerate(ausgabe):
        if r["id"] in ("balkon", "solar"):
            l2, raus = ecotracker_filtern(l)
            ausgabe[i] = (r, l2)
            if raus:
                print(f"  {r['titel']}: {raus} Angebot(e) ohne EcoTracker-Unterstützung ausgeblendet")
    if not args.demo:
        deals = next((l for r, l in ausgabe if r["id"] == "balkon"), [])
        print(f"  Angebote durchgerechnet: {len(angebote_durchrechnen(deals))} von {len(deals)}")

    ordner = Path(args.ausgabe)
    ordner.mkdir(parents=True, exist_ok=True)
    tag = dt.date.today().isoformat()
    if neo2 and not args.demo:     # Sicherung des Preisverlaufs, falls der Zwischenspeicher verloren geht
        shutil.copyfile(BASIS / "neo2_preise.json", ordner / "neo2_preise.json")

    pdf_ok = False
    alle_m = [a for _, l in ausgabe for a in l]
    mit_artikel = sum(1 for a in alle_m if len((a.get("ki") or {}).get("text") or "") >= 250 and (a.get("ki") or {}).get("vorspann"))
    if args.pdf and not args.demo and mit_artikel < len(alle_m) * 0.5:
        print(f"  PDF-Zeitung ausgelassen: nur {mit_artikel} von {len(alle_m)} Meldungen haben eine Kurzfassung "
              "(dafür Claude-Zugang als Secret hinterlegen)")
        args.pdf = False
    if args.pdf:
        if not args.demo:
            bild_einbetten(ausgabe)
        druck = ordner / f"druck_{tag}.html"
        druck.write_text(druck_bauen(ausgabe, demo=args.demo), "utf-8")
        pdf_tag = ordner / f"zeitung_{tag}.pdf"
        pdf_ok = pdf_drucken(druck, pdf_tag)
        druck.unlink(missing_ok=True) if pdf_ok else None
        if pdf_ok:
            shutil.copyfile(pdf_tag, ordner / "zeitung.pdf")   # immer die neueste
            print(f"✔ PDF-Zeitung -> {pdf_tag}")
            seiten = seiten_bilder(pdf_tag, ordner)
            if seiten:
                (ordner / "lesen.html").write_text(
                    lesen_bauen(seiten, "zeitung.pdf", f"{ZEITUNG_NAME}_{tag}.pdf"), "utf-8")
                print(f"✔ Blätter-Leser -> {ordner / 'lesen.html'} ({len(seiten)} Seiten)")

    leser_ok = (ordner / "lesen.html").exists() and pdf_ok
    seite = html_bauen(ausgabe, fehler, demo=args.demo, pdf_name="zeitung.pdf" if pdf_ok else "",
                       leser=leser_ok, download_name=f"{ZEITUNG_NAME}_{tag}.pdf")
    datei = ordner / f"zeitung_{tag}.html"
    datei.write_text(seite, "utf-8")
    (ordner / "index.html").write_text(seite, "utf-8")   # immer die neueste Ausgabe

    print(f"✔ {sum(len(l) for _, l in ausgabe)} Meldungen -> {datei}")
    for r, liste in ausgabe:   # kurze Inhaltsübersicht
        fotos = sum(1 for a in liste if a["bild"])
        print(f"\n■ {r['titel']} ({len(liste)} Meldungen, {fotos} mit Foto)")
        for a in liste[:9 if lifestyle and r["id"] in lifestyle.WISSEN else 3]:
            print(f"   {'NEU ' if a.get('neu') else ''}{schlagzeile(a)}  [{a.get('quelle', '')}]")
    if fehler:
        print(f"⚠ {len(fehler)} Feed(s) nicht erreichbar:", *fehler, sep="\n   ")
    if args.oeffnen:
        webbrowser.open((ordner / "zeitung.pdf" if pdf_ok else datei).resolve().as_uri())


if __name__ == "__main__":
    sys.exit(main())
