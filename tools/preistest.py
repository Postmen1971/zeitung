import re,urllib.request
UA="Mozilla/5.0 (compatible; MorgenKnaller/1.1; private Zeitung)"
def g(u):
    with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA,"Accept-Language":"de"}),timeout=25) as r: return r.read().decode("utf-8","replace")
t=g("https://preisvergleich.heise.de/dji-neo-2-a3652700.html")
o=re.split(r'<div\s+class="offer\s+offer--',t); print("ANZAHL",len(o)-1)
def kurz(x):
    x=re.sub(r'onclick="[^"]*"|<svg.*?</svg>|<img[^>]*payments[^>]*>|/redir/[\w-]+','',x,flags=re.S); return re.sub(r"\s+"," ",x)
print("OFFER",kurz(o[1])[:7000])
for x in o[1:]: print("ZEILE",re.sub(r"\s+"," ",x[:14]),re.findall(r'flags/(\w+)',x)[:1],re.findall(r'data-merchant-name="([^"]*)',x)[:1],re.sub(r"\s+"," ",re.sub("<[^>]+>"," ",kurz(x[x.find(">"):])))[:520])
