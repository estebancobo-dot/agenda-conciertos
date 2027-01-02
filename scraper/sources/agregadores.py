"""Agregadores generales: La Ganzúa, Conciertos por Madrid, Madrid en Vivo, Songkick, Rock and Blog,
Ticketle, Bandsintown, blog de Ticketmaster y Radar Joven."""
from __future__ import annotations

import json
import re
from datetime import date
from urllib.parse import urljoin

from ..fetch import RobotsBlocked
from ..normalize import MESES, MESES_ES, MONTHS_EN, clean, parse_fecha_texto, parse_hora
from .base import Ctx, jsonld_events, ld_to_raw, make, months_in_window, soup_of, text

# ------------------------------------------------------------------ La Ganzúa
LAGANZUA = "https://www.laganzua.net/conciertos/madrid/{mes}-{y}"


def laganzua_parse(html: str, page_url: str, today: date) -> list:
    out = []
    for ev in jsonld_events(soup_of(html)):
        m = re.search(r"concierto de (.+?)\.?\s*$", ev.get("description") or "")
        estilo = clean(m.group(1)) if m else None
        r = ld_to_raw(ev, today, page_url, estilo=estilo)
        if r:
            if norm_sala_vacia(r.sala):
                r.sala = ""
            out.append(r)
    return out


def norm_sala_vacia(s: str) -> bool:
    return bool(re.search(r"(?i)por confirmar|sin confirmar|^tba$|^por determinar", s or ""))


LAGANZUA_ANIO = "https://www.laganzua.net/conciertos/madrid/{y}"


def laganzua(ctx: Ctx):
    """Una página por mes, pero solo del año en curso: "enero-2027" enseñaba enero de 2026 (vacío), así que en
    diciembre de 2026 la agenda se iba quedando sin conciertos. Los años siguientes, la página del año (de 20 en
    20 y por fecha)."""
    bases = [LAGANZUA.format(mes=MESES_ES[m - 1], y=y) for y, m in months_in_window(ctx.today, ctx.horizon)
             if y == ctx.today.year]
    bases += [LAGANZUA_ANIO.format(y=y) for y in range(ctx.today.year + 1, ctx.horizon.year + 1)]
    for base in bases:
        seen = set()
        for page in range(1, 120):
            url = base if page == 1 else f"{base}/pagina-{page}"
            try:
                html = ctx.get(url)
            except Exception as e:  # noqa: BLE001
                if "404" in str(e):
                    break
                raise
            evs = laganzua_parse(html, url, ctx.today)
            keys = {(e.url, e.fecha, e.hora) for e in evs}
            if not evs or keys <= seen:
                break
            seen |= keys
            yield from evs
            if min(e.fecha for e in evs) > ctx.horizon:
                break


# ------------------------------------------------------------------ Conciertos por Madrid
CPM = "https://conciertospormadrid.com/conciertos-madrid-{mes}/"


def cpm_parse(html: str, page_url: str, today: date) -> list:
    s = soup_of(html)
    out = []
    for li in s.find_all("li"):
        st = li.find("strong")
        a = li.find("a", href=re.compile(r"/conciertos/"))
        if not st or not a or not re.match(r"\d{1,2} \w{3} \d{4}$", text(st)):
            continue
        fecha = parse_fecha_texto(text(st), today)
        if not fecha:
            continue
        nombre = text(a)
        # "<strong>fecha</strong> · <a>ARTISTA</a> · Sala · <a>COMPRAR</a>"; en el bloque por salas la sala
        # es el <h4> anterior
        partes = [clean(p) for p in li.get_text("|", strip=True).split("|")]
        sala = ""
        for p in partes:
            p = p.strip("· ").strip()
            if p and p not in (text(st), nombre) and "COMPRAR" not in p.upper():
                sala = p
                break
        if not sala:
            h4 = li.find_previous("h4")
            sala = text(h4) if h4 else ""
        ciudad = None
        mc = re.match(r"(.*)\(([^)]+)\)\s*$", sala)
        if mc:
            sala, ciudad = clean(mc.group(1)), clean(mc.group(2))
        if re.search(r"(?i)^otro|exterior", sala):
            sala = ""
        out.append(make(fecha, nombre, a["href"], sala=sala, ciudad=ciudad or "Madrid"))
    return out


def cpm_tarjetas(html: str, page_url: str, today: date) -> list:
    """Las tarjetas de la misma página ("ROYAL BLOOD · 09 MAR 2027 · LA RIVIERA"): enlace con artista, fecha y sala."""
    out = []
    for f in soup_of(html).select("a[href*='/conciertos/'] [class$=-fecha]"):
        a = f.find_parent("a")
        nombre, sala = text(a.select_one("[class$=-artista]")), text(a.select_one("[class$=-sala]"))
        fecha = parse_fecha_texto(text(f), today) if re.match(r"\d{1,2} \w{3} \d{4}$", text(f)) else None
        if not fecha or not nombre:
            continue
        if re.search(r"(?i)^otro|exterior", sala):
            sala = ""
        out.append(make(fecha, nombre, a["href"], sala=sala, ciudad="Madrid"))
    return out


def conciertospormadrid(ctx: Ctx):
    """Una página por mes. La dirección sale del menú de la propia web: no todas siguen el mismo patrón (marzo está en
    /conciertos-en-madrid-marzo/; la otra dirección existe, pero sin la lista del mes)."""
    vistos, menu = set(), {}
    for y, m in months_in_window(ctx.today, ctx.horizon):
        mes = MESES_ES[m - 1]
        url = menu.get(mes) or CPM.format(mes=mes)
        html = ctx.get(url)
        if not menu:
            menu = {k: u for u, k in re.findall(
                r'href="(https://conciertospormadrid\.com/conciertos-(?:en-)?madrid-([a-z]+)/)"', html) if k in MESES_ES}
            if menu.get(mes, url) != url:
                url = menu[mes]
                html = ctx.get(url)
        lista = [e for e in cpm_parse(html, url, ctx.today) if (e.fecha.year, e.fecha.month) == (y, m)]
        if not lista and (y * 12 + m) - (ctx.today.year * 12 + ctx.today.month) <= 3:   # agosto sí puede venir vacío
            ctx.errors.append(f"{url}: sin lista del mes")
        for e in lista + cpm_tarjetas(html, url, ctx.today):
            k = (e.fecha, e.artista.lower())
            if k not in vistos and ctx.in_window(e.fecha):
                vistos.add(k)
                yield e


# ------------------------------------------------------------------ Madrid en Vivo
MEV_AJAX = "https://madridenvivo.com/wp-content/themes/base/codigo/includes/ajax/buscar-eventos-avanzado.php"
# Se consulta por estilo (así el estilo lo da la propia web). Primero los estilos en foco.
# Solo los estilos de conciertos. Se dejan fuera "Artes escénicas" (teatro, monólogos), "Musicales" y
# "Clubbing" (sesiones de DJ): no son conciertos (~10 % de sus actos). Su robots.txt pide 10 s entre
# peticiones (Crawl-delay) y cada página (10 actos) tarda ~9 s más: cada página que se ahorra son ~20 s.
MEV_ESTILOS = {"779": "Pop / Rock", "778": "Músicas negras", "774": "Flamenco Capital"}
MEV_EXCLUIDOS = {"Artes escénicas", "Musicales", "Clubbing"}
MEV_PRESUPUESTO_SEG = 2400


def mev_parse(html: str, page_url: str, today: date, estilo: str | None) -> list:
    s = soup_of(html)
    out = []
    for div in s.select(".info-evento"):
        h2 = div.find("h2")
        spans = div.select("div > span")
        if not h2 or len(spans) < 2:
            continue
        fecha = parse_fecha_texto(text(spans[-1]).split("|")[0], today)
        if not fecha:
            continue
        sala = text(spans[0].find("a")) or re.sub(r"^Sala\s+", "", text(spans[0]))
        a = h2.find_parent("a") or div.find("a", href=True)
        url = urljoin("https://madridenvivo.com/", a["href"]) if a else page_url
        ic = div.select_one(".img-container[style]")
        mi = re.search(r"url\('([^']+)'\)", ic["style"]) if ic else None
        out.append(make(fecha, text(h2), url, sala=sala, ciudad="Madrid", estilo=estilo,
                        imagen=mi.group(1) if mi else None))
    return out


# Eventos con varias fechas ("Todos los VIERNES del 06/11/2026 al 27/11/2026"): el buscador y la API solo dan la
# primera; en cuanto pasa, el resto desaparecía de la agenda. Su página lo dice: se lee una vez por semana.
MEV_RECURRENTES_SEG = 600
MEV_RECURRENTES_MAX = 8      # fechas por evento (las próximas): una residencia semanal no llena la agenda
MEV_RECURRENTES_DIAS = 7     # cada cuántos días se vuelve a mirar la página del evento
_DIAS_SEMANA = {"lunes": 0, "martes": 1, "miercoles": 2, "jueves": 3, "viernes": 4, "sabado": 5, "sabados": 5,
                "domingo": 6, "domingos": 6}


def mev_dias(texto: str, hoy: date, hasta_max: date) -> list[date] | None:
    """Las próximas fechas de "Todos los VIERNES del 06/11/2026 al 27/11/2026" ("Todos los JUEVES y VIERNES…",
    "Todos los días…"). None si el texto no tiene esa forma."""
    import unicodedata
    from datetime import timedelta
    t = "".join(c for c in unicodedata.normalize("NFD", texto.lower()) if unicodedata.category(c) != "Mn")
    m = re.search(r"todos los (.+?) del (\d{1,2})/(\d{1,2})/(\d{4}) al (\d{1,2})/(\d{1,2})/(\d{4})", t)
    if not m:
        return None
    try:
        ini = date(int(m.group(4)), int(m.group(3)), int(m.group(2)))
        fin = date(int(m.group(7)), int(m.group(6)), int(m.group(5)))
    except ValueError:
        return None
    nombres = re.findall(r"[a-z]+", m.group(1))
    dias = set(range(7)) if "dias" in nombres else {_DIAS_SEMANA[n] for n in nombres if n in _DIAS_SEMANA}
    if not dias:
        return None
    out, d = [], max(ini, hoy)
    while d <= min(fin, hasta_max) and len(out) < MEV_RECURRENTES_MAX:
        if d.weekday() in dias:
            out.append(d)
        d += timedelta(days=1)
    return out


def mev_ficha_fechas(html: str) -> dict:
    """De la página del evento: el texto de sus fechas (p.dias-evento) y la hora del pase ("Pase: 20:30h")."""
    s = soup_of(html)
    dias = text(s.select_one("p.dias-evento"))
    m = re.search(r"Pase:\s*(\d{1,2}:\d\d)", s.get_text(" ", strip=True))
    hora = m.group(1).zfill(5) if m and m.group(1) not in ("00:00", "0:00") else None
    return {"dias": dias, "hora": hora}


def mev_recurrentes(ctx: Ctx, leidos: list) -> list:
    """Los eventos que el buscador da con una fecha ya pasada son los de varias fechas que ya empezaron: se cambian
    por sus próximas fechas según su página. Si no se puede saber, se quedan como estaban (con la fecha pasada no
    salen en la agenda)."""
    import dataclasses
    import time
    from datetime import timedelta
    cache: dict = ctx.estado.setdefault("recurrentes", {})
    revisar = (ctx.today - timedelta(days=MEV_RECURRENTES_DIAS)).isoformat()
    t0, out, vistos = time.monotonic(), [], set()
    for e in leidos:
        if e.fecha >= ctx.today:
            out.append(e)
            continue
        vistos.add(e.url)
        c = cache.get(e.url)
        if not c or c.get("visto", "") < revisar:
            if time.monotonic() - t0 > MEV_RECURRENTES_SEG:
                out.append(e)
                continue
            try:
                c = dict(mev_ficha_fechas(ctx.get(e.url)), visto=ctx.today.isoformat())
            except Exception as ex:  # noqa: BLE001 - una página que falla no para las demás
                ctx.errors.append(f"{e.url}: {type(ex).__name__}")
                out.append(e)
                continue
            cache[e.url] = c
        fechas = mev_dias(c.get("dias") or "", ctx.today, ctx.horizon)
        if not fechas:
            out.append(e)
            continue
        for f in fechas:
            out.append(dataclasses.replace(
                e, fecha=f, hora=e.hora or c.get("hora"), invitados=list(e.invitados),
                nota=clean(f"{e.nota or ''} Evento con varias fechas en Madrid en Vivo: «{c['dias']}».")))
    for u in [u for u in cache if u not in vistos]:
        cache.pop(u)   # ya no sale en el buscador: terminó
    return out


MEV_API = "https://madridenvivo.com/wp-json/wp/v2"
MEV_API_PAGINAS = 12  # 100 eventos por página, los publicados más recientemente primero


def mev_datos_ficha(e, acf: dict) -> None:
    """Hora, precio y enlace de compra que la sala puso en la ficha del evento (campos de la API: hora_del_pase,
    precio_del_evento, entrada_libre, venta_de_entradas_url). El listado del buscador no los trae. Solo si la ficha
    es del mismo día que el evento."""
    f = str(acf.get("fecha_del_evento") or "")
    if len(f) == 8 and f != e.fecha.strftime("%Y%m%d"):
        return  # evento con varias fechas: la ficha puede ser de otra
    pases = [str(p.get("hora") or "").strip() for p in acf.get("hora_del_pase") or [] if isinstance(p, dict)]
    pases = [h for h in pases if re.fullmatch(r"\d{1,2}:\d{2}", h) and h not in ("00:00",)]
    if pases and not e.hora:
        e.hora = pases[0].zfill(5)
        if len(pases) > 1:
            e.nota = clean(f"{e.nota or ''} Varios pases: {', '.join(pases)}.")
    venta = str(acf.get("venta_de_entradas_url") or "").strip()
    if re.match(r"https?://", venta) and not e.entradas:
        e.entradas = venta[:500]
    if not e.precio:
        if acf.get("entrada_libre"):
            e.precio = "Entrada libre"
        elif re.search(r"\d", str(acf.get("precio_del_evento") or "")):
            e.precio = clean(str(acf["precio_del_evento"]))


def mev_estilos_api(ctx: Ctx, eventos: list) -> int:
    """Estilos, hora y precio de cada evento desde la API pública de WordPress de la web ("#Folk-Rock", "#Indie"…;
    hora_del_pase, precio_del_evento: mev_datos_ficha). El buscador
    solo da la categoría ("Pop / Rock", "Músicas negras"); la ficha del evento lleva además sus estilos. Se piden
    en bloques de 100 (con los 10 s entre peticiones que pide su robots.txt) y se ponen como estilo del evento,
    los que se reconocen; la categoría queda si no hay ninguno. Devuelve cuántos eventos se han concretado."""
    from urllib.parse import parse_qs, urlsplit

    from ..clasificar import categorias_de
    por_url = {e.url.rstrip("/"): e for e in eventos}
    por_id = {}
    for e in eventos:
        q = parse_qs(urlsplit(e.url).query)
        if q.get("p"):
            por_id[q["p"][0]] = e
    etiquetas: dict[int, list] = {}
    vistos: set[int] = set()
    for page in range(1, MEV_API_PAGINAS + 1):
        try:
            lote = json.loads(ctx.get(f"{MEV_API}/evento?per_page=100&page={page}&_fields=id,link,tags,acf"))
        except Exception as ex:  # noqa: BLE001 - sin la API se queda la categoría, como antes
            ctx.errors.append(f"estilos por la API: página {page}: {type(ex).__name__}")
            break
        if not isinstance(lote, list) or not lote:
            break
        for ev in lote:
            e = por_url.get(str(ev.get("link") or "").rstrip("/")) or por_id.get(str(ev.get("id")))
            if e is None:
                continue
            vistos.add(id(e))
            mev_datos_ficha(e, ev.get("acf") or {})
            if ev.get("tags"):
                etiquetas[id(e)] = (e, ev["tags"])
        if len(vistos) >= len(eventos):
            break
    ids = sorted({t for _, ts in etiquetas.values() for t in ts})
    nombres: dict[int, str] = {}
    for i in range(0, len(ids), 100):
        try:
            for t in json.loads(ctx.get(f"{MEV_API}/tags?include={','.join(map(str, ids[i:i + 100]))}"
                                        f"&per_page=100&_fields=id,name")):
                nombres[t["id"]] = t["name"]
        except Exception as ex:  # noqa: BLE001
            ctx.errors.append(f"nombres de estilos por la API: {type(ex).__name__}")
    n = 0
    for e, ts in etiquetas.values():
        estilos = []
        for t in ts:
            nombre = re.sub(r"^#", "", str(nombres.get(t, ""))).replace("-", " ").strip()
            if nombre and any(c != "sin clasificar" for c in categorias_de(nombre)) and nombre not in estilos:
                estilos.append(nombre)
        if estilos:
            e.estilo = ", ".join(estilos[:4])
            n += 1
    return n


def madridenvivo(ctx: Ctx):
    """Consulta el buscador avanzado por cada estilo (el estilo sale del filtro de la propia web)
    y paginando la misma petición POST que hace la web al hacer scroll. Después, los estilos concretos de cada
    evento por la API de la web (mev_estilos_api)."""
    import time
    t0 = time.monotonic()
    seen: dict[str, object] = {}
    leidos = list(_madridenvivo_buscador(ctx, t0, seen))
    try:
        leidos = mev_recurrentes(ctx, leidos)
    except Exception as ex:  # noqa: BLE001 - nunca impide dar los demás eventos
        ctx.errors.append(f"eventos con varias fechas: {type(ex).__name__}: {str(ex)[:120]}")
    try:
        mev_estilos_api(ctx, leidos)
    except Exception as ex:  # noqa: BLE001 - nunca impide dar los eventos con su categoría
        ctx.errors.append(f"estilos por la API: {type(ex).__name__}: {str(ex)[:120]}")
    yield from leidos


def _madridenvivo_buscador(ctx: Ctx, t0: float, seen: dict):
    import time
    for eid, ename in MEV_ESTILOS.items():
        for page in range(1, 200):
            if time.monotonic() - t0 > MEV_PRESUPUESTO_SEG:
                ctx.errors.append(f"tiempo máximo alcanzado: estilo '{ename}' leído hasta la página {page - 1}")
                return
            payload = {"salas": "", "estilos": eid, "fecha-desde": ctx.today.isoformat(),
                       "fecha-hasta": ctx.horizon.isoformat(), "buscar": "", "pagina": page}
            raw = ctx.get(MEV_AJAX, method="POST", data=json.dumps(payload),
                          headers={"Content-Type": "application/json; charset=UTF-8",
                                   "X-Requested-With": "XMLHttpRequest"})
            try:
                resp = json.loads(raw)
            except ValueError:
                ctx.errors.append(f"respuesta no JSON en página {page} (estilo {ename})")
                break
            if resp.get("status") != 200 or not resp.get("html"):
                break
            evs = mev_parse(resp["html"], "https://madridenvivo.com/buscador-avanzado/", ctx.today, ename)
            if not evs:
                break
            nuevos = 0
            for e in evs:
                k = f"{e.url}|{e.fecha}"
                if k in seen:
                    continue
                seen[k] = e
                nuevos += 1
                yield e
            if nuevos == 0:
                break


# ------------------------------------------------------------------ Songkick
SONGKICK = "https://www.songkick.com/metro-areas/28755-spain-madrid"


def songkick_parse(html: str, page_url: str, today: date) -> list:
    out = []
    for ev in jsonld_events(soup_of(html)):
        perf = ev.get("performer") or []
        perf = perf if isinstance(perf, list) else [perf]
        genres = []
        for p in perf[:1]:
            g = p.get("genre") if isinstance(p, dict) else None
            genres = g if isinstance(g, list) else ([g] if g else [])
        name = clean(ev.get("name"))
        # "Artista @ Sala": Songkick nombra el evento así; el cartel real está en performer (a veces con varios
        # nombres en uno separados por ";")
        names = [n for p in perf if isinstance(p, dict) and p.get("name")
                 for n in (clean(x) for x in str(p["name"]).split(";")) if n]
        ev = dict(ev)
        url = (ev.get("url") or page_url).split("?")[0]
        # festival (su página es /festivals/…): el nombre es el del festival y todos los artistas son su cartel;
        # el primero de la lista no es el cabeza de cartel
        festival = "/festivals/" in url or "festival" in str(ev.get("@type") or "").lower()
        if festival:
            ev["name"] = name.split(" @ ")[0]
        elif names:
            ev["name"] = names[0]
        elif " @ " in name:
            ev["name"] = name.split(" @ ")[0]
        r = ld_to_raw(ev, today, page_url, estilo=", ".join(genres) or None, split=False, use_performers=False)
        if r:
            r.url = url
            # mismos retoques que el resto de invitados (sin relleno ni el "(UK)" del país)
            r.invitados = make(r.fecha, "-", url, invitados=names if festival else names[1:], split=False).invitados
            r.tipo = "festival" if festival else None
            out.append(r)
    return out


def songkick(ctx: Ctx):
    for page in range(1, 60):
        url = SONGKICK if page == 1 else f"{SONGKICK}?page={page}"
        evs = songkick_parse(ctx.get(url), url, ctx.today)
        if not evs:
            break
        yield from evs
        if min(e.fecha for e in evs) > ctx.horizon:
            break


# ------------------------------------------------------------------ Rock and Blog
def rockandblog_parse(html: str, page_url: str, today: date) -> list:
    out = []
    for ev in jsonld_events(soup_of(html)):
        r = ld_to_raw(ev, today, page_url)
        # "Inverfest 2027": el ciclo en vez de quien toca (los nombres los da la web del Inverfest)
        if r and not re.match(r"(?i)inverfest(\s+20\d\d)?$", r.artista):
            out.append(r)
    return out


def rockandblog(ctx: Ctx):
    url = "https://rockandblog.net/conciertos-rock-madrid/"
    yield from rockandblog_parse(ctx.get(url), url, ctx.today)


# ------------------------------------------------------------------ Ticketle
def ticketle_parse(html: str, page_url: str, today: date) -> list:
    out = []
    for ev in jsonld_events(soup_of(html)):
        r = ld_to_raw(ev, today, page_url)
        if r:
            out.append(r)
    return out


def ticketle(ctx: Ctx):
    for y, m in months_in_window(ctx.today, ctx.horizon):
        for page in range(1, 30):
            url = f"https://www.ticketle.es/madrid/{MONTHS_EN[m - 1]}" + (f"?page={page}" if page > 1 else "")
            evs = ticketle_parse(ctx.get(url), url, ctx.today)
            if not evs:
                break
            yield from evs


# ------------------------------------------------------------------ Bandsintown
def bandsintown(ctx: Ctx):
    url = "https://www.bandsintown.com/c/madrid-spain"
    for ev in jsonld_events(ctx.soup(url)):
        r = ld_to_raw(ev, ctx.today, url)
        if r:
            yield r


# ------------------------------------------------------------------ Blog Ticketmaster (agenda rock)
def tm_blog_parse(html: str, page_url: str, today: date) -> list:
    """Estructura: <li><a><strong>Artista</strong></a><ul><li>17 de octubre de 2026, Sala X de <strong>Ciudad</strong>
    </li></ul></li>. Las fechas tachadas (<del>) ya pasaron o se anularon y se ignoran."""
    s = soup_of(html)
    out = []
    for li in s.select("li"):
        head = li.find("strong")
        sub = li.find("ul")
        if not head or not sub or head.find_parent("ul") is not li.find_parent("ul"):
            continue
        artista = text(head)
        artista = re.sub(r"(?i)\s+(en su|en la|con su)\s+gira.*$", "", artista)
        a = head.find_parent("a")
        url = a["href"] if a and a.get("href") else page_url
        for d in sub.find_all("li", recursive=False):
            if d.find("del"):
                continue
            t = text(d)
            m = re.match(r"(\d{1,2})(?:\s*y\s*(\d{1,2}))?\s+de\s+(\w+)\s+de\s+(20\d\d),\s*(.*)$", t)
            if not m or not MESES.get(m.group(3).lower()):
                continue
            ciudad_el = d.find("strong")
            ciudad = text(ciudad_el) if ciudad_el else ""
            sala = clean(re.sub(r"\s+de\s*$", "", m.group(5).replace(ciudad, "").strip()))
            for dd in filter(None, [m.group(1), m.group(2)]):
                try:
                    f = date(int(m.group(4)), MESES[m.group(3).lower()], int(dd))
                except ValueError:
                    continue
                out.append(make(f, artista, page_url, sala=sala, ciudad=ciudad, nota=f"Entradas: {url}"))
    return out


def tm_blog(ctx: Ctx):
    """Cada año publican un artículo nuevo (agenda-rock-2026-38621): se lee el más reciente que enlace su portada."""
    url = "https://blog.ticketmaster.es/post/agenda-rock-2026-38621/"
    enlaces = re.findall(r"https://blog\.ticketmaster\.es/post/agenda-rock-20\d\d-\d+/", ctx.get("https://blog.ticketmaster.es/"))
    url = max(enlaces, default=url)
    yield from tm_blog_parse(ctx.get(url), url, ctx.today)


# ------------------------------------------------------------------ Radar Joven
def radar_joven(ctx: Ctx):
    url = "https://www.comunidad.madrid/actividades/2026/radar-joven-2026"
    s = ctx.soup(url)
    yield from radar_parse(str(s), url, ctx.today)


def radar_parse(html: str, page_url: str, today: date) -> list:
    """Líneas del tipo '15 de octubre. Sala X: Grupo A + Grupo B'."""
    s = soup_of(html)
    out = []
    for el in s.find_all(["p", "li", "td"]):
        t = text(el)
        m = re.match(r"(?:\w+\s+)?(\d{1,2}) de (\w+)(?: de (20\d\d))?[.,:]?\s*[-–·]?\s*(.+?)\s*[:\-–]\s*(.+)$", t)
        if not m or not MESES.get(m.group(2).lower()):
            continue
        f = parse_fecha_texto(f"{m.group(1)} de {m.group(2)} {m.group(3) or ''}", today)
        if f:
            out.append(make(f, m.group(5), page_url, sala=m.group(4), ciudad="Madrid", estilo=None))
    return out


# ------------------------------------------------------------------ Radar Joven (programación en Conciertos por Madrid)
RADAR_CPM = "https://conciertospormadrid.com/festivales/radar-joven-2026-ciclo-conciertos-madrid/"


def radar_cpm_parse(html: str, page_url: str, today: date) -> list:
    """Líneas 'DD/MM/AAAA: Artista + Artista (Sala)'."""
    s = soup_of(html)
    out = []
    texto = (s.find("article") or s.body).get_text("\n", strip=True)
    for m in re.finditer(r"(\d{2})/(\d{2})/(20\d\d):\s*(.+?)\s*\(([^()]+)\)\s*$", texto, re.M):
        try:
            f = date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
        except ValueError:
            continue
        out.append(make(f, m.group(4), page_url, sala=clean(m.group(5)), ciudad="Madrid",
                        nota="Ciclo Radar Joven 2026 (Comunidad de Madrid y Madrid en Vivo)."))
    return out


def radar_cpm(ctx: Ctx):
    yield from radar_cpm_parse(ctx.get(RADAR_CPM), RADAR_CPM, ctx.today)


# ------------------------------------------------------------------ Total Stage (agenda de la comunidad)
# desde diciembre de 2026 en www.totalstage.app (la dirección antigua redirige) y la página de Madrid solo enseña los
# 60 conciertos más próximos (unas cuatro semanas); su agenda completa se monta con JavaScript
TOTALSTAGE = "https://www.totalstage.app/eventos/madrid"


def totalstage_parse(html: str, page_url: str, today: date) -> list:
    """Una sola página con todos los próximos de Madrid: enlace /concierto/<artista>/<AAAA-MM-DD>, nombre, hora, sala,
    ciudad y etiquetas de estilo. Dos diseños: el de hasta noviembre de 2026 (<p> con 'fecha · hora · sala · Madrid')
    y el de después (hora en su propio <span>, 'sala · Madrid [· hora por confirmar]' y el estilo junto al enlace)."""
    s = soup_of(html)
    out = []
    for a in s.select('a[href^="/concierto/"]'):
        m = re.search(r"/(\d{4})-(\d\d)-(\d\d)$", a["href"])
        nombre = a.find("p", class_=re.compile("font-semibold"))
        nuevo = nombre is None
        if nuevo:
            nombre = a.find("span", class_=re.compile(r"font-\[6\d\d\]|font-semibold|font-bold"))
        if not m or not nombre:
            continue
        try:
            f = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            continue
        if nuevo:
            linea = next((x for x in a.find_all("span", class_=re.compile("muted-foreground"))
                          if "tabular-nums" not in (x.get("class") or [])), None)
            partes = [clean(x) for x in text(linea).split("·")] if linea else []
            hora = clean(text(a.find("span", class_=re.compile("tabular-nums"))))
            resto = [p for p in partes if p and "por confirmar" not in p.lower()]
            estilos = [text(x) for x in a.parent.find_all("span", class_=re.compile("rounded-full"), recursive=False)]
            tipo = ""
        else:
            linea = next((p for p in a.find_all("p") if p is not nombre), None)
            partes = [clean(x) for x in text(linea).split("·")] if linea else []
            hora = next((p for p in partes if re.fullmatch(r"\d{1,2}:\d\d", p or "")), None)
            resto = [p for p in partes[1:] if p and p != hora]
            estilos = [text(x) for x in a.select("span.rounded-full")]
            tipo = text(a.find("span")) or ""
        hora = hora if re.fullmatch(r"\d{1,2}:\d\d", hora or "") else None
        sala = resto[0] if len(resto) >= 2 else None
        ciudad = resto[-1] if resto else "Madrid"
        out.append(make(f, text(nombre), urljoin(page_url, a["href"]), split=False, sala=sala, ciudad=ciudad,
                        hora=parse_hora(hora) if hora else None, estilo=", ".join(e for e in estilos if e) or None,
                        tipo="festival" if "festival" in tipo.lower() else None))
    return out


def totalstage(ctx: Ctx):
    yield from totalstage_parse(ctx.get(TOTALSTAGE), TOTALSTAGE, ctx.today)


# ------------------------------------------------------------------ JacksOnLive (agenda independiente desde 2014)
JACKSON = "https://www.jacksonlive.es/madrid"


def _inertia(html: str) -> dict:
    """Los datos con los que se monta la página (Inertia: <script data-page="app" type="application/json">)."""
    s = soup_of(html)
    for sc in s.select('script[type="application/json"]'):
        try:
            d = json.loads(sc.get_text())
        except ValueError:
            continue
        if isinstance(d, dict) and "props" in d:
            return d["props"]
    return {}


def jackson_parse(html: str, page_url: str, today: date) -> list:
    """Una página de estilo de Madrid: cada concierto con fecha y hora, estilo, precio, sala, municipio y artistas."""
    out = []
    for c in _inertia(html).get("conciertos") or []:
        m = re.match(r"(\d{4})-(\d\d)-(\d\d)(?: (\d\d):(\d\d))?", str(c.get("hora") or ""))
        if not m or str(c.get("eventStatus") or "") in ("EventCancelled", "EventPostponed"):
            continue
        try:
            f = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            continue
        hora = f"{m.group(4)}:{m.group(5)}" if m.group(4) and f"{m.group(4)}:{m.group(5)}" != "00:00" else None
        spot = c.get("spot") or {}
        artistas = [clean(a.get("nombre")) for a in c.get("artistas") or [] if clean(a.get("nombre"))]
        # "Concierto de X en Madrid (Segunda Fecha)": el nombre, sin el "concierto de" ni el lugar
        titulo = re.sub(r"(?i)^concierto de\s+|\s+en\s+[^\s].*$", "", clean(c.get("nombre")) or "")
        nombre = artistas[0] if artistas else titulo
        precio = None
        try:
            bajo = float(c.get("lowPrice") or 0)
        except (TypeError, ValueError):
            bajo = 0
        if bajo:
            precio = f"desde {bajo:.2f} €".replace(".", ",")
        festival = (c.get("category") or "") == "festival" or (c.get("type") or "") == "Festival"
        out.append(make(f, titulo if festival else nombre, c.get("path") or page_url, split=False,
                        invitados=artistas if festival else artistas[1:], sala=clean(spot.get("nombre")),
                        ciudad=clean(spot.get("municipio")) or "Madrid", hora=hora, precio=precio,
                        estilo=clean(c.get("type")), tipo="festival" if festival else None))
    return out


def jacksonlive(ctx: Ctx):
    """La portada de Madrid enseña 100 de sus conciertos; cada página de estilo, todos los de ese estilo (por páginas)."""
    props = _inertia(ctx.get(JACKSON))
    estilos = list(dict.fromkeys((props.get("genreLinks") or {}).values())) or ["pop-rock"]
    vistos = set()
    for est in estilos:
        for n in range(1, 11):
            url = f"{JACKSON}/conciertos/{est}" + (f"?page={n}" if n > 1 else "")
            evs = jackson_parse(ctx.get(url), url, ctx.today)
            nuevos = [e for e in evs if e.url not in vistos]
            vistos.update(e.url for e in evs)
            yield from nuevos
            if len(evs) < 100 or not nuevos:
                break


# ------------------------------------------------------------------ Festify Indie
# Agenda de conciertos indie y pop. La página se monta con JavaScript (el HTML llega vacío): se lee con un navegador
# real (su robots.txt lo permite). Los primeros conciertos traen datos estructurados (JSON-LD); el resto, solo la
# tarjeta: un enlace a /evento/… con el artista y "Sala · 8 oct 2026".
FESTIFY = "https://festifyindie.com/conciertos/madrid"
_FESTIFY_LINEA = re.compile(r"^(?P<sala>.+?)\s*·\s*(?P<fecha>\d{1,2}\s+[a-zé]+\.?\s+20\d\d)$", re.I)


def festify_parse(html: str, page_url: str, today: date) -> list:
    sp = soup_of(html)
    out: dict[str, object] = {}
    for ev in jsonld_events(sp):
        e = ld_to_raw(ev, today, page_url)
        if e and e.fecha >= today:
            out[e.url] = e
    for a in sp.select('a[href*="/evento/"]'):
        url = urljoin(page_url, a["href"]).split("?")[0].split("#")[0]
        if url in out:
            continue
        lineas = [clean(x) for x in a.get_text("\n").split("\n") if clean(x)]
        i = next((k for k, x in enumerate(lineas) if _FESTIFY_LINEA.match(x)), None)
        if not i:  # sin la línea "Sala · fecha" o sin el artista delante: no se adivina
            continue
        m = _FESTIFY_LINEA.match(lineas[i])
        f = parse_fecha_texto(m.group("fecha"), today)
        if f and f >= today:
            out[url] = make(f, lineas[i - 1], url, sala=m.group("sala"), ciudad="Madrid")
    return list(out.values())


def festify(ctx: Ctx):
    yield from festify_parse(ctx.render(FESTIFY), FESTIFY, ctx.today)


# ------------------------------------------------------------------ Hoja pública de conciertos (Google Sheets)
# Lista hecha a mano (indie, rock, pop y escena pequeña de Madrid): Fecha, Bandas, Sala, Precio, Canal Venta y
# Observación. Se descarga como CSV público (robots.txt de docs.google.com: Allow /spreadsheet).
HOJA_ID = "1PRDTuGc2LV0eExmoMzNTcKBryUK77uORvN4rLCHAXmM"
HOJA = f"https://docs.google.com/spreadsheets/d/{HOJA_ID}/edit"
HOJA_CSV = f"https://docs.google.com/spreadsheets/d/{HOJA_ID}/export?format=csv"


def hoja_parse(texto: str, page_url: str, today: date) -> list:
    import csv
    import io
    out = []
    for r in csv.DictReader(io.StringIO(texto)):
        m = re.fullmatch(r"\s*(\d{1,2})/(\d{1,2})/(\d{4})\s*", r.get("Fecha") or "")
        bandas, sala = clean(r.get("Bandas")), clean(r.get("Sala"))
        if not m or not bandas:
            continue
        try:
            f = date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
        except ValueError:
            continue
        precio = clean(r.get("Precio") or "")
        obs = clean(r.get("Observación") or r.get("Observacion") or "")
        if re.fullmatch(r"0+(?:,0+)?", precio):
            # 0: gratis, salvo que la nota diga otra cosa ("el precio es un limón", "taquilla inversa")
            precio = None if re.search(r"(?i)precio|taquilla inversa|voluntad", obs) else "Gratis"
        else:
            precio = f"{precio} €" if re.fullmatch(r"\d+(?:,\d+)?", precio) else None   # "????" o "-": sin precio
        mh = re.search(r"(?i)\ba las (\d{1,2}[:.]\d\d)\b", obs)
        # la sala viene en mayúsculas ("WURLITZER"): el alias de salas la reconoce igual
        out.append(make(f, bandas, page_url, sala=sala.title() if sala.isupper() else sala, ciudad="Madrid",
                        hora=parse_hora(mh.group(1).replace(".", ":")) if mh else None, precio=precio,
                        nota=f"Nota de la hoja: {obs}" if obs else None))
    return out


def hoja(ctx: Ctx):
    yield from hoja_parse(ctx.get(HOJA_CSV), HOJA, ctx.today)
