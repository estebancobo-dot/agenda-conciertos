"""Promotoras, ciclos y ticketeras con su propia agenda: Inverfest, Ochoymedio Club, Houston Party, DICE y Café
Libertad 8. Todas dan la fecha completa (con año), así que no hay que deducir nada."""
from __future__ import annotations

import json
import re
from datetime import date, datetime
from urllib.parse import urljoin
from zoneinfo import ZoneInfo

from ..normalize import clean, municipio, parse_hora
from .base import Ctx, TiempoAgotado, make, soup_of, text

MADRID = ZoneInfo("Europe/Madrid")


def _iso(s: str | None) -> date | None:
    m = re.match(r"(\d{4})-(\d\d)-(\d\d)", s or "")
    try:
        return date(int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else None
    except ValueError:
        return None


def _momento(s: str | None) -> tuple[date | None, str | None]:
    """Fecha y hora de Madrid de un instante ISO ("2027-01-13T19:30:00.000Z")."""
    try:
        d = datetime.fromisoformat((s or "").replace("Z", "+00:00")).astimezone(MADRID)
    except ValueError:
        return None, None
    return d.date(), d.strftime("%H:%M")


def _next_data(html: str) -> dict:
    sc = soup_of(html).select_one("script#__NEXT_DATA__")
    return ((json.loads(sc.string or "{}").get("props") or {}).get("pageProps") or {}) if sc else {}


# ------------------------------------------------------------------ Inverfest (festival de invierno de Madrid)
INVERFEST = "https://inverfest.com/conciertos/"
# nombres de sede propios del festival
INVERFEST_SEDES = {"la sala": "La Sala del Movistar Arena"}


def inverfest_parse(html: str, page_url: str, today: date) -> list:
    out = []
    for a in soup_of(html).select("article.fila"):
        enlace, tm = a.select_one("a.fila__enlace[href]"), a.select_one("time[datetime]")
        f = _iso(tm["datetime"]) if tm else None
        if not enlace or not f or f < today:
            continue
        sede = clean(a.get("data-sede-nombre") or text(a.select_one(".fila__sede")))
        compra = a.select_one(".fila__entradas a[href^=http]")
        gira = clean(text(a.select_one(".fila__subtitulo")))
        out.append(make(f, text(enlace), enlace["href"], sala=INVERFEST_SEDES.get(sede.lower(), sede), ciudad="Madrid",
                        hora=parse_hora(text(a.select_one(".fila__hora")).rstrip("Hh")),
                        entradas=compra["href"] if compra else None,
                        nota=f"Inverfest 2027{': ' + gira if gira else ''}" if f.year == 2027 else None))
    return out


def inverfest(ctx: Ctx):
    yield from inverfest_parse(ctx.get(INVERFEST), INVERFEST, ctx.today)


# ------------------------------------------------------------------ Ochoymedio Club (tienda de entradas de sus conciertos)
OCHOYMEDIO = "https://ochoymedioclub.com/conciertos/"


def ochoymedio_parse(html: str, page_url: str, today: date) -> list:
    """Un producto por concierto: título, precio, "29 Enero 2027" y la sala."""
    from ..normalize import parse_fecha_texto
    out = []
    for li in soup_of(html).select("li.product"):
        a = li.select_one(".product-title a[href]")
        trozos = [text(p) for p in li.select("p")]
        fecha = next((t for t in trozos if re.fullmatch(r"\d{1,2}\s+[A-Za-záéíóú]+\s+20\d\d", t)), None)
        sala = next((t for t in reversed(trozos) if t and not re.search(r"20\d\d", t)), "")
        f = parse_fecha_texto(fecha, today) if fecha else None
        if not a or not f or f < today:
            continue
        precio = re.search(r"(\d+(?:[.,]\d+)?)", text(li.select_one(".price")))
        out.append(make(f, text(a), a["href"], sala=sala, ciudad="Madrid", entradas=a["href"],
                        precio=f"{precio.group(1).replace('.', ',')} €" if precio else None))
    return out


def ochoymedio(ctx: Ctx):
    yield from ochoymedio_parse(ctx.get(OCHOYMEDIO), OCHOYMEDIO, ctx.today)


# ------------------------------------------------------------------ Houston Party (promotora)
HOUSTON = "https://houstonpartymusic.com/tour-dates/"


def houston_parse(html: str, page_url: str, today: date) -> list:
    """Las fechas de sus giras vienen en los datos de la página (Next.js), con sala y ciudad. Solo las de Madrid."""
    out = []
    for e in ((_next_data(html).get("events") or {}).get("rows")) or []:
        lugar = e.get("venue") or {}
        mu = municipio(lugar.get("city"))
        f, hora = _momento(e.get("date"))
        nombres = [clean((x.get("booking") or {}).get("name") or x.get("external")) for x in e.get("eventlines") or []]
        nombres = [n for n in nombres if n]
        if not (mu and f and nombres) or f < today or str(e.get("status")) in ("cancelled", "canceled", "postponed"):
            continue
        out.append(make(f, nombres[0], urljoin(page_url, f"/tour-dates/{e.get('id')}/"), split=False,
                        invitados=nombres[1:], sala=clean(lugar.get("name")), ciudad=mu,
                        hora=hora if hora not in ("00:00", "01:00", "02:00") else None, entradas=e.get("ticketLink") or None))
    return out


def houston(ctx: Ctx):
    yield from houston_parse(ctx.get(HOUSTON), HOUSTON, ctx.today)


# ------------------------------------------------------------------ DICE (ticketera)
DICE = "https://dice.fm/browse/madrid/music/gig"


def dice_parse(html: str, page_url: str, today: date) -> list:
    """La página de conciertos ("gig", sin fiestas) de Madrid trae los 22 más próximos; se lee a diario."""
    out = []
    for e in _next_data(html).get("events") or []:
        f, hora = _momento((e.get("dates") or {}).get("event_start_date"))
        lugar = (e.get("venues") or [{}])[0]
        mu = municipio((lugar.get("city") or {}).get("name"))
        if not (f and mu and e.get("name")) or f < today:
            continue
        cent = (e.get("price") or {}).get("amount_from") or (e.get("price") or {}).get("amount")
        url = urljoin(page_url, f"/event/{e['id']}")
        out.append(make(f, clean(re.sub(r"(?i)\s+en\s+madrid\b.*$|\s+en\s+(?:mazo|bee week|sound isidro)$", "", e["name"])), url,
                        sala=clean(lugar.get("name")), ciudad=mu, hora=hora, entradas=url,
                        precio=f"{cent / 100:.2f} €".replace(".", ",") if cent else None))
    return out


# cada página trae solo los 22 próximos: además de la general se leen las de estos géneros, que enlaza ella misma y que
# llegan meses más allá (y dan el estilo). "Cargar más" va por otra vía y no se usa.
DICE_GENEROS = ("rock", "indie", "indierock", "indiepop", "pop", "alternative", "punk", "postpunk", "metal", "hardcore",
                "garagerock", "jazz", "blues", "country", "folk", "americana", "soul", "funk", "hiphop", "flamenco")


def dice(ctx: Ctx):
    html = ctx.get(DICE)
    vistos = set()
    generales = dice_parse(html, DICE, ctx.today)
    enlaces = {f["id"].split(":")[-1]: f for f in _next_data(html).get("secondaryFilters") or []
               if f.get("id") and f.get("activateLink")}
    por_url: dict[str, list] = {}
    for g in DICE_GENEROS:
        f = enlaces.get(g)
        if not f:
            continue
        url = urljoin(DICE, f["activateLink"])
        try:
            for e in dice_parse(ctx.get(url), url, ctx.today):
                por_url.setdefault(e.url, [e, []])[1].append(f.get("name") or g)
        except TiempoAgotado:
            raise
        except Exception as ex:  # noqa: BLE001 - un género caído no tumba los demás
            ctx.errors.append(f"{url}: {type(ex).__name__}")
    for e in generales + [x for x, _ in por_url.values()]:
        if e.url not in vistos:
            vistos.add(e.url)
            e.estilo = ", ".join(por_url[e.url][1][:3]) if e.url in por_url else None
            yield e


# ------------------------------------------------------------------ Café Libertad 8
LIBERTAD8 = "https://libertad8cafe.es/eventos"
_LIBERTAD8_SI = re.compile(r"(?i)conciertos|verm[uú]")


def libertad8_parse(html: str, page_url: str, today: date) -> list:
    """Cada acto con sus categorías, "02/01/2027", la hora y el precio. Solo conciertos (no monólogos, poesía…)."""
    out, vistos = [], set()
    for a in soup_of(html).select('a[href*="/eventos/"]'):
        caja = a
        while caja.parent is not None and not re.search(r"\d\d/\d\d/20\d\d", text(caja)):
            caja = caja.parent
        t = text(caja)
        fechas = re.findall(r"(\d\d)/(\d\d)/(20\d\d)", t)
        if len(fechas) != 1 or a["href"] in vistos:
            continue
        cats = [text(c) for c in caja.select(".elementor-post-info__terms-list-item, a[href*='/genero-de-evento/']")]
        titulo = text(caja.find(["h1", "h2", "h3", "h4", "h5"]))
        if not titulo or not any(_LIBERTAD8_SI.search(c) for c in cats):
            continue
        vistos.add(a["href"])
        d, m, y = fechas[0]
        f = date(int(y), int(m), int(d))
        if f < today:
            continue
        precio = re.search(r"\d+(?:[.,]\d+)?\s*€[^|]{0,20}?(?=\s*(?:M[aá]s info|Saber|$))", t)
        out.append(make(f, titulo, a["href"], sala="Café Libertad 8", ciudad="Madrid", hora=parse_hora(
            (re.search(r"\b\d{1,2}:\d\d\b", t) or [None])[0] or ""), precio=clean(precio.group(0)) if precio else None))
    return out


def libertad8(ctx: Ctx):
    yield from libertad8_parse(ctx.get(LIBERTAD8), LIBERTAD8, ctx.today)
