import requests

def scrape():
    print("[YC Companies] Scraping API publica...")
    startups = []
    try:
        page = 1
        while True:
            url = "https://api.ycombinator.com/v0.1/companies?page="+str(page)+"&per_page=100&regions=Latin+America"
            headers = {"User-Agent": "Mozilla/5.0"}
            r = requests.get(url, headers=headers, timeout=15)
            data = r.json()
            companies = data.get("companies", [])
            if not companies:
                break
            for c in companies:
                regions = c.get("regions", [])
                status = c.get("status", "")
                if "Latin America" in regions and status == "Active":
                    brazil_check = any("Brazil" in loc for loc in c.get("locations", []))
                    usa_check = any("USA" in loc or "United States" in loc for loc in c.get("locations", []))
                    if brazil_check or usa_check:
                        continue
                    pais = c.get("locations", [""])[0].split(",")[-1].strip() if c.get("locations") else "LATAM"
                    batch = c.get("batch","")
                    desc_con_batch = c.get("oneLiner","") + (" [YC "+batch+"]" if batch else "")
                    startups.append({
                        "nombre": c.get("name",""),
                        "descripcion": desc_con_batch,
                        "pais": pais,
                        "industria": ", ".join(c.get("industries",[])),
                        "url": c.get("website","") or c.get("url",""),
                        "fuente": "YC Companies"
                    })
            page += 1
            if page > 10:
                break
    except Exception as e:
        print("[YC Companies] Error: "+str(e))
    print("[YC Companies] "+str(len(startups))+" encontradas")
    return startups