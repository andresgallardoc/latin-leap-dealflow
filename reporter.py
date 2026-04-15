from datetime import datetime

def generar_reporte(startups):
    if not startups:
        print("[Reporter] No hay startups.")
        return None
    fecha = datetime.now().strftime("%Y-%m-%d_%H-%M")
    filename = "output/reporte_"+fecha+".html"
    altas     = [s for s in startups if s["score"] >= 7]
    watchlist = [s for s in startups if 4 <= s["score"] < 7]
    bajas     = [s for s in startups if s["score"] < 4]

    def detectar_etapa(s):
        texto = (s.get("descripcion","")+" "+s.get("nombre","")).lower()
        if any(k in texto for k in ["pre-seed","preseed","pre seed"]):
            return "Pre-Seed"
        if any(k in texto for k in ["seed round","ronda seed","seed stage","seed funding"]):
            return "Seed"
        if any(k in texto for k in ["series a","serie a"]):
            return "Serie A"
        if any(k in texto for k in ["raising","levantando","buscamos inversión","ronda de inversión"]):
            return "Buscando"
        if s.get("fuente") == "YC Companies":
            return "Seed/Pre-A"
        return "N/A"

    def fila(s, color):
        desc = s.get("descripcion","")[:100]
        memo = s.get("memo","")
        partes = memo.split(". ")
        desglose = partes[1] if len(partes) > 1 else ""
        etapa = detectar_etapa(s)
        ec = "#27AE60" if "Seed" in etapa or "Buscando" in etapa else "#888888"
        return ("<tr style='background:"+color+"'>"
            "<td><b>"+s["nombre"]+"</b></td>"
            "<td>"+s.get("pais","—")+"</td>"
            "<td style='font-size:11px'>"+desc+"</td>"
            "<td>"+s["fuente"]+"</td>"
            "<td style='color:"+ec+";font-weight:bold;text-align:center'>"+etapa+"</td>"
            "<td style='font-weight:bold;text-align:center'>"+str(s["score"])+"/10</td>"
            "<td style='font-size:11px;color:#555'>"+desglose+"</td>"
            "<td><a href='"+s["url"]+"' target='_blank'>Ver</a></td>"
            "</tr>")

    HEADERS = "<tr style='background:#1E1E1E;color:white'><th>Nombre</th><th>País</th><th>Descripción</th><th>Fuente</th><th>Etapa</th><th>Score</th><th>Criterios</th><th>Link</th></tr>"

    def tabla(lista, color, titulo):
        if not lista:
            return ""
        filas = "".join(fila(s, color) for s in lista)
        return "<h2>"+titulo+" ("+str(len(lista))+")</h2><table border='1' style='width:100%;font-size:12px;border-collapse:collapse'>"+HEADERS+filas+"</table>"

    html = ("<!DOCTYPE html><html><head><meta charset='UTF-8'>"
        "<title>Latin Leap Dealflow</title>"
        "<style>body{font-family:Arial,sans-serif;padding:20px;background:#f9f9f9}"
        "h1{color:#1E1E1E}.stat{display:inline-block;background:#1E1E1E;color:#C8F135;"
        "padding:10px 20px;margin:5px;border-radius:8px;text-align:center}</style></head><body>"
        "<h1>Latin Leap — Dealflow Report</h1>"
        "<p style='color:#666'>Generado: "+datetime.now().strftime("%d/%m/%Y %H:%M")+" · Pipeline automatizado</p>"
        "<div>"
        "<div class='stat'><b>"+str(len(altas))+"</b><br>Alta prioridad</div>"
        "<div class='stat'><b>"+str(len(watchlist))+"</b><br>Watchlist</div>"
        "<div class='stat'><b>"+str(len(bajas))+"</b><br>Descartadas</div>"
        "<div class='stat'><b>"+str(len(startups))+"</b><br>Total</div>"
        "</div>"
        +tabla(altas,     "#d4edda", "Alta Prioridad 7-10")
        +tabla(watchlist, "#fff3cd", "Watchlist 4-6")
        +tabla(bajas,     "#f8d7da", "Descartadas 0-3")
        +"</body></html>")

    with open(filename, "w", encoding="utf-8") as f:
        f.write(html)
    print("[Reporter] Reporte generado: "+filename)
    return filename