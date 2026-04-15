import sys, os
from storage import init_db, ya_existe, guardar
from scorer import score_startup
from reporter import generar_reporte
from scrapers.latamlist import scrape as s1
from scrapers.betalist import scrape as s2
from scrapers.product_hunt import scrape as s3
from scrapers.whatlaunched import scrape as s4

def run_pipeline():
    print("LATIN LEAP - DEALFLOW ENGINE")
    init_db()
    print("PASO 1: INGESTA")
    raw = s1() + s2() + s3() + s4()
    print("Total bruto: "+str(len(raw)))
    print("PASO 2: NORMALIZACION")
    norm = []
    for s in raw:
        s["nombre"] = s.get("nombre","").strip()
        s["descripcion"] = s.get("descripcion","").strip()
        s["url"] = s.get("url","").strip()
        if s["nombre"] and s["url"]:
            norm.append(s)
    print("Normalizadas: "+str(len(norm)))
    print("PASO 3: DEDUPLICACION")
    nuevas = [s for s in norm if not ya_existe(s["url"])]
    print("Nuevas: "+str(len(nuevas)))
    print("PASO 4: SCORING")
    for item in nuevas:
        score, memo = score_startup(item)
        item["score"] = score
        item["memo"] = memo
        guardar(item)
        print("  "+item["nombre"][:40]+" Score: "+str(score)+"/10")
    print("PASO 5: ENTREGA")
    ordenadas = sorted(nuevas, key=lambda x: x["score"], reverse=True)
    reporte = generar_reporte(ordenadas)
    if reporte:
        os.system("open "+reporte)
    print("COMPLETADO - "+str(len(nuevas))+" leads procesados")

if __name__ == "__main__":
    if "--scheduler" in sys.argv:
        from apscheduler.schedulers.blocking import BlockingScheduler
        sc = BlockingScheduler()
        sc.add_job(run_pipeline, "cron", hour=7, minute=0)
        print("Scheduler activo - corre a las 7am")
        sc.start()
    else:
        run_pipeline()