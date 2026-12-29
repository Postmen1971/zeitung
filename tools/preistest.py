import re,json,urllib.request,urllib.parse,urllib.robotparser
UA="Mozilla/5.0 (compatible; MorgenKnaller/1.1; private Zeitung)"
U=["https://preisvergleich.heise.de/dji-neo-2-a3652700.html","https://smartphones24.org/preisvergleich/dji-neo-2","https://geizhals.de/dji-neo-2-a3652700.html"]
def g(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA,"Accept-Language":"de"}),timeout=25) as r: return r.status,r.read().decode("utf-8","replace")
    except Exception as x: return repr(x)[:150],""
for u in U:
    h=urllib.parse.urlsplit(u); s,rb=g(f"{h.scheme}://{h.netloc}/robots.txt")
    rp=urllib.robotparser.RobotFileParser(); rp.parse(rb.splitlines())
    ok=rp.can_fetch("MorgenKnaller",u) if rb else None
    print("=====",u,"robots",s,"erlaubt",ok); 
    if ok is False: continue
    s,t=g(u); print("STATUS",s,len(t))
    if not t: continue
    for j in re.findall(r'<script[^>]*ld\+json[^>]*>(.*?)</script>',t,re.S): print("LD",j.strip()[:3500])
    for m in list(re.finditer(r'Galaxus|Coolblue|coolblue',t))[:6]: print("CTX",m.start(),re.sub(r"\s+"," ",t[max(0,m.start()-900):m.start()+900]));print("--")
    for m in list(re.finditer(r'169[.,]99',t))[:3]: print("HIST",re.sub(r"\s+"," ",t[max(0,m.start()-500):m.start()+500]));print("--")
