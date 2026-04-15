import requests
from bs4 import BeautifulSoup

URLS = [
    "https://betalist.com/browse/other/startups",
    "https://betalist.com/browse/ai/ai-tools",
    "https://betalist.com/browse/productivity/saas",
]

LATAM_KEYS = ["mexico","méxico","colombia","argentina","chile","peru","latam","latin america","latinoamerica","centroamerica"]

def scrape():
    print("[BetaList] Scraping...")
    startups = []
    seen = set()
    headers = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"}
    try:
        for url in URLS:
            r = requests.get(url, headers=headers, timeout=10)
            soup = BeautifulSoup(r.text, "html.parser")
            rows = soup.find_all(class_="startup-row")
            for row in rows:
                try:
                    link = row.find("a", href=True)
                    u = link["href"] if link else ""
                    if not u.startswith("http"):
                        u = "https://betalist.com" + u
                    nombre_tag = row.find("span", class_=lambda x: x and "font-medium" in x)
                    desc_tag = row.find("span", class_=lambda x: x and "text-gray-500" in x)
                    n = nombre_tag.get_text(strip=True) if nombre_tag else ""
                    d = desc_tag.get_text(strip=True) if desc_tag else ""
                    texto = (n+" "+d).lower()
                    tiene_latam = any(k in texto for k in LATAM_KEYS)
                    if n and n not in seen and len(n) > 2 and tiene_latam:
                        seen.add(n)
                        startups.append({"nombre":n,"descripcion":d,"pais":"","industria":"","url":u,"fuente":"BetaList"})
                except:
                    continue
    except Exception as e:
        print("[BetaList] Error: "+str(e))
    print("[BetaList] "+str(len(startups))+" encontradas")
    return startups