import urllib.request, re
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36 MorgenKnaller/1.1"}
KAND = ["https://www.formel1.de/rss/news/feed.xml", "https://www.formel1.de/rss.xml", "https://www.formel1.de/rss",
        "https://www.motorsport-total.com/rss/formel1.xml", "https://www.motorsport-total.com/rss/f1.xml", "https://www.motorsport-total.com/f1/rss.xml",
        "https://www.f1-gate.com/feed/", "https://www.f1-gate.com/rss/", "https://www.f1-gate.com/rss.xml",
        "https://www.sportschau.de/motorsport/formel1/index~rss2.xml", "https://www.sportschau.de/motorsport/index~rss2.xml",
        "https://www.auto-motor-und-sport.de/rss/formel-1/", "https://www.n-tv.de/sport/formel1/rss", "https://www.spox.com/pub/rss/sport-formel1.xml",
        "https://www.kicker.de/formel-1/rss", "https://newsfeed.kicker.de/news/formel-1", "https://www.sport1.de/rss/motorsport/formel1"]
for u in KAND:
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=15) as r:
            t = r.read().decode("utf-8", "replace")
        n = len(re.findall(r"<item[ >]|<entry[ >]", t))
        titel = re.findall(r"<title>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</title>", t)[1:3]
        print("OK ", u, n, titel)
    except Exception as e:
        print("XX ", u, type(e).__name__, getattr(e, "code", ""))
