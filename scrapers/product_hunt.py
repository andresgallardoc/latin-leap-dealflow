import requests
from bs4 import BeautifulSoup

LATAM = ["mexico","méxico","colombia","argentina","chile","peru","perú","ecuador","uruguay","bolivia","latam","latin america","latinoamerica","america latina","mx","co ","ar ","cl ","pe "]

def scrape():
    print("[ProductHunt] Scraping...")
    startups = []
    try:
        headers = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}
        r = requests.get("https://www.producthunt.com/topics/latin-america", headers=headers, timeout=15)
        soup = BeautifulSoup(r.text, "html.parser")
        scripts = soup.find_all("script", type="application/json")
        for script in scripts:
            try:
                data = script.string
                if data and "name" in data and "tagline" in data:
                    import json
                    obj = json.loads(data)
                    posts = []
                    if isinstance(obj, dict):
                        for key in obj:
                            if isinstance(obj[key], list):
                                posts = obj[key]
                                break
                    for post in posts[:30]:
                        if isinstance(post, dict) and post.get("name"):
                            startups.append({
                                "nombre": post.get("name",""),
                                "descripcion": post.get("tagline",""),
                                "pais": "",
                                "industria": "",
                                "url": "https://producthunt.com/posts/"+post.get("slug",""),
                                "fuente": "ProductHunt"
                            })
            except:
                continue
        if not startups:
            for item in soup.find_all(["h2","h3"])[:40]:
                n = item.get_text(strip=True)
                p = item.find_parent()
                d = ""
                u = ""
                if p:
                    desc = p.find("p")
                    link = p.find("a", href=True)
                    d = desc.get_text(strip=True) if desc else ""
                    u = link["href"] if link else ""
                if u and not u.startswith("http"):
                    u = "https://www.producthunt.com" + u
                texto = (n+" "+d).lower()
                if n and len(n) > 2 and len(n) < 80 and any(k in texto for k in LATAM):
                    startups.append({"nombre":n,"descripcion":d,"pais":"","industria":"","url":u,"fuente":"ProductHunt"})
    except Exception as e:
        print("[ProductHunt] Error: "+str(e))
    print("[ProductHunt] "+str(len(startups))+" encontradas")
    return startups