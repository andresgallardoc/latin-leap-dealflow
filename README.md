# Latin Leap Dealflow Engine

Pipeline automatizado para incrementar el dealflow de Latin Leap VC en startups early-stage LATAM.

## Qué hace

Corre diariamente de forma automática y:

1. **Ingesta** startups de 3 fuentes públicas: YC Companies API, BetaList y StartupsLatam
2. **Normaliza** y deduplica contra corridas anteriores (SQLite)
3. **Puntúa** cada startup con scoring rule-based contra la tesis del fondo
4. **Genera** un reporte HTML con leads clasificados por prioridad

## Stack

- Python 3.9+ — lenguaje base
- requests + BeautifulSoup — scraping HTML público sin auth
- APScheduler — scheduler diario automático
- SQLite — deduplicación local sin servidor
- HTML report — output visual, sin dependencias externas

Cero APIs de pago. Cero API keys. Cero costo operativo.

## Instalación

git clone https://github.com/andresgallardoc/latin-leap-dealflow.git
cd latin-leap-dealflow
pip install -r requirements.txt

## Uso

Correr una vez:
python3 main.py

Modo scheduler diario a las 7am:
python3 main.py --scheduler

## Fuentes

- YC Companies API: startups LATAM activas respaldadas por Y Combinator
- BetaList: startups en beta con mención explícita de LATAM
- StartupsLatam: directorio de startups hispanohablantes via WordPress API

## Scoring 0-10

- Geografia LATAM: +2
- Sector tech: +2
- Señales de traccion: +2
- URL valida: +1
- Aceleradora conocida / YC: +2
- Descripcion completa: +1
- Red flag sector: -3
- Sin descripcion: -3
- Brasil o fuera de region: -3 a -5

## Output

El reporte HTML se genera en output/ y se abre automaticamente en el browser al terminar cada corrida.

## Contexto

Construido como reto tecnico para Latin Leap VC, fondo USD 20M enfocado en pre-seed y seed en LATAM hispanohablante.
