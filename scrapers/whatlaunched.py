import requests
from bs4 import BeautifulSoup

INDUSTRY_MAP = {
    160: "AI/ML", 158: "FinTech", 155: "EdTech", 167: "HealthTech",
    3: "Data Analytics", 5: "Cybersecurity", 161: "IoT", 153: "E-commerce",
    2: "AgTech", 156: "Energy", 166: "HR Tech", 164: "Manufacturing",
    4: "Automation", 162: "Science", 157: "Media", 170: "IT Services",
    154: "Construction", 159: "GovTech", 168: "Security"
}

PAISES_LATAM = ["mexico","méxico","colombia","argentina","chile","peru","perú",
    "ecuador","uruguay","bolivia","paraguay","venezuela","costa rica",
    "guatemala","honduras","el salvador","nicaragua","panama","panamá",
    "república dominicana","dominicana"]

BRASIL = ["brasil","brazil","brasileira","brasileño"]

def scrape():
    print("[StartupsLatam] Scraping API...")
    startups = []
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        page = 1
        while len(startups) < 60:
            url = f"https://startupslatam.com/wp-json/wp/v2/startup?per_page=20&page={page}&_fields=title,link,content,industry"
            r = requests.get(url, headers=headers, timeout=15)
            if r.status_code != 200:
                break
            data = r.json()
            if not data:
                break
            for c in data:
                try:
                    nombre = c["title"]["rendered"]
                    soup = BeautifulSoup(c["content"]["rendered"], "html.parser")
                    desc = soup.get_text(" ", strip=True)[:200]
                    url_s = c["link"]
                    industria_ids = c.get("industry", [])
                    industria = INDUSTRY_MAP.get(industria_ids[0], "Tech") if industria_ids else "Tech"
                    texto = desc.lower()
                    es_brasil = any(b in texto for b in BRASIL)
                    if es_brasil:
                        continue
                    pais = ""
                    for p in PAISES_LATAM:
                        if p in texto:
                            pais = p.title()
                            break
                    # Filtrar si el nombre parece persona o tiene caracteres raros
                    if len(nombre) < 3 or len(nombre) > 60 or nombre.isupper() and len(nombre) > 15:
                        continue
                    startups.append({
                        "nombre": nombre,
                        "descripcion": desc,
                        "pais": pais,
                        "industria": industria,
                        "url": url_s,
                        "fuente": "StartupsLatam"
                    })
                except:
                    continue
            page += 1
    except Exception as e:
        print("[StartupsLatam] Error: "+str(e))
    print("[StartupsLatam] "+str(len(startups))+" encontradas")
    return startups