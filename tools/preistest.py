import re,urllib.request,urllib.robotparser
UA="Mozilla/5.0 (compatible; MorgenKnaller/1.1; private Zeitung)"
def g(u):
    with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA,"Accept-Language":"de"}),timeout=25) as r: return r.read().decode("utf-8","replace")
B="https://preisvergleich.heise.de/"
t=g(B+"dji-neo-2-a3652700.html")
rb=g(B+"robots.txt"); print("ROBOTS",rb[:2500].replace("\n"," | "))
for m in re.finditer(r'(?i)preisentwicklung|pricehistory|price-history|price_history',t): print("PH",m.start(),re.sub(r"\s+"," ",t[max(0,m.start()-250):m.start()+250]))
o=re.split(r'<div class="offer offer--',t)
print("ANZAHL",len(o)-1)
def kurz(x):
    x=re.sub(r'onclick="[^"]*"|<svg.*?</svg>|<img[^>]*payments[^>]*>|/redir/[\w-]+|class="offer__payment[^"]*"','',x,flags=re.S); return re.sub(r"\s+"," ",x)
for i in (1,2,3): print("OFFER",i,kurz(o[i])[:6000])
for x in o[1:]:
    print("ZEILE",re.findall(r'gh_price">([^<]*)',x)[:1],re.findall(r'data-merchant-name="([^"]*)',x)[:1],re.findall(r'flags/(\w+)',x)[:1],x[:14],re.sub(r"\s+"," ",re.sub("<[^>]+>"," ","".join(re.findall(r'offer__delivery.*?offer__details',x,re.S)[:1])))[:260],"| DET",re.sub(r"\s+"," ",re.sub("<[^>]+>"," ","".join(re.findall(r'(offer__details.*?)offer__disclaimer',x,re.S)[:1])))[:160])
