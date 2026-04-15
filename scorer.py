PAISES_LATAM = ["mexico","méxico","colombia","argentina","chile","peru","perú",
    "ecuador","uruguay","bolivia","paraguay","venezuela","costa rica",
    "guatemala","honduras","el salvador","nicaragua","panama","panamá",
    "república dominicana","dominicana","latinoamérica","latinoamerica","latam"]

KEYWORDS_TECH = ["saas","fintech","software","marketplace","ai","ia","tech",
    "healthtech","edtech","legaltech","proptech","app","platform","plataforma",
    "digital","api","cloud","data","startup","solución","solucion","herramienta",
    "automatización","automatizacion","inteligencia artificial","sistema","aplicación"]

KEYWORDS_TRACCION = ["mrr","arr","usuarios","clientes","revenue","ingresos",
    "lanzamos","crecimiento","traction","growth","ventas","customers","users",
    "launched","growing","empresas","pymes","negocios","facturación","facturacion",
    "transacciones","operaciones","contratos","partners","alianzas","expansión"]

ACELERADORAS = ["y combinator","yc","500 latam","nxtp","platzi",
    "parallel18","endeavor","startupbootcamp","techstars","startup chile",
    "rockstart","wayra","seedstars"]

RED_FLAGS_SECTOR = ["real estate","construcción","construccion","retail",
    "restaurante","restaurant","hardware","dropshipping","importación"]

def score_startup(s):
    texto = (s.get("nombre","")+" "+s.get("descripcion","")+" "+s.get("industria","")).lower()
    pais = s.get("pais","").lower()
    score = 0
    razones = []

    if any(p in pais or p in texto for p in PAISES_LATAM):
        score += 2
        razones.append("LATAM")

    if any(k in texto for k in KEYWORDS_TECH):
        score += 2
        razones.append("tech")

    if any(k in texto for k in KEYWORDS_TRACCION):
        score += 2
        razones.append("traccion")

    if s.get("url","").startswith("http"):
        score += 1
        razones.append("url")

    if any(a in texto for a in ACELERADORAS):
        score += 2
        razones.append("aceleradora_YC")
    elif s.get("fuente","") == "YC Companies":
        score += 2
        razones.append("aceleradora_YC")

    if len(s.get("descripcion","")) > 150:
        score += 1
        razones.append("desc_completa")

    if any(r in texto for r in RED_FLAGS_SECTOR):
        score -= 3
        razones.append("red_flag")

    if not s.get("descripcion") or len(s.get("descripcion","")) < 10:
        score -= 3
        razones.append("sin_desc")

    if "brasil" in pais or "brazil" in pais:
        score -= 3
        razones.append("brasil")

    if pais.strip().lower() in ["usa","united states","us","estados unidos"]:
        score -= 5
        razones.append("usa")

    score = max(0, min(10, score))
    desglose = " | ".join(razones)

    if score >= 7:
        memo = "Alta prioridad. "+desglose+". Score: "+str(score)+"/10"
    elif score >= 4:
        memo = "Watchlist. "+desglose+". Score: "+str(score)+"/10"
    else:
        memo = "Descartado. "+desglose+". Score: "+str(score)+"/10"

    return score, memo