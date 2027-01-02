"""Webs oficiales de salas y recintos (prioridad 1 en conflictos).

Cada sala tiene su parser verificado contra su HTML real (sep-2026). Las que publican la agenda
como una secuencia de textos 'TÍTULO | FECHA | HORA' usan `secuencia()` con su configuración."""
from __future__ import annotations

import html as htmlmod
import html as html_lib
import json
import re
from datetime import date, timedelta
from urllib.parse import urljoin

from ..normalize import MESES, clean, municipio, parse_fecha_texto, parse_hora
from .base import Ctx, TiempoAgotado, jsonld_events, ld_to_raw, make, soup_of, text

DIAS = r"(?:lunes|martes|mi[eé]rcoles|jueves|viernes|s[aá]bado|domingo|lun|mar|mi[eé]|jue|vie|s[aá]b|dom|monday|" \
       r"tuesday|wednesday|thursday|friday|saturday|sunday|mon|tue|wed|thu|fri|sat|sun)\.?"
_MES = r"(?:enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|octubre|noviembre|diciembre|" \
       r"ene|feb|mar|abr|may|jun|jul|ago|sept?|oct|nov|dic|january|february|march|april|june|july|august|" \
       r"september|october|november|december|jan|apr|aug|dec)\.?"
_FECHA_RX = [
    re.compile(rf"(?i)(?:{DIAS}\s*,?\s*)?\b(\d{{1,2}})\s*(?:de\s+)?({_MES})(?:\s*(?:de\s+|,\s*)?(20\d\d))?\b"),
    re.compile(rf"(?i)(?:{DIAS}\s*,?\s*)?\b({_MES})\s+(\d{{1,2}})(?:\s*,?\s*(20\d\d))?\b"),
    re.compile(r"\b(\d{1,2})[/.](\d{1,2})[/.](20\d\d|\d\d)\b"),
]
STOP = re.compile(r"(?i)^(comprar entradas?|entradas?|tickets?|m[aá]s info(rmaci[oó]n)?|ver (evento|m[aá]s)|reserva|"
                  r"reservar|agotad[oa]s?|sold out|info|precio regular|conciertos?|eventos?|pr[oó]ximos conciertos|"
                  r"comprar|leer m[aá]s|\+|·|→|entradas →|m[aá]s info →|compra tu entrada|vac[ií]o|"
                  rf"{DIAS}|\d{{1,2}}|{_MES}|20\d\d|hoy|mañana|puertas.*|apertura.*|\d+[.,]?\d*\s*€.*|€.*)$")


def find_fecha(seg: str, today: date):
    """Busca una fecha en el texto. Devuelve (fecha, inicio, fin) o None."""
    for i, rx in enumerate(_FECHA_RX):
        m = rx.search(seg)
        if not m:
            continue
        if i == 0:
            mes = MESES.get(m.group(2).lower().rstrip("."))
            d, y = int(m.group(1)), m.group(3)
        elif i == 1:
            mes = MESES.get(m.group(1).lower().rstrip("."))
            d, y = int(m.group(2)), m.group(3)
        else:
            mes, d, y = int(m.group(2)), int(m.group(1)), m.group(3)
            if y and len(y) == 2:
                y = "20" + y
        if not mes:
            continue
        f = parse_fecha_texto(f"{d}/{mes}/{y}" if y else f"{d} {list(MESES)[list(MESES.values()).index(mes)]}", today)
        if f:
            return f, m.start(), m.end()
    return None


def titulo_ok(s: str) -> bool:
    s = clean(s)
    return 2 <= len(s) <= 160 and re.search(r"[A-Za-zÁÉÍÓÚÑáéíóúñ]", s) and not STOP.match(s) \
        and not parse_hora(s) == s and not re.fullmatch(r"\d{1,2}[:.]\d{2}\s*h?\.?", s)


def secuencia(html: str, page_url: str, today: date, *, orden: str = "antes", scope: str | None = None,
              sala: str = "", ciudad: str = "Madrid", estilo_fijo: str | None = None, link_rx: str | None = None):
    """Empareja cada fecha con el título más cercano (antes o después) en la secuencia de textos de la página."""
    s = soup_of(html)
    for x in s(["script", "style", "noscript", "nav", "footer", "header"]):
        x.decompose()
    root = s.select_one(scope) if scope else s.body
    if root is None:
        return []
    segs = [clean(x) for x in root.get_text("\n", strip=True).split("\n")]
    segs = [x for x in segs if x]
    links = {}
    if link_rx:
        for a in root.find_all("a", href=True):
            if re.search(link_rx, a["href"]) and titulo_ok(text(a)):
                links.setdefault(text(a), urljoin(page_url, a["href"]))
    out, usados = [], set()
    i = 0
    while i < len(segs):
        seg = segs[i]
        found, k = find_fecha(seg, today), 1
        if not found and i + 2 < len(segs):
            joined = " ".join(segs[i:i + 3])
            f2 = find_fecha(joined, today)
            if f2 and f2[1] < len(seg) + 1 and f2[2] > len(seg):
                found, k = f2, 3 if f2[2] > len(seg) + len(segs[i + 1]) + 1 else 2
                seg = joined
        if not found:
            i += 1
            continue
        fecha, a, b = found
        titulo = None
        antes, despues = clean(seg[:a]).strip(" -–·|:"), clean(seg[b:]).strip(" -–·|:")
        if titulo_ok(antes) and not find_fecha(antes, today):
            titulo = antes
        if titulo is None:
            rng = range(i - 1, max(-1, i - 5), -1) if orden == "antes" else range(i + k, min(len(segs), i + k + 5))
            for j in rng:
                if j in usados:
                    break
                if find_fecha(segs[j], today):
                    break
                if titulo_ok(segs[j]):
                    titulo = segs[j]
                    usados.add(j)
                    break
        hora = parse_hora(despues) or next((parse_hora(x) for x in segs[i + k:i + k + 3] if parse_hora(x)), None)
        if titulo:
            titulo = re.sub(r"(?i)\s*\((sold out|agotad[oa]s?|segunda fecha|nueva fecha)\)|\s*-\s*agotad[oa]s?$", "", titulo)
            titulo = re.sub(r"(?i)\s+en madrid\b.*$", "", titulo)
            titulo = re.split(r"\s+[-–]\s+(?=(?:gira|tour|rock|20\d\d|presenta|\")|[^+]*$)", titulo)[0] \
                if re.search(r"\s[-–]\s", titulo) else titulo
            out.append(make(fecha, titulo, links.get(titulo, page_url), sala=sala, ciudad=ciudad, hora=hora,
                            estilo=estilo_fijo))
        i += k
    return out


# ------------------------------------------------------------------ Gruta 77 (EventON + JSON-LD por evento)
def gruta77_parse(html: str, page_url: str, today: date) -> list:
    s = soup_of(html)
    out = []
    for ev in s.select(".eventon_list_event"):
        st = ev.select_one("meta[itemprop=startDate]")
        raw = str(ev)
        mname = re.search(r'"name":\s*"((?:[^"\\]|\\.)*)"', raw)
        if not st or not mname:
            continue
        m = re.match(r"(\d{4})-(\d{1,2})-(\d{1,2})T(\d{1,2}):(\d{2})", st["content"])
        if not m:
            continue
        fecha = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        hora = f"{int(m.group(4)):02d}:{m.group(5)}"
        nombre = htmlmod.unescape(mname.group(1).encode().decode("unicode_escape", "ignore")
                                  if "\\u" in mname.group(1) else mname.group(1))
        nombre = htmlmod.unescape(nombre)
        cartel, _, subt = nombre.partition(";")
        sala = "Gruta 77"
        msala = re.search(r"(?i)\s+(?:en (?:la )?|[-–]\s*)(sala [^;+]+)$", cartel)
        if msala:
            sala, cartel = clean(msala.group(1)), cartel[: msala.start()]
        t = ev.get_text(" | ", strip=True)
        mst = re.search(r"Tipo de m[uú]sica:\s*\|\s*([^|]+)", t)
        estilo = clean(mst.group(1)).rstrip(",") if mst else None
        url_el = ev.select_one("a[itemprop=url]")
        pr = re.search(r"Precio de las entradas:\s*\|?\s*([^|]+)", t)
        e = make(fecha, cartel, url_el["href"] if url_el else page_url, sala=sala, ciudad="Madrid", hora=hora,
                 estilo=estilo, precio=clean(pr.group(1)) if pr else None,
                 nota=f"Título en la web de la sala: {clean(nombre)}" if subt else None)
        out.append(e)
    return out


# ------------------------------------------------------------------ Sala Villanos
def villanos_parse(html: str, page_url: str, today: date) -> list:
    s = soup_of(html)
    out = []
    for a in s.find_all("a", class_="row"):
        h4 = a.find("h4")
        h3 = a.find("h3")
        if not h4 or not h3:
            continue
        found = find_fecha(text(h4), today)
        if not found:
            continue
        cont = h4.find_parent("div")
        hora = parse_hora(text(cont)) if cont else None
        tags = [text(x) for x in a.select(".tag") if text(x)]
        tags = [x for x in tags if x != text(h3) and x.lower() not in ("concierto", "club", "evento")]
        out.append(make(found[0], text(h3), urljoin(page_url, a.get("href", "")), sala="Sala Villanos",
                        ciudad="Madrid", hora=hora, estilo=", ".join(dict.fromkeys(tags)) or None))
    return out


# ------------------------------------------------------------------ Wurlitzer Ballroom
def wurlitzer_parse(html: str, page_url: str, today: date) -> list:
    s = soup_of(html)
    out = []
    for art in s.select("article.flyer"):
        segs = [clean(x) for x in art.get_text("\n", strip=True).split("\n") if clean(x)]
        found = find_fecha(" ".join(segs[:3]), today)
        h3 = art.find("h3")
        if not found or not h3:
            continue
        titulo = text(h3)
        # etiquetas de estilo: textos cortos en minúsculas/mayúsculas tras el título y antes de 'Puertas'
        idx = segs.index(titulo) if titulo in segs else 3
        estilos = []
        for x in segs[idx + 1:]:
            if re.match(r"(?i)puertas|after dj|entradas|m[aá]s info", x):
                break
            if x != "+" and len(x) < 30 and not re.search(r"\d", x):
                estilos.append(x)
        # el título puede venir partido: 'HUBRIS | + | NUEVOS MUNDOS'
        cartel = [titulo]
        j = idx + 1
        while j + 1 < len(segs) and segs[j] == "+":
            cartel.append(segs[j + 1])
            if segs[j + 1] in estilos:
                estilos.remove(segs[j + 1])
            j += 2
        hora = next((parse_hora(x) for x in segs if x.lower().startswith("puertas")), None)
        link = art.find("a", href=re.compile(r"/agenda/|/eventos?/|/conciertos?/"))
        out.append(make(found[0], " + ".join(cartel), urljoin(page_url, link["href"]) if link else page_url,
                        sala="Wurlitzer Ballroom", ciudad="Madrid", hora=hora,
                        estilo=", ".join(estilos) or None))
    return out


# ------------------------------------------------------------------ RockVille
def rockville_parse(html: str, page_url: str, today: date) -> list:
    s = soup_of(html)
    out = []
    mes_actual = None
    for el in s.find_all(["h2", "h3", "h4", "p", "li", "strong"]):
        t = text(el)
        mm = re.fullmatch(r"(?i)([a-záéíóú]+)\s+(20\d\d)", t)
        if mm and MESES.get(mm.group(1).lower()):
            mes_actual = (int(mm.group(2)), MESES[mm.group(1).lower()])
            continue
        if el.name != "li" or not mes_actual:
            continue
        m = re.match(r"\[[A-Z](\d{1,2})\]\s*(.+?)\s*\((.+)\)\s*$", t)
        if not m:
            continue
        try:
            fecha = date(mes_actual[0], mes_actual[1], int(m.group(1)))
        except ValueError:
            continue
        info = [clean(x) for x in m.group(3).split("/")]
        estilo = info[0] if info else None
        hora = parse_hora(m.group(3))
        precio = next((x for x in info if "€" in x or "ratuit" in x), None)
        a = el.find("a", href=True)
        out.append(make(fecha, m.group(2), a["href"] if a else page_url, sala="Rockville", ciudad="Madrid",
                        hora=hora, estilo=estilo, precio=precio))
    return out


# ------------------------------------------------------------------ Honky Tonk (día de la semana + número)
def honky_parse(html: str, page_url: str, today: date) -> list:
    s = soup_of(html)
    out = []
    dias = ["lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo"]
    for it in s.select("div.item"):
        segs = [clean(x) for x in it.get_text("\n", strip=True).split("\n") if clean(x)]
        if len(segs) < 3:
            continue
        from ..normalize import norm
        dname = norm(segs[0])
        if dname not in dias or not segs[1].isdigit():
            continue
        wd, dd = dias.index(dname), int(segs[1])
        # la página no indica el mes: se toma la fecha más cercana a hoy con ese día y día de la semana
        fecha = None
        for k in sorted(range(-60, 120), key=abs):
            c = today + timedelta(days=k)
            if c.day == dd and c.weekday() == wd:
                fecha = c
                break
        if not fecha:
            continue
        titulo = segs[2]
        a = it.find("a", href=True)
        out.append(make(fecha, re.sub(r"\s*\[[^\]]*\]\s*", " ", titulo), a["href"] if a else page_url,
                        sala="Honky Tonk", ciudad="Madrid", hora=parse_hora(" ".join(segs[3:4]))))
    return out


# ------------------------------------------------------------------ Sala El Sol (Events Manager)
def elsol_parse(html: str, page_url: str, today: date) -> list:
    s = soup_of(html)
    out, seen = [], set()
    for it in s.select(".em-event.em-item"):
        more = it.select_one("a.em-item-read-more")
        url = more["href"] if more else None
        if not url or url in seen:
            continue
        seen.add(url)
        img = it.select_one(".em-item-image img[alt]")
        titulo = clean(img["alt"]) if img else ""
        dt = text(it.select_one(".em-event-date"))
        found = find_fecha(dt.split("–")[0], today)
        cats = [text(x) for x in it.select(".event-categories a")]
        if not found or not titulo or any(c.lower() == "clubbing" for c in cats):
            continue
        titulo = re.sub(r"\s*\[[^\]]*\]", "", titulo)
        out.append(make(found[0], titulo, url, sala="Sala El Sol", ciudad="Madrid",
                        hora=parse_hora(text(it.select_one(".em-event-time"))), estilo=None))
    return out


# Su página de agenda no pone el año y a veces sirve una copia vieja: el 10/10/2026 enseñó conciertos ya pasados y 82
# entraron en la agenda como si fueran de 2027. Se lee su calendario .ics (Events Manager), con la fecha completa.
ELSOL = "https://salaelsol.com/events.ics"


def _ics_eventos(ics: str) -> list[dict]:
    """Los VEVENT de un calendario: {campo: valor} (sin parámetros), con las líneas partidas unidas."""
    texto = re.sub(r"\r?\n[ \t]", "", ics)
    out = []
    for bloque in re.findall(r"BEGIN:VEVENT(.*?)END:VEVENT", texto, re.S):
        d = {}
        for linea in bloque.splitlines():
            k, sep, v = linea.partition(":")
            if sep:
                d.setdefault(k.split(";")[0].upper(), re.sub(r"\\n", " ", v, flags=re.I).replace("\\,", ",")
                             .replace("\\;", ";").strip())
        out.append(d)
    return out


def elsol_ics(ics: str, page_url: str, today: date) -> list:
    out = []
    for e in _ics_eventos(ics):
        m = re.match(r"(\d{4})(\d\d)(\d\d)(?:T(\d\d)(\d\d))?", e.get("DTSTART", ""))
        titulo = clean(re.sub(r"\s*\[[^\]]*\]", "", html_lib.unescape(e.get("SUMMARY", ""))))
        if not m or not titulo or re.search(r"(?i)clubbing", e.get("CATEGORIES", "")):
            continue
        f = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        if f < today:
            continue
        out.append(make(f, titulo, e.get("URL") or page_url, sala="Sala El Sol", ciudad="Madrid",
                        hora=f"{m.group(4)}:{m.group(5)}" if m.group(4) else None))
    return out


# ------------------------------------------------------------------ Silikona (The Events Calendar)
def silikona_parse(html: str, page_url: str, today: date) -> list:
    s = soup_of(html)
    out = []
    for meta in s.select(".fusion-events-meta"):
        a = meta.select_one("h2 a")
        d = meta.select_one(".tribe-event-date-start")
        if not a or not d:
            continue
        found = find_fecha(text(d), today)
        if not found:
            continue
        titulo = re.sub(r"(?i)\s+en concierto$", "", text(a))
        titulo = re.split(r"\s+[–-]\s+", titulo)[0]
        out.append(make(found[0], titulo, a["href"], sala="Silikona", ciudad="Madrid", hora=parse_hora(text(d))))
    return out


# ------------------------------------------------------------------ Revi Live / Revi Space
_REVI_CAMPO = r"(?:Evento|Bandas|Fecha|Sala|Entradas|Organiza)\s*:"


def revi_parse(html: str, page_url: str, today: date) -> list:
    """Portada de conciertos.revi.live: un párrafo por evento con 'Evento: / Bandas: / Fecha: / Entradas:' y, si es
    en la sala pequeña, 'Sala: Revi Space' (a veces 'Sala :' y el valor en la línea siguiente) en el mismo párrafo
    o en uno aparte justo después. Sin 'Sala', es Revi Live."""
    s = soup_of(html)
    out = []
    for p in s.find_all("p"):
        t = p.get_text("\n", strip=True)
        if "Fecha" not in t or "Evento" not in t:
            continue
        campos = {}
        for m in re.finditer(r"(?im)^(Evento|Bandas|Fecha|Sala|Organiza)\s*:[ \t]*([^\n]*)(?:\n(?!" + _REVI_CAMPO
                             + r")([^\n]+))?", t):
            campos.setdefault(m.group(1).capitalize(), clean(m.group(2) or m.group(3) or ""))
        f = find_fecha(campos.get("Fecha", ""), today)
        if not f:
            continue
        sala_txt = campos.get("Sala", "")
        if not sala_txt:
            # la sala aparece a veces en un párrafo aparte tras el evento (nunca en el del evento siguiente)
            nxt = p.find_next("p")
            tn = nxt.get_text("\n", strip=True) if nxt is not None else ""
            mn = re.match(r"Sala\s*:\s*(.*)", tn, re.S)
            if mn and "Evento" not in tn:
                sala_txt = clean(mn.group(1))
        sala = "Revi Space" if "space" in sala_txt.lower() else "Revi Live"
        bandas = campos.get("Bandas") or campos.get("Evento")
        a = p.find("a", href=True)
        fechas = [f[0]]
        # "11 y 12 diciembre 2026": los dos días
        md = re.match(r"(\d{1,2})\s+y\s+(\d{1,2})\s+([a-záéíóú]+)\s+(\d{4})", campos.get("Fecha", "").lower())
        if md and MESES.get(md.group(3)):
            try:
                fechas = [date(int(md.group(4)), MESES[md.group(3)], int(d)) for d in md.group(1, 2)]
            except ValueError:
                pass
        for fecha in fechas:
            out.append(make(fecha, bandas, a["href"] if a else page_url, sala=sala, ciudad="Madrid",
                            nota=f"Evento: {campos['Evento']}" if campos.get("Evento") else None))
    return out


# ------------------------------------------------------------------ Wix Events (The RockLab)
def wix_eventos_parse(html: str, page_url: str, today: date, sala: str = "", ciudad: str = "Madrid") -> list:
    """Webs de Wix con su widget de eventos: la página trae los datos del widget ("events":{"events":[…]}) con
    título, fecha y hora (UTC y la zona horaria del evento), lugar y cartel."""
    from datetime import datetime
    from zoneinfo import ZoneInfo
    out, vistos = [], set()
    dec = json.JSONDecoder()
    for m in re.finditer(r'"events":\{"events":\[', html):
        try:
            lista, _ = dec.raw_decode(html, m.end() - 1)
        except ValueError:
            continue
        for e in lista if isinstance(lista, list) else []:
            if not isinstance(e, dict) or e.get("id") in vistos:
                continue
            vistos.add(e.get("id"))
            cfg = ((e.get("scheduling") or {}).get("config") or {})
            if cfg.get("scheduleTbd") or not cfg.get("startDate"):
                continue
            try:
                ini = datetime.fromisoformat(str(cfg["startDate"]).replace("Z", "+00:00"))
                ini = ini.astimezone(ZoneInfo(cfg.get("timeZoneId") or "Europe/Madrid"))
            except (ValueError, KeyError):
                continue
            titulo = clean(html_lib.unescape(str(e.get("title") or "")))
            if not titulo:
                continue
            lugar = e.get("location") or {}
            slug = e.get("slug")
            img = (e.get("mainImage") or {}).get("url")
            out.append(make(ini.date(), titulo, urljoin(page_url, f"/event-details/{slug}") if slug else page_url,
                            sala=sala or clean(lugar.get("name")) or None,
                            ciudad=clean((lugar.get("fullAddress") or {}).get("city")) or ciudad,
                            hora=ini.strftime("%H:%M"), imagen=img))
    return out


# ------------------------------------------------------------------ Movistar Arena
def movistar_parse(html: str, page_url: str, today: date) -> list:
    s = soup_of(html)
    out, seen = [], set()
    for ev in s.select(".hero__event, .event-card, [class*='event-card']"):
        segs = [clean(x) for x in ev.get_text("\n", strip=True).split("\n") if clean(x)]
        joined = " ".join(segs)
        m = re.search(rf"(?i)\b({_MES})\s+(\d{{1,2}})\b", joined)
        f = parse_fecha_texto(f"{m.group(2)} {m.group(1)}", today) if m else None
        h = ev.find(["h2", "h3"])
        if not f or not h:
            continue
        sala = "La Sala del Movistar Arena" if re.search(r"(?i)la sala movistar|la sala del movistar", joined) \
            else "Movistar Arena"
        k = (f, text(h))
        if k in seen:
            continue
        seen.add(k)
        a = ev.find("a", href=True) or (ev.find_parent("article").find("a", href=True) if ev.find_parent("article") else None)
        out.append(make(f, text(h), urljoin(page_url, a["href"]) if a else page_url, sala=sala, ciudad="Madrid",
                        hora=parse_hora(joined), estilo=None,
                        nota=None))
    return out


MOVISTAR = "https://www.movistararena.es/programacion/?cat[]=1"   # categoría 1: conciertos (sin el baloncesto)


def movistar_programa(html: str, page_url: str, today: date) -> list:
    """Programación de conciertos completa (la portada solo enseña los próximos días): una tarjeta por sesión, con la
    fecha y la hora en <time datetime>."""
    out, vistos = [], set()
    for ev in soup_of(html).select("article.event-card"):
        h = ev.select_one("h3 a[href]") or ev.select_one("h3")
        tm = ev.select_one(".event-card__schedule time[datetime*='-'], time[datetime*='-']")
        m = re.match(r"(\d{4})-(\d\d)-(\d\d)(?:T(\d\d):(\d\d))?", tm["datetime"]) if tm else None
        if not h or not m:
            continue
        f = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        hora = f"{m.group(4)}:{m.group(5)}" if m.group(4) and m.group(4) != "00" else None
        nombre = clean(text(h))
        if (f, hora, nombre) in vistos:
            continue
        vistos.add((f, hora, nombre))
        lugar = text(ev.select_one(".event-card__location"))
        compra = ev.select_one('a[data-action="buy"][href^=http]')
        gira = clean(text(ev.select_one(".event-card__heading p")))
        mj = re.match(r"(y\s+[^-–]+?)(?:\s+[-–]\s+(.*))?$", gira)   # "Chino" + "y Nacho - En concierto"
        if mj:
            nombre, gira = f"{nombre} {mj.group(1)}", mj.group(2) or ""
        out.append(make(f, nombre, urljoin(page_url, h["href"]) if h.get("href") else page_url,
                        sala="La Sala del Movistar Arena" if re.search(r"(?i)\bla sala\b", lugar) else "Movistar Arena",
                        ciudad="Madrid", hora=hora, entradas=compra["href"] if compra else None,
                        nota=f"Gira: {gira}" if gira else None))
    return out


def movistar_varias(html: str, page_url: str) -> list[str]:
    """Fichas de los que tocan varias noches seguidas: su tarjeta solo dice "del 19 al 20 de ene." (sin <time> con la
    fecha), así que los días se leen en la ficha."""
    out = []
    for ev in soup_of(html).select("article.event-card"):
        h = ev.select_one("h3 a[href*='/evento/']")
        if h and not ev.select_one("time[datetime*='-']"):
            out.append(urljoin(page_url, h["href"]))
    return list(dict.fromkeys(out))


def movistar_ficha(html: str, page_url: str, today: date) -> list:
    """Cada sesión tiene su dirección: …/evento/muse-the-wow-signal-europa-tour/19-1-2027/20:30."""
    s = soup_of(html)
    nombre = re.split(r"\s+[-–]\s+|[-–]\s", text(s.select_one("h1")))[0]
    slug = re.escape(page_url.rstrip("/").split("/evento/")[-1].split("/")[0])
    lugar = text(s.select_one("[class*=location]"))
    out = []
    for d, m, a, h in sorted(set(re.findall(rf"/evento/{slug}/(\d{{1,2}})-(\d{{1,2}})-(20\d\d)/(\d\d:\d\d)", html))):
        f = date(int(a), int(m), int(d))
        if nombre and f >= today:
            out.append(make(f, clean(nombre), page_url, ciudad="Madrid", hora=h if h != "00:00" else None,
                            sala="La Sala del Movistar Arena" if re.search(r"(?i)\bla sala\b", lugar)
                            else "Movistar Arena"))
    return out


def movistar(ctx: Ctx):
    html = ctx.get(MOVISTAR)
    vistos = set()
    for e in movistar_programa(html, MOVISTAR, ctx.today):
        vistos.add((e.fecha, e.artista.lower()))
        yield e
    for url in movistar_varias(html, MOVISTAR):
        try:
            sesiones = movistar_ficha(ctx.get(url), url, ctx.today)
        except TiempoAgotado:
            raise
        except Exception as ex:  # noqa: BLE001 - una ficha caída no tumba la programación
            ctx.errors.append(f"{url}: {type(ex).__name__}")
            continue
        for e in sesiones:
            if (e.fecha, e.artista.lower()) not in vistos:
                vistos.add((e.fecha, e.artista.lower()))
                yield e


# ------------------------------------------------------------------ Siroco
def siroco_parse(html: str, page_url: str, today: date) -> list:
    """Dos diseños: tarjetas article.sa-card (desde noviembre de 2026: <time datetime>, título, 'Club | Concierto')
    y el antiguo .eventos-agenda. Solo los conciertos: no las sesiones de club ni las exposiciones."""
    s = soup_of(html)
    out = []
    for ev in s.select("article.sa-card"):
        tit = ev.select_one(".sa-card__title")
        tm = ev.find("time", attrs={"datetime": True})
        meta = [clean(x) for x in (ev.select_one(".sa-card__meta") or ev).get_text("|", strip=True).split("|")]
        if not tit or not tm or "concierto" not in [m.lower() for m in meta if m]:
            continue
        m = re.match(r"(\d{4})-(\d\d)-(\d\d)(?:T(\d\d):(\d\d))?", tm["datetime"])
        if not m:
            continue
        f = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        a = tit.find("a", href=True)
        out.append(make(f, text(tit), a["href"] if a else page_url, sala="Sala Siroco", ciudad="Madrid",
                        hora=f"{m.group(4)}:{m.group(5)}" if m.group(4) else None))
    if out:
        return out
    for ev in s.select(".eventos-agenda"):
        segs = [clean(x) for x in ev.get_text("\n", strip=True).split("\n") if clean(x)]
        if len(segs) < 5:
            continue
        f = find_fecha(segs[0], today)
        if not f:
            continue
        tipo = segs[1]
        if tipo.lower() == "clubbing":
            continue
        titulo = segs[4] if len(segs) > 4 else segs[-1]
        out.append(make(f[0], titulo, page_url, sala="Sala Siroco", ciudad="Madrid", hora=parse_hora(segs[3]),
                        estilo=None))
    return out


# ------------------------------------------------------------------ La Riviera
def riviera_parse(html: str, page_url: str, today: date) -> list:
    s = soup_of(html)
    out = []
    for art in s.select("article.act-post"):
        h = art.select_one("h2.entry-title")
        segs = [clean(x) for x in art.get_text("\n", strip=True).split("\n") if clean(x)]
        f = next((find_fecha(x, today) for x in segs if re.search(r"\d{4}", x) and find_fecha(x, today)), None)
        if not h or not f:
            continue
        hora = None
        for x in segs:
            m = re.fullmatch(r"(?i)(\d{1,2}):(\d{2})\s*(am|pm)", x)
            if m:
                hh = int(m.group(1)) % 12 + (12 if m.group(3).lower() == "pm" else 0)
                hora = f"{hh:02d}:{m.group(2)}"
                break
        titulo = re.sub(r"(?i)\s*\((sold out|segunda fecha|nueva fecha|[^)]*fecha)\)", "", text(h))
        a = h.find("a", href=True)
        out.append(make(f[0], titulo, a["href"] if a else page_url, sala="La Riviera", ciudad="Madrid", hora=hora))
    return out


def riviera(ctx: Ctx):
    """Por la API de The Events Calendar: su página solo enseña los 50 primeros (103 el 2/1/2027). Un "(Cambio de
    Sala)" ya no es aquí: "Cariño (Cambio de Sala)" pasó a La Sala del Movistar Arena."""
    yield from _tribe("https://salariviera.com/", "La Riviera", fuera=r"(?i)\(\s*cambio de sala")(ctx)


# ------------------------------------------------------------------ Fun House (tarjetas)
def funhouse_parse(html: str, page_url: str, today: date) -> list:
    s = soup_of(html)
    out = []
    for c in s.select(".card-body"):
        h = c.find(["h1", "h2", "h3", "h5"])
        segs = [clean(x) for x in c.get_text("\n", strip=True).split("\n") if clean(x)]
        f = find_fecha(segs[0], today) if segs else None
        if not h or not f:
            continue
        a = h.find("a", href=True)
        out.append(make(f[0], text(h), urljoin(page_url, a["href"]) if a else page_url, sala="Fun House",
                        ciudad="Madrid", hora=parse_hora(segs[0])))
    return out


# ------------------------------------------------------------------ Moby Dick (bloques TÍTULO | FECHA HORA | PRECIO)
def mobydick_parse(html: str, page_url: str, today: date) -> list:
    out = secuencia(html, page_url, today, orden="antes", sala="Moby Dick Club")
    for e in out:
        e.artista = re.sub(r"\s*\.$", "", e.artista)
    return out


MOBYDICK = "https://www.mobydickclub.com/programacion.php"


def mobydick_programa(html: str, page_url: str, today: date) -> list:
    """Programación completa (la portada solo enseña 6): un #grupoconcierto por concierto, con el ciclo
    (.conciertopresenta), el artista (.conciertotitulo), "SÁBADO 2 de ENERO. 19h." y el precio. El año va en el
    nombre de la página del concierto ("lachicadeayer2enero2027.php")."""
    out = []
    for g in soup_of(html).select("#grupoconcierto"):
        a = g.select_one("a.conciertotitulo[href]")
        fecha_txt = text(g.select_one(".conciertofecha"))
        if not a or not fecha_txt:
            continue
        anio = re.search(r"(20\d\d)\.php", a["href"])
        f = parse_fecha_texto(fecha_txt, today, int(anio.group(1)) if anio else None)
        titulo = clean(re.sub(r"\s*\.$", "", text(a)))
        if not f or not titulo:
            continue
        mh = re.search(r"(\d{1,2})(?:[:.](\d\d))?\s*h\b", fecha_txt)
        mp = re.search(r"(?i)anticipada[^:]*:\s*(\d+(?:[.,]\d+)?)\s*€", text(g.select_one(".conciertoprecio")))
        compra = g.select_one("a.botonentradas[href^=http]")
        img = g.select_one("img[src]")
        ciclo = text(g.select_one(".conciertopresenta"))
        out.append(make(f, titulo, urljoin(page_url, a["href"]), sala="Moby Dick Club", ciudad="Madrid",
                        hora=f"{int(mh.group(1)):02d}:{mh.group(2) or '00'}" if mh else None,
                        precio=f"{mp.group(1)} € anticipada" if mp else None,
                        entradas=compra["href"] if compra else None,
                        imagen=urljoin(page_url, img["src"]) if img else None,
                        nota=f"Anunciado como: {ciclo} {titulo}" if ciclo else None))
    return out


# ------------------------------------------------------------------ La Nueva Cubierta (Leganés)
def cubierta_parse(html: str, page_url: str, today: date) -> list:
    s = soup_of(html)
    out, seen = [], set()
    for h in s.find_all(["h2", "h3", "h4"]):
        a = h.find("a", href=True)
        if not a or not re.search(r"lanuevacubierta\.com/", a["href"]):
            continue
        box = h.find_parent(["article", "div"])
        for _ in range(4):
            if box is not None and re.search(rf"(?i){_MES}\s+\d{{1,2}},\s*20\d\d", box.get_text(" ")):
                break
            box = box.parent if box is not None else None
        if box is None:
            continue
        m = re.search(rf"(?i)({_MES})\s+(\d{{1,2}}),\s*(20\d\d)", box.get_text(" "))
        f = parse_fecha_texto(f"{m.group(2)} {m.group(1)} {m.group(3)}", today) if m else None
        if not f or (a["href"], f) in seen:
            continue
        seen.add((a["href"], f))
        titulo = re.sub(r"(?i)\s+(madrid|leganes|leganés)?\s*20\d\d$", "", text(h))
        if not re.search(r"[A-Za-z]{3}", titulo):
            continue
        out.append(make(f, titulo, a["href"], sala="La Nueva Cubierta", ciudad="Leganés"))
    return out


# ------------------------------------------------------------------ Sala Clamores
# Su calendario (Webflow, rehecho en sept-2026): por concierto, el día, el mes en inglés, la hora, el precio
# ("12€ + G.G.") y el título con el estilo entre paréntesis ("Manu Míguez (Folk)"). Las noches de "Clamores Dance
# Club" son sesiones de DJ, no conciertos.
_MESES_EN = {m: i for i, m in enumerate(("january", "february", "march", "april", "may", "june", "july", "august",
                                         "september", "october", "november", "december"), 1)}


# lo que no es un concierto: sus noches de club (DJ) y de comedia
_CLAMORES_NO = re.compile(r"(?i)dance club|clamores club|comedy|perreo|^baile\b")


def clamores_parse(html: str, page_url: str, today: date) -> list:
    from ..normalize import infer_year
    out = []
    for it in soup_of(html).select(".collection-item-post"):
        a = it.find("a", href=True)
        h2 = it.find("h2")
        dia, mes = it.select_one(".date-component-calendar-2"), it.select_one(".date-component-calendar-3")
        if not (a and h2 and dia and mes):
            continue
        m = _MESES_EN.get(text(mes).strip().lower())
        try:
            d = int(text(dia))
            f = date(infer_year(d, m, today), m, d) if m else None
        except (TypeError, ValueError):
            f = None
        titulo = text(h2)
        if not f or f < today or _CLAMORES_NO.search(titulo):
            continue
        estilo = None
        mt = re.match(r"^(.*?)\s*\(([^()]+)\)\s*$", titulo)
        if mt:
            titulo, estilo = mt.group(1), mt.group(2)
        if estilo and re.search(r"(?i)comedia|humor|mon[oó]logo", estilo):
            continue
        hora = parse_hora(text(it.select_one(".date-component-calendar4")) or "")
        precio = text(it.select_one(".post-heading")) or None
        img = it.find("img")
        out.append(make(f, titulo, urljoin(page_url, a["href"]), sala="Sala Clamores", ciudad="Madrid", hora=hora,
                        precio=precio if precio and re.search(r"\d|free|gratis", precio, re.I) else None,
                        estilo=estilo, imagen=img.get("src") if img else None))
    return out


def clamores(ctx: Ctx):
    """El calendario va por páginas (Webflow: ?e5273e04_page=2…); el parámetro se toma del enlace «Siguiente»."""
    base = url = "https://www.salaclamores.es/calendario"
    for n in range(2, 12):
        html = ctx.get(url)
        yield from clamores_parse(html, base, ctx.today)
        m = re.search(rf'href="(\?[0-9a-f]+_page={n})"', html)
        if not m:
            break
        url = base + m.group(1)


# ------------------------------------------------------------------ Teatro Eslava
# Su página de conciertos (JetEngine): por concierto, un bloque con la fecha ("lunes 26.10.2026"), el título con su
# enlace y el cartel. No da la hora.
def eslava_parse(html: str, page_url: str, today: date) -> list:
    out = []
    for it in soup_of(html).select(".jet-listing-grid__item"):
        fecha = it.select_one(".jet-listing-dynamic-field__content")
        h = it.select_one("h3 a[href], h2 a[href]")
        m = re.search(r"(\d{1,2})\.(\d{1,2})\.(\d{4})", text(fecha) if fecha else "")
        if not (m and h and text(h)):
            continue
        try:
            f = date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
        except ValueError:
            continue
        if f < today:
            continue
        img = it.find("img")
        out.append(make(f, re.sub(r"(?i)\s+en\s+madrid$", "", text(h)), h["href"], sala="Teatro Eslava", ciudad="Madrid",
                        imagen=img.get("src") if img else None))
    return out


# ------------------------------------------------------------------ Palacio Vistalegre
# The Events Calendar: da la hora y todos los conciertos (el carrusel de la portada, leído hasta el 2-1-2027, no daba
# la hora y se dejaba los del mes en curso). El nombre de la gira no es parte del artista: "John Pollón – La Gira
# Láctea – Tour 2026", "Simple Plan «Bigger Than You Think! Europe Tour 2026»", "Leire Martínez – La noche de…".
_GIRA = re.compile(r"\s*(?:[–—-]\s+.*|[·‘’'«“\"]\s*(?:.*\b(?:tour|gira|anniversary)\b.*|[^»]*»))\s*$", re.I)
_VISTALEGRE_NO = r"(?i)freestyle master series"   # competición de improvisación, no un concierto


def vistalegre(ctx: Ctx):
    url = "https://www.palaciovistalegre.com/"
    for pagina in range(1, 11):
        datos = json.loads(ctx.get(f"{url}{TRIBE_API}?per_page=50&page={pagina}&start_date={ctx.today.isoformat()}"
                                   f"&end_date={ctx.horizon.isoformat()}"))
        yield from vistalegre_parse(datos, ctx.today, ctx.horizon)
        if pagina >= int(datos.get("total_pages") or 1):
            break


def vistalegre_parse(datos: dict, hoy: date, horizonte: date) -> list:
    evs = []
    for e in datos.get("events") or []:
        titulo = clean(html_lib.unescape(str(e.get("title") or "")))
        evs.append(dict(e, title=clean(_GIRA.sub("", titulo)) or titulo, categories=[]))   # su categoría es el año
    out = tribe_parse({"events": evs}, _sala_vistalegre, "Madrid", hoy, horizonte, fuera=_VISTALEGRE_NO)
    for e in out:
        if e.hora == "00:00":   # medianoche: es su manera de dejarla sin poner
            e.hora = None
    return out


def _sala_vistalegre(e: dict) -> str:
    v = e.get("venue") or {}
    nombre = v.get("venue", "") if isinstance(v, dict) else ""
    return "Palacio Vistalegre (Sala BlackBox)" if "black" in nombre.lower() else "Palacio Vistalegre"


# ------------------------------------------------------------------ Sala Changó
def chango_parse(html: str, page_url: str, today: date) -> list:
    """Una tarjeta por concierto: nombre, "22 enero 2027" y la hora. La misma página trae debajo los pasados."""
    out = []
    for art in soup_of(html).select("article"):
        h = art.select_one("h3 a[href], h2 a[href]")
        ps = [text(p) for p in art.select("p")]
        f = next((x for x in (parse_fecha_texto(p, today) for p in ps if re.search(r"\b20\d\d$", p)) if x), None)
        if h is None or f is None or f < today or re.search(r"(?i)\bcancelad[oa]\b", text(art)):
            continue
        img, compra = art.find("img"), art.select_one("a.btn[href^=http]")
        out.append(make(f, text(h), urljoin(page_url, h["href"]), sala="Sala Changó", ciudad="Madrid",
                        hora=next((p for p in ps if re.fullmatch(r"\d{2}:\d{2}", p)), None),
                        entradas=compra["href"] if compra else None,
                        imagen=urljoin(page_url, img["src"]) if img and img.get("src") and ".svg" not in img["src"]
                        else None))
    return out


# ------------------------------------------------------------------ Independance Club
# Tienda Shopify: su catálogo entero en JSON. La colección "conciertos" no trae los conciertos tributo de las tardes
# ("TARDEO BRITPOP + OASIS (CONCIERTO TRIBUTO) - SÁBADO 30 ENERO DE 18H A 23:30H"); las fiestas, fuera.
INDEPENDANCE = "https://independanceclub.com/collections/"
_INDE_TRIBUTO = re.compile(r"(?i)\(?\bconcierto\s+(tributo|homenaje)\b[^)]*\)?")
_INDE_DIA = re.compile(r"(?i)\s*-\s*(?:lunes|martes|mi[eé]rcoles|jueves|viernes|s[aá]bado|domingo)\s+(\d{1,2})\s+(?:de\s+)?"
                       r"([a-z]+)(?:\s+de\s+(20\d\d))?(.*)$")


def independance_parse(raw: str, page_url: str, today: date, todos: bool) -> list:
    """`todos`: la colección de conciertos; si no (el catálogo entero), solo los que dicen "concierto tributo"."""
    out = []
    for p in json.loads(raw).get("products") or []:
        t = clean(p.get("title"))
        m, trib = _INDE_DIA.search(t), _INDE_TRIBUTO.search(t)
        if not m or not (todos or trib):
            continue
        f = parse_fecha_texto(f"{m.group(1)} de {m.group(2)} {m.group(3) or ''}", today)
        if not f or f < today:
            continue
        nombre = re.split(r"(?i)\s+-\s+(?=.*\btour\b)", t[: m.start()])[0]
        if trib:
            nombre = clean(t[: trib.start()]).strip(" -")
            partes = re.split(r"\s+[+-]\s+", nombre)
            if re.match(r"(?i)tardeo\b", partes[0]):
                partes = partes[1:]
            nombre = f"Concierto {trib.group(1).lower()} a {', '.join(partes)}" if partes else t[: m.start()]
        h = re.search(r"(?i)a las (\d{1,2})(?:[:.](\d{2}))?\s*h", m.group(4))
        img = (p.get("images") or [{}])[0].get("src")
        out.append(make(f, nombre, f"https://independanceclub.com/products/{p.get('handle')}", split=not trib,
                        sala="Independance Club", ciudad="Madrid", imagen=img,
                        hora=f"{int(h.group(1)):02d}:{h.group(2) or '00'}" if h else None))
    return out


def independance(ctx: Ctx):
    vistos = set()
    for col in ("conciertos", "all"):
        url = f"{INDEPENDANCE}{col}/products.json?limit=250"
        for e in independance_parse(ctx.get(url), url, ctx.today, col == "conciertos"):
            if e.url not in vistos:
                vistos.add(e.url)
                yield e


# ------------------------------------------------------------------ Live Las Ventas
# Su web pinta los eventos con JavaScript, pero los datos están en la API pública de WordPress (su robots.txt lo
# permite todo). Entre lo que llama "Concierto" hay fiestas de tarde con DJ: fuera.
LIVELASVENTAS = "https://www.livelasventas.com/wp-json/wp/v2/evento?per_page=100"
_LLV_NO = re.compile(r"(?i)\bclub\b|\bremember\b|\bdj\b|unreleased|fiesta|festej|tardeo")


def livelasventas_parse(raw: str, page_url: str, today: date) -> list:
    out = []
    for e in json.loads(raw):
        m = e.get("meta") or {}
        nombre = clean(html_lib.unescape((e.get("title") or {}).get("rendered") or ""))
        f = parse_fecha_texto(str(m.get("event_date") or ""), today)
        if not f or f < today or not nombre or _LLV_NO.search(nombre) or \
                not re.match(r"(?i)concierto|festival|$", str(m.get("event_category") or "")):
            continue
        img = m.get("event_poster_url") or m.get("event_image_url")
        compra = str(m.get("event_ticket_url") or "")
        out.append(make(f, nombre, e.get("link") or page_url, sala="Live Las Ventas", ciudad="Madrid",
                        hora=parse_hora(str(m.get("event_time") or "")), imagen=urljoin(page_url, img) if img else None,
                        entradas=compra if compra.startswith("http") else None))
    return out


# ------------------------------------------------------------------ Condeduque
# Centro de cultura del Ayuntamiento: música, teatro, cine, exposiciones… Solo la disciplina Música. El listado da la
# fecha en texto ("Jueves 21 (¡nueva fecha!) y viernes 22 de enero 2027"); la hora y el estilo están en cada ficha.
CONDEDUQUE = "https://www.condeduquemadrid.es/programacion"


def condeduque_fechas(t: str) -> list[date]:
    """Todos los días de la frase. Un rango ("Del 18 de noviembre al 31 de enero") o un mes sin día no dan fecha."""
    t = re.sub(r"\([^)]*\)", " ", clean(t).lower())
    if re.match(r"(del|desde|hasta)\b", t):
        return []
    anio = re.search(r"\b(20\d\d)\b", t)
    out = []
    if anio:
        for dias, mes in re.findall(r"((?:\b\d{1,2}\b[^\d]*?)+?)\s+de\s+([a-z]+)", t):
            if mes in MESES:
                for d in re.findall(r"\b\d{1,2}\b", dias):
                    try:
                        out.append(date(int(anio.group(1)), MESES[mes], int(d)))
                    except ValueError:
                        pass
    return out


def condeduque_parse(html: str, page_url: str, today: date) -> list[dict]:
    out = []
    for n in soup_of(html).select(".type--musica.node--view-mode-teaser"):
        a = n.select_one("h2 a[href]")
        fechas = [f for f in condeduque_fechas(text(n.select_one(".field--name-field-friendly-date"))) if f >= today]
        if a and fechas:
            img = n.find("img")
            out.append({"fechas": fechas, "url": urljoin(page_url, a["href"]),
                        "nombre": clean(re.sub(r",\s*nuevo disco$|\s*«[^»]*»\s*$", "", text(a))),
                        "imagen": urljoin(page_url, img["src"]) if img and img.get("src") else None})
    return out


def condeduque_ficha(html: str) -> dict:
    s = soup_of(html)
    pr = re.sub(r"(?i)^precio\s*", "", text(s.select_one(".field--name-field-price-text")))
    h = re.search(r"(\d{1,2})(?:[.:](\d{2}))?\s*h", text(s.select_one(".field--name-field-timetable")))
    est = re.search(r"\bESTILO\s*\|\s*([^|]{3,60})", s.get_text("|", strip=True))
    return {"hora": f"{int(h.group(1)):02d}:{h.group(2) or '00'}" if h else None,
            "precio": pr.replace(" euros", " €") if re.search(r"\d+ euros?$", pr) else None,
            "estilo": clean(est.group(1)) if est else None}


def condeduque(ctx: Ctx):
    for c in condeduque_parse(ctx.get(CONDEDUQUE), CONDEDUQUE, ctx.today):
        if not any(ctx.in_window(f) for f in c["fechas"]):
            continue
        try:
            d = condeduque_ficha(ctx.get(c["url"]))
        except TiempoAgotado:
            raise
        except Exception as e:  # noqa: BLE001 - sin la ficha falta la hora, no el concierto
            ctx.errors.append(f"{c['url']}: {type(e).__name__}")
            d = {}
        for f in c["fechas"]:
            yield make(f, c["nombre"], c["url"], sala="Centro Cultural Conde Duque", ciudad="Madrid", imagen=c["imagen"],
                       **d)


# ------------------------------------------------------------------ Café Central (jazz)
# Cada concierto es un bloque con su día de inicio y de fin en atributos (data-event-date, data-end-date: las
# residencias de varias noches seguidas), el título, la hora ("8PM & 10PM": dos pases, se toma el primero) y el
# espacio (Café Central Ateneo o el auditorio de La Cátedra).
def _hora_pm(t: str) -> str | None:
    m = re.search(r"(?i)\b(\d{1,2})(?::(\d{2}))?\s*(am|pm)\b", t or "")
    if m:
        h = int(m.group(1)) % 12 + (12 if m.group(3).lower() == "pm" else 0)
        return f"{h:02d}:{m.group(2) or '00'}"
    return parse_hora(t)


def cafecentral_parse(html: str, page_url: str, today: date, horizonte: date | None = None) -> list:
    out = []
    horizonte = horizonte or today + timedelta(days=150)
    for it in soup_of(html).select(".event-item[data-event-date]"):
        try:
            d1 = date.fromisoformat(it["data-event-date"])
            d2 = date.fromisoformat(it.get("data-end-date") or it["data-event-date"])
        except ValueError:
            continue
        h2 = it.find("h2")
        a = it.find("a", href=True)
        if not h2 or not text(h2):
            continue
        datos = [text(sp) for sp in it.select("span")]
        hora = next((_hora_pm(x) for x in datos if _hora_pm(x)), None)
        sala = "La Cátedra" if any(re.search(r"(?i)c[aá]tedra", x) for x in datos) else "Café Central Ateneo"
        img = it.find("img")
        for i in range(min((d2 - d1).days, 6) + 1):  # residencia: una por noche (como mucho una semana)
            f = d1 + timedelta(days=i)
            if today <= f <= horizonte:
                out.append(make(f, text(h2), urljoin(page_url, a["href"]) if a else page_url, split=False,
                                sala=sala, ciudad="Madrid", hora=hora, estilo="Jazz",
                                imagen=urljoin(page_url, img["src"]) if img and img.get("src") else None))
    return out


# ------------------------------------------------------------------ salas con The Events Calendar (WordPress)
# Muchas salas publican su agenda con este plugin, que tiene una API pública de eventos: fecha y hora, título,
# enlace, precio, categorías e imagen, sin tener que entender el diseño de la página. Lo que la sala marca como
# fiesta o sesión de DJ ("Clubbing") no es un concierto. "Matasuegras – Tributo Pop-Rock": el artista y, aparte,
# lo que es (la etiqueta de estilo).
TRIBE_API = "wp-json/tribe/events/v1/events"
TRIBE_NO = re.compile(r"(?i)^(clubbing|club|fiesta|fiestas|dj|djs|sesi[oó]n(es)? dj|literatura|cine|teatro|humor|"
                      r"monólogos?|talleres?|exposici[oó]n(es)?)$")
# el estilo entre paréntesis o tras " · " en el título: "ALBERTO BALLESTEROS (Pop · Rock · Folk)", "MUXU (Pop Rock) +
# MONKEY MOON (Punk Rock)" (se toma el del cabeza de cartel), "JUAN ZELADA · Soul / Funk / R&B". "(ARG)" y otros
# códigos de país de 2-3 letras no son estilos
_TRIBE_PAREN = re.compile(r"\s*\(([^()]{4,})\)")
_TRIBE_PUNTO = re.compile(r"^(.+?)\s+·\s+(.+)$")
_TRIBE_PRIVADO = re.compile(r"(?i)^(evento privado|cerrado|alquiler|celebra tu evento)")
_RAIZ_GENERO = re.compile(r"(?i)core|rock|pop|punk|metal|jazz|blues|soul|funk|folk|flamenc|rumba|cumbia|salsa|trap|"
                          r"rap\b|hip|reggae|ska\b|indie|electr|techno|house|tango|bolero|fado|swing|gospel|grunge|"
                          r"country|bluegrass|cantautor|bullerengue|son\b|samba|bossa|afro|latin|world|cl[aá]sic")


def _es_genero(texto: str) -> bool:
    from ..clasificar import categoria_de
    return bool(categoria_de(texto) or _RAIZ_GENERO.search(texto))


_TRIBE_COLA = re.compile(r"\s+[–—-]\s+((?:tributo|versiones|homenaje|covers?)\b.*)$", re.I)


def _tribe_precio(e: dict) -> str | None:
    vals = []
    for v in (e.get("cost_details") or {}).get("values") or []:
        try:
            vals.append(float(str(v).replace(",", ".")))
        except ValueError:
            pass
    if not vals:
        vals = [float(x.replace(",", ".")) for x in re.findall(r"\d+(?:[.,]\d+)?", str(e.get("cost") or ""))
                if float(x.replace(",", ".")) < 500]
    if not vals:
        return "Gratis" if re.search(r"(?i)libre|gratis|gratuit", str(e.get("cost") or "")) else None
    a, b = min(vals), max(vals)
    f = lambda x: f"{x:g}".replace(".", ",")  # noqa: E731
    return f"{f(a)} €" if a == b else f"{f(a)}-{f(b)} €"


def tribe_parse(datos: dict, sala, ciudad: str, hoy: date, horizonte: date, solo: str | None = None,
                fuera: str | None = None) -> list:
    """`solo`: categoría que deben tener (Café La Palma marca así los conciertos; el resto son fiestas, alquiler
    del local…). `sala`: el nombre, o una función que lo saca de cada evento (Revi: Revi Live o Revi Space)."""
    out = []
    for e in (datos or {}).get("events") or []:
        m = re.match(r"(\d{4})-(\d{2})-(\d{2})(?: (\d{2}):(\d{2}))?", str(e.get("start_date") or ""))
        if not m:
            continue
        f = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        if not (hoy <= f <= horizonte):
            continue
        cats = [clean(html_lib.unescape(c.get("name") or "")) for c in e.get("categories") or [] if c.get("name")]
        if cats and all(TRIBE_NO.match(c) for c in cats):
            continue
        if solo and not any(re.match(solo, c, re.I) for c in cats):
            continue
        titulo = clean(html_lib.unescape(re.sub(r"<[^>]+>", " ", str(e.get("title") or ""))))
        if not titulo or _TRIBE_PRIVADO.match(titulo) or (fuera and re.search(fuera, titulo)):
            continue
        estilos = [c for c in cats if not TRIBE_NO.match(c) and not re.match(r"(?i)^conciertos?$", c)]
        parens = _TRIBE_PAREN.findall(titulo)
        if parens:
            titulo = clean(_TRIBE_PAREN.sub("", titulo))
            # solo si nombra un género: "(Chile)", "(Berlín)" o "(Feat: Chipper Cooke)" no son estilos
            cand = re.sub(r"\s*[·/]\s*", ", ", parens[0])
            if not estilos and _es_genero(cand):
                estilos = [cand]
        else:
            mp = _TRIBE_PUNTO.match(titulo)
            if mp and not estilos:
                titulo, estilos = mp.group(1), [re.sub(r"\s*[·/]\s*", ", ", mp.group(2))]
        mc = _TRIBE_COLA.search(titulo)
        if mc:
            titulo, estilos = titulo[: mc.start()], [mc.group(1)] + estilos
        hora = f"{m.group(4)}:{m.group(5)}" if m.group(4) and not e.get("all_day") else None
        img = (e.get("image") or {}).get("url") if isinstance(e.get("image"), dict) else None
        out.append(make(f, titulo, str(e.get("url") or ""), sala=sala(e) if callable(sala) else sala, ciudad=ciudad,
                        hora=hora,
                        precio=_tribe_precio(e), estilo=", ".join(dict.fromkeys(estilos)) or None, imagen=img))
    return out


def _sala_revi(e: dict) -> str:
    v = e.get("venue") or {}
    nombre = v.get("venue", "") if isinstance(v, dict) else ""
    return "Revi Space" if "space" in nombre.lower() else "Revi Live"


def _siroco(ctx: Ctx):
    """Su agenda (desde noviembre de 2026 en /agenda/, por páginas: ?pagina=2…)."""
    url = "https://siroco.es/agenda/"
    for n in range(1, 9):
        html = ctx.get(url if n == 1 else f"{url}?pagina={n}")
        evs = siroco_parse(html, url, ctx.today)
        yield from evs
        if f"pagina={n + 1}" not in html:
            break


def _revi(ctx: Ctx):
    url = "https://conciertos.revi.live/"
    vistos = set()
    for e in revi_parse(ctx.get(url), url, ctx.today):
        vistos.add(e.fecha)
        yield e
    try:
        for e in _tribe(url, _sala_revi)(ctx):
            if e.fecha not in vistos:   # el mismo día ya viene de la portada
                yield e
    except Exception as ex:  # noqa: BLE001 - el calendario es lo de menos: la portada ya se ha leído
        ctx.errors.append(f"calendario de Revi: {type(ex).__name__}: {str(ex)[:120]}")


def _tribe(base: str, sala, ciudad: str = "Madrid", solo: str | None = None, fuera: str | None = None):
    def run(ctx: Ctx):
        pagina = 1
        while pagina <= 10:
            url = (f"{base}{TRIBE_API}?per_page=50&page={pagina}&start_date={ctx.today.isoformat()}"
                   f"&end_date={ctx.horizon.isoformat()}")
            datos = json.loads(ctx.get(url))
            yield from tribe_parse(datos, sala, ciudad, ctx.today, ctx.horizon, solo, fuera)
            if pagina >= int(datos.get("total_pages") or 1):
                break
            pagina += 1
    return run


# ------------------------------------------------------------------ TicketAndRoll
# Ticketera de salas pequeñas. Su listado general (/eventos, de 6 en 6 con ?eventos=N, por orden de fecha) trae cada
# concierto en JSON-LD (fecha y hora, sala, municipio, precio) y en una tarjeta con la categoría y el enlace. Hasta el
# 2-1-2027 se leían solo las páginas de tres salas, y de ellas solo los 6 primeros conciertos.
TICKETANDROLL = "https://ticketandroll.com/eventos"
_TAR_NO = re.compile(r"(?i)comedia|mon[oó]logo|poes[ií]a|teatro|clubbing|danza|cine|deporte")
_TAR_SALAS = {"hangar 48": "Hangar 48", "el rincon del arte nuevo": "Rincón del Arte Nuevo",
              "jazzville cafe": "Jazzville", "cien por cien": "Sala Cien por Cien",
              "sala cien por cien": "Sala Cien por Cien", "hostel complutum": "Complutum Cabaret",
              "ego events": "Sala Ego", "sala ego events": "Sala Ego", "the one beer": "The One Beer Factory",
              "the one beer factory": "The One Beer Factory", "club ayala 120 by la caverna": "Club Ayala 120",
              "sala ayala 120": "Club Ayala 120", "funhouse": "Fun House", "fun house": "Fun House",
              "bellepop": "BellePop", "babel torrelodones": "Babel Torrelodones", "monkey rock": "Monkey Rock"}
_TAR_RELLENO = re.compile(r"(?i)homenaje|\bnoche\b|versiones|ac[uú]stico\.|directo|incre[ií]ble|sesi[oó]n|\bbanda excep|"
                          r"\bvs\b|#|¡|presentaci[oó]n|20\d\d|en concierto|^cl[aá]sicos|^una |jam de")


def ticketandroll_nombre(titulo: str, lugar: str, grupos: list[str]) -> str:
    """"THE VELVET HANDS en Hangar 48" → THE VELVET HANDS. Si el título no es el nombre de quien toca ("'LA CANTINA' en
    Camping Osuna", "Una noche de Robe y Extremoduro · Mayéutica + Ama…"), los grupos que da la propia ficha."""
    from ..normalize import norm
    t = clean(html_lib.unescape(titulo or ""))
    t = re.sub(r"(?i)^concierto\s+(?:presentaci[oó]n\s+(?:del?\s+)?nuevo\s+disco\s+de\s+|de\s+)?(?!ben[eé]fico)", "", t)
    nucleo = [w for w in norm(lugar).split() if w not in ("sala", "el", "la", "cafe", "club", "de", "the", "hostel", "by")]
    # el corte: " en …", " - …", " | …", " · …" o " Sala …" seguido de la sala, de Madrid o de una fecha
    for m in re.finditer(r"(?i)\s+(?:en|@)\s+|\s+[-–|·]\s*|\.\s+|\s+(?=sala\b)", t):
        resto = norm(t[m.end():])
        if m.start() and (re.match(r"(?:(?:la|el|los|club|cafe|sala)\s+)*(?:madrid|sala|camping|complutum|javille|juglar|"
                                   r"san sebastian|concierto madrid|\d{1,2} de )\b", resto)
                          or (nucleo and re.match(rf"(?:(?:la|el|the|club|cafe|sala)\s+)*{re.escape(nucleo[0])}\b", resto))):
            t = t[: m.start()]
            break
    t = re.sub(r"(?i)\s+[-–|·]\s*(?:presentaci[oó]n|rock urbano|viernes edition|en$).*$|"
               r"\s+el (?:lunes|martes|mi[eé]rcoles|jueves|viernes|s[aá]bado|domingo)\s+\d.*$", "", t)
    t = clean(re.sub(r"(?i)\s+en (?:concierto|ac[uú]stico)$|^[¡'\"]+|[!'\"]+$", "", t).strip(" -–|·."))
    grupos = [clean(g).rstrip(". ") for g in grupos if clean(g) and not re.match(r"(?i)(tributo|sanse)$", clean(g))]
    if grupos and re.search(r"(?i)ben[eé]fic|solidari", t):   # el nombre del acto, y quién toca
        return f"{t} + {' + '.join(grupos)}"
    if grupos:
        nombra = any(w in norm(t).split() for g in grupos for w in norm(g).split() if len(w) > 2)
        if not nombra or len(t) > 45 or _TAR_RELLENO.search(t):
            return " + ".join(grupos)
    elif re.match(r"(?i)tardenoche", t) and "·" in titulo:   # "TARDENOCHE DE MÚSICA… · OIGO VOCES & CHUCHY…"
        return clean(titulo.rsplit("·", 1)[1])
    return t


def ticketandroll_parse(html: str, page_url: str, today: date) -> tuple[list, date | None]:
    """Los conciertos de la Comunidad de Madrid de una página y la última fecha que trae (para saber cuándo parar)."""
    from ..normalize import norm
    s = soup_of(html)
    fichas: dict[str, tuple[str, str]] = {}
    for a in s.select("a[href*='/evento/']"):
        caja = a.find_parent("div", class_="p-5")
        h2 = caja.select_one("h2") if caja else None
        if h2 is not None:
            fichas.setdefault(text(h2), (text(caja.select_one("p.italic")), a["href"]))
    out, ultima = [], None
    for ev in jsonld_events(s):
        r = ld_to_raw(ev, today, page_url, use_performers=False, split=False)
        if not r:
            continue
        ultima = max(ultima or r.fecha, r.fecha)
        muni = municipio(r.ciudad or "")
        cat, url = fichas.get(clean(ev.get("name")), ("", page_url))
        if not muni or r.fecha < today or (_TAR_NO.search(cat) and "oncierto" not in cat):
            continue
        perf = ev.get("performer")
        grupos = [g.get("name") or "" for g in (perf if isinstance(perf, list) else [perf]) if isinstance(g, dict)]
        nombre = ticketandroll_nombre(ev.get("name") or "", r.sala, grupos)
        estilos = [c for c in re.split(r"\s*,\s*", cat) if c and not re.match(r"(?i)concierto|festival|fiestas|otros|poes", c)]
        if not nombre:
            continue
        out.append(make(r.fecha, nombre, url, sala=_TAR_SALAS.get(norm(r.sala), r.sala), ciudad=muni, hora=r.hora,
                        precio=r.precio, imagen=r.imagen, entradas=url if url != page_url else None,
                        estilo=", ".join(estilos) if 0 < len(estilos) <= 3 else None))
    return out, ultima


def ticketandroll(ctx: Ctx):
    vistos = set()
    for n in range(1, 201):
        html = ctx.get(f"{TICKETANDROLL}?eventos={n}")
        evs, ultima = ticketandroll_parse(html, TICKETANDROLL, ctx.today)
        for e in evs:
            k = (e.fecha, e.hora, e.artista.lower(), e.sala)
            if k not in vistos:
                vistos.add(k)
                yield e
        if f"gotoPage({n + 1}" not in html or (ultima and ultima > ctx.horizon):
            break


# Páginas de organizador de entradas.conciertos.club: salas que venden ahí y cuya web no se puede leer
# (Café Berlín solo publica carteles; El Despertar, robots.txt; Intruso y Moe, JavaScript). La propia sala es quien
# publica cada concierto ("Organizado por …"). Los de "Varias fechas" se leen en su página (una por sesión).
CCLUB = "https://entradas.conciertos.club/es/organizers/"
CCLUB_ORG = {"cafe-berlin": "Café Berlín"}
_MES_CORTO = {"ene": 1, "feb": 2, "mar": 3, "abr": 4, "may": 5, "jun": 6, "jul": 7, "ago": 8, "sep": 9, "sept": 9,
              "oct": 10, "nov": 11, "dic": 12}


def _fecha_sin_anio(dia: int, mes: int, today: date) -> date | None:
    """El año de una fecha sin año: la próxima vez que cae (las agendas no listan conciertos de hace meses)."""
    try:
        f = date(today.year, mes, dia)
    except ValueError:
        return None
    if f < today - timedelta(days=31):
        f = date(today.year + 1, mes, dia)
    return f


def cclub_parse(html: str, page_url: str, today: date, sala: str) -> tuple[list, list[str]]:
    """Tarjetas de la página de un organizador. Devuelve (conciertos, enlaces de los de "Varias fechas")."""
    from ..normalize import norm
    sp = soup_of(html)
    out, varias = [], []
    ns = norm(sala)
    for a in sp.select("a.event-card[href]"):
        url = urljoin(page_url, a["href"])
        titulo = text(a.select_one(".event-title")) or clean(a.get("title"))
        lugar = text(a.select_one(".event-venue"))
        if lugar and ns and ns not in norm(lugar):
            continue  # el organizador también vende conciertos en otras salas: esos no son de esta sala
        fd = a.select_one(".date")
        m = re.match(r"(\d{1,2})\s+([a-z]+)", text(fd).lower())
        if not m:
            if fd is not None and "varias" in text(fd).lower():
                varias.append(url)
            continue
        f = _fecha_sin_anio(int(m.group(1)), _MES_CORTO.get(m.group(2)[:4], _MES_CORTO.get(m.group(2)[:3], 0)), today)
        if not f or f < today:
            continue
        precio = re.sub(r"(?i)^desde\s*", "desde ", text(a.select_one(".price"))) or None
        out.append(make(f, _titulo_sin_sala(titulo, ns), url, sala=sala, ciudad="Madrid", precio=precio))
    return out, varias


def _titulo_sin_sala(titulo: str, ns: str) -> str:
    from ..normalize import norm
    t = re.sub(r"(?i)\s+(?:en|@)\s+(?:el\s+|la\s+)?(.+)$",
               lambda m: "" if ns and (norm(m.group(1)).startswith(ns) or ns in norm(m.group(1))) else m.group(0), titulo)
    return clean(re.sub(r"\s*[-–]\s*$", "", t))


def cclub_evento_parse(html: str, page_url: str, today: date, sala: str) -> list:
    """Página de un concierto de entradas.conciertos.club: cada sesión con su fecha (d.m.aaaa) y hora."""
    from ..normalize import norm
    sp = soup_of(html)
    titulo = _titulo_sin_sala(text(sp.select_one("h1")), norm(sala))
    out = []
    for el in sp.find_all(string=re.compile(r"^\s*\d{1,2}\.\d{1,2}\.\d{4}\s*$")):
        d, mth, y = map(int, el.strip().split("."))
        try:
            f = date(y, mth, d)
        except ValueError:
            continue
        hora = None
        sig = el.find_parent("span")
        nxt = sig.find_next(string=re.compile(r"^\s*\d{1,2}:\d{2}\s*$")) if sig else None
        if nxt:
            hora = nxt.strip()
        if f >= today and titulo:
            out.append(make(f, titulo, page_url, sala=sala, ciudad="Madrid", hora=hora))
    return list({(e.fecha, e.hora): e for e in out}.values())


def cclub(ctx: Ctx):
    for slug, sala in CCLUB_ORG.items():
        url = CCLUB + slug
        try:
            evs, varias = cclub_parse(ctx.get(url), url, ctx.today, sala)
            yield from evs
            for u in varias:
                yield from cclub_evento_parse(ctx.get(u), u, ctx.today, sala)
        except TiempoAgotado:
            raise
        except Exception as e:  # noqa: BLE001
            ctx.errors.append(f"{url}: {type(e).__name__}")


# Intruso y Moe: la misma plataforma, que pinta la agenda con JavaScript (el HTML llega vacío). Con un navegador real
# (sus webs no tienen robots.txt: se permite) cada concierto es un enlace "#/evento/ID/AAAA-MM-DD/NOMBRE"; Intruso pone
# la hora delante del nombre ("21:30 THE CLAMS").
SALAS_JS = {"https://intrusobar.com/#/eventos": "Intruso Bar", "https://intrusobar.com/": "Intruso Bar",
            "https://moeclub.com/": "Moe"}
# Intruso: "#/evento/12/2027-01-09/SKALONE"; Moe, desde finales de 2026, sin la almohadilla: "/evento/1800/2027-01-02/…"
_EVENTO_JS = re.compile(r"/evento/\d+/(\d{4}-\d{2}-\d{2})/([^/?#]+)")
_NO_MUSICA = re.compile(r"(?i)\b(poetry|slam|poes[ií]a|mon[oó]logos?|comedia|stand.?up|impro|tardeo|karaoke|dj)\b")


def salas_js_parse(html: str, page_url: str, today: date, sala: str) -> list:
    from urllib.parse import unquote
    out = {}
    for a in soup_of(html).select("a[href]"):
        m = _EVENTO_JS.search(a["href"])
        if not m:
            continue
        f = date.fromisoformat(m.group(1))
        t = text(a)
        hora = None
        mh = re.match(r"(\d{1,2}:\d{2})\s+(.+)", t)
        if mh:
            hora, t = mh.group(1), mh.group(2)
        if re.fullmatch(r"(?i)ver m[aá]s|m[aá]s info(rmaci[oó]n)?|comprar|entradas|info", t.strip()):
            t = ""  # enlace secundario del mismo concierto: el nombre sale de la dirección
        nombre = clean(t) or clean(unquote(m.group(2)).replace("-", " "))
        nombre = clean(re.sub(r"(?i)\s*[-–|]?\s*(entradas agotadas|sold out|agotad[oa]s?)$", "", nombre))
        if f < today or not nombre or _NO_MUSICA.search(nombre):
            continue
        clave = (f, nombre.lower())
        if clave not in out or (hora and not out[clave].hora):
            out[clave] = make(f, nombre, urljoin(page_url, a["href"]), sala=sala, ciudad="Madrid", hora=hora)
    return list(out.values())


def salas_js(ctx: Ctx):
    vistos = set()
    for url, sala in SALAS_JS.items():
        try:
            for e in salas_js_parse(ctx.render(url), url, ctx.today, sala):
                if (e.fecha, e.artista.lower(), sala) not in vistos:
                    vistos.add((e.fecha, e.artista.lower(), sala))
                    yield e
        except TiempoAgotado:
            raise
        except Exception as e:  # noqa: BLE001
            ctx.errors.append(f"{url}: {type(e).__name__}: {str(e)[:120]}")


# ------------------------------------------------------------------ Teatro Circo Price (Madrid Destino)
# Programación en tarjetas (categoría, día y mes sin año, título y enlace de compra) por páginas (?page=1…). La ficha
# de cada espectáculo trae en JSON-LD el inicio y el fin con año. Solo la categoría "Música". Si es un rango (varias
# funciones), la web no dice qué días: se da la primera fecha y se avisa en la nota. Su JSON-LD lleva como hora la de
# creación de la ficha ("09:50:45"): la hora no se usa.
PRICE = "https://www.teatrocircoprice.es/programacion"


def price_tarjetas(html: str, page_url: str) -> list[dict]:
    s = soup_of(html)
    out = []
    for row in s.select(".views-row"):
        a = row.select_one(".field-name-node-title a[href]")
        tag = text(row.select_one(".field-name-field-tags .tag"))
        if not a:
            continue
        compra = row.select_one(".field-name-field-ticketing-links a[href]")
        img = row.select_one("img[src]")
        out.append({"titulo": clean(text(a)), "url": urljoin(page_url, a["href"]), "categoria": clean(tag),
                    "entradas": compra["href"] if compra else None,
                    "imagen": urljoin(page_url, img["src"]) if img else None})
    return out


def price_ficha(html: str) -> tuple[date | None, date | None]:
    for ev in jsonld_events(soup_of(html)):
        ini, fin = (re.match(r"(\d{4})-(\d\d)-(\d\d)", str(ev.get(k) or "")) for k in ("startDate", "endDate"))
        if ini:
            f0 = date(int(ini.group(1)), int(ini.group(2)), int(ini.group(3)))
            f1 = date(int(fin.group(1)), int(fin.group(2)), int(fin.group(3))) if fin else None
            return f0, f1
    return None, None


def price(ctx: Ctx):
    for n in range(12):
        url = PRICE if n == 0 else f"{PRICE}?page={n}"
        html = ctx.get(url)
        for t in price_tarjetas(html, url):
            if t["categoria"].lower() != "música":
                continue
            f0, f1 = price_ficha(ctx.get(t["url"]))
            if not f0 or (f1 or f0) < ctx.today:
                continue
            varias = f1 and f1 > f0
            nota = (f"Varias funciones, la primera el {f0.day}/{f0.month} y la última el {f1.day}/{f1.month}; la web "
                    "no dice si hay más entre medias.") if varias and (f1 - f0).days > 1 else None
            for f in ([f0, f1] if varias else [f0]):   # el primer día y el último son seguro funciones
                if f >= ctx.today:
                    yield make(f, t["titulo"], t["url"], sala="Teatro Circo Price", ciudad="Madrid",
                               entradas=t["entradas"], imagen=t["imagen"], nota=nota)
        if f"page={n + 1}" not in html:
            break


# ------------------------------------------------------------------ registro de salas
def _sec(url, sala, ciudad="Madrid", **kw):
    def run(ctx: Ctx):
        yield from secuencia(ctx.get(url), url, ctx.today, sala=sala, ciudad=ciudad, **kw)
    return run


def _one(url, fn):
    def run(ctx: Ctx):
        yield from fn(ctx.get(url), url, ctx.today)
    return run


PARSERS = {
    "gruta77": _one("https://gruta77.com/events/", gruta77_parse),
    "movistar": movistar,
    "riviera": riviera,
    "nazca": _sec("https://www.salanazcaconciertos.com/conciertos", "Sala Nazca"),
    "wagon": _sec("https://www.wagon.live/", "Sala Wagon"),
    # entre el 24 y el 31/10/2026 su agenda estuvo en The Events Calendar; desde noviembre vuelve a estar solo en la
    # portada (el calendario se quedó en el 31/10). Se leen las dos: lo del calendario, si vuelve a tenerlo, suma
    "revi": _revi,
    "chango": _one("https://www.salachango.es/conciertos", chango_parse),   # la portada solo enseña los 3-4 próximos
    "salabut": _sec("https://www.salabut.es/agenda-conciertos/", "Sala But"),
    "elsol": _one(ELSOL, elsol_ics),
    "villanos": _one("https://salavillanos.es/agenda/", villanos_parse),
    "livelasventas": _one(LIVELASVENTAS, livelasventas_parse),
    "condeduque": condeduque,
    "rockville": _one("https://rockville.es/programacion/", rockville_parse),
    "funhouse": _one("https://www.funhousemusicbar.com/conciertos/", funhouse_parse),
    "wurlitzer": _one("https://wurlitzerballroom.com/agenda", wurlitzer_parse),
    "honky": _one("https://clubhonky.com/programacion/", honky_parse),
    "silikona": _one("https://silikona.es/", silikona_parse),
    "clamores": clamores,
    "price": price,
    "siroco": _siroco,
    # Wix: la agenda va en los datos del widget de eventos (estaba descartada por "sin fechas legibles en el HTML")
    "rocklab": _one("https://www.therocklab.es/eventosrocklab",
                    lambda h, u, d: wix_eventos_parse(h, u, d, sala="The RockLab", ciudad="Coslada")),
    "mobydick": _one(MOBYDICK, mobydick_programa),
    "independance": independance,
    "salab": _sec("https://www.salabmadrid.com/conciertos/", "Sala B"),   # la portada solo enseña 3
    "nuevacubierta": _one("https://lanuevacubierta.com/eventos/", cubierta_parse),
    "vistalegre": vistalegre,
    "eslava": _one("https://teatroeslava.com/conciertos/", eslava_parse),
    "cafecentral": lambda ctx: cafecentral_parse(ctx.get("https://cafecentralmadrid.com/programacion/"),
                                                 "https://cafecentralmadrid.com/programacion/", ctx.today, ctx.horizon),
    "elperroclub": _tribe("https://elperroclub.es/", "El Perro Club", solo=r"conciertos?$"),
    "tempo": _tribe("https://tempoclub.es/", "Tempo Audiophile Club", solo=r"conciertos?$"),
    "cafelapalma": _tribe("https://cafelapalma.com/", "Café La Palma", solo=r"conciertos?$"),
    "cadillac": _tribe("https://cadillacsolitario.com/", "Cadillac Solitario"),
    "dimequemequieres": _tribe("https://conciertos.dimequemequieresbardecopas.com/", "Dime que me Quieres"),
}


# Café Berlín: su programa (berlincafe.es/programas/) en HTML normal. Cada concierto es un <article> con el día ("07"),
# el mes ("Oct", sin año), el nombre, la hora y el precio ("20:00 · Entradas desde: 14€") y el enlace de compra (su
# ticketera o DICE). Las sesiones de "Berlín Club" (DJ de madrugada) no se toman.
BERLIN = "https://berlincafe.es/programas/"


def berlin_parse(html: str, page_url: str, today: date) -> list:
    out = []
    for art in soup_of(html).select("article.programas-lista-programa"):
        cont = art.find_parent(class_="isotope-item")
        clases = set(cont.get("class") or []) if cont else set()
        if "berlin-club" in clases and "cafe-berlin" not in clases:
            continue
        dia = text(art.select_one(".evento-fecha-dia"))
        mes = MESES.get(text(art.select_one(".evento-fecha-mes")).lower().strip(". "))
        nombre = clean(text(art.select_one("h2")))
        if not (dia.isdigit() and mes and nombre):
            continue
        try:
            f = date(today.year, mes, int(dia))
            if f < today - timedelta(days=60):  # sin año: diciembre → enero es del año siguiente
                f = date(today.year + 1, mes, int(dia))
        except ValueError:
            continue
        if f < today:
            continue
        info = art.select_one("h5")
        info_t = info.get_text(" ", strip=True) if info else ""
        precio = re.search(r"(\d+(?:[.,]\d+)?)\s*€", info_t)
        enlace = art.select_one("a[href*='/programa/']")
        compra = art.select_one("a.btn-entradas[href]")
        e = make(f, nombre, urljoin(page_url, enlace["href"]) if enlace else page_url, sala="Café Berlín", ciudad="Madrid",
                 hora=parse_hora(info_t), precio=f"{precio.group(1)} €" if precio else None, split=False)
        if compra and compra["href"].startswith("http"):
            e.entradas = compra["href"]
        out.append(e)
    # el mismo concierto en dos pases ("19:00" y "21:30"): uno, con la primera hora y los pases en la nota
    por_dia: dict[tuple, list] = {}
    for e in out:
        por_dia.setdefault((e.fecha, e.artista.lower()), []).append(e)
    unidos = []
    for evs in por_dia.values():
        e = evs[0]
        horas = sorted({x.hora for x in evs if x.hora})
        if len(horas) > 1:
            e.hora = horas[0]
            e.nota = f"Varios pases: {', '.join(horas)}."
        unidos.append(e)
    return unidos


def berlin(ctx: Ctx):
    yield from berlin_parse(ctx.get(BERLIN), BERLIN, ctx.today)

