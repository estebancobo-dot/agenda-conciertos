"""Fuentes que "funcionaban" pero se leían a medias (revisión del 2/1/2027, página a página, de todas las fuentes)."""
import json
from datetime import date
from pathlib import Path

from scraper.model import RawEvent
from scraper.pipeline import mes_vacio, quitar_anio_contradicho, sala_perdida
from scraper.registry import FUENTES
from scraper.sources import abiertos, agregadores as ag, otras, promotoras as pr, rock_metal as rm, salas
from scraper.sources.base import Ctx

HOY, FIN = date(2027, 1, 2), date(2027, 12, 31)
FIX = Path(__file__).parent / "fixtures"


def lee(n):
    return (FIX / n).read_text(encoding="utf-8")


class F:
    def __init__(self, fn):
        self.fn, self.urls = fn, []

    def get(self, url, **kw):
        self.urls.append(url)
        return self.fn(url)


def leer(fn, parser, fin=FIN):
    f = F(fn)
    return list(parser(Ctx(fetcher=f, today=HOY, horizon=fin))), f.urls


def test_conciertos_por_madrid_sigue_el_menu_y_lee_marzo():
    marzo = "https://conciertospormadrid.com/conciertos-en-madrid-marzo/"
    menu = f'<a href="{marzo}">MARZO</a><a href="https://conciertospormadrid.com/conciertos-madrid-enero/">ENERO</a>'
    evs, urls = leer(lambda u: lee("cpm_marzo.html") if u == marzo else menu, ag.conciertospormadrid, date(2027, 3, 31))
    assert marzo in urls and "https://conciertospormadrid.com/conciertos-madrid-marzo/" not in urls
    assert [(str(e.fecha), e.artista, e.sala) for e in evs] == [
        ("2027-03-01", "THE HALO EFFECT", "Sala Wagon"), ("2027-03-02", "JULIA JACKLIN", "Sala Mon Live"),
        ("2027-03-06", "WISIN", "MOVISTAR ARENA"), ("2027-03-09", "ROYAL BLOOD", "LA RIVIERA")]


def test_ticketandroll_todas_las_salas_de_madrid():
    evs, ultima = salas.ticketandroll_parse(lee("ticketandroll_eventos.html"), salas.TICKETANDROLL, HOY)
    assert evs and ultima >= max(e.fecha for e in evs)
    assert all(e.url.startswith("https://ticketandroll.com/evento/") and e.hora for e in evs)
    assert {e.ciudad for e in evs} <= {"Madrid", "Las Rozas de Madrid", "Chapinería"}   # Sabadell y Murcia, fuera


def test_ticketandroll_pagina_hasta_la_ultima():
    def pag(u):
        return 'x wire:click="gotoPage(2, \'eventos\')"' if u.endswith("=1") else "<html></html>"
    assert leer(pag, salas.ticketandroll)[1] == [salas.TICKETANDROLL + "?eventos=1", salas.TICKETANDROLL + "?eventos=2"]


def test_ticketandroll_nombre_de_quien_toca():
    n = salas.ticketandroll_nombre
    assert n("IN LAW en Hangar 48", "Hangar 48", ["IN LAW"]) == "IN LAW"
    assert n("VICTOR FRAILE EN EL RINCÓN DEL ARTE NUEVO", "EL RINCÓN DEL ARTE NUEVO", []) == "VICTOR FRAILE"
    assert n("'LA CANTINA' en Camping Osuna", "Camping Osuna", ["FUEGO AMIGO"]) == "FUEGO AMIGO"
    assert n("eulalia + Fantoches | Café Libertad 8", "Café Libertad 8", ["Fantoches", "eulalia"]) == "eulalia + Fantoches"
    assert n("Una noche de Robe y Extremoduro · Mayéutica + Ama en The Rocklab", "The RockLab",
             ["Mayeútica", "Ama Extremoduro. "]) == "Mayeútica + Ama Extremoduro"
    assert n("JORGE RUIZ en MADRID - Peor para el Sol", "Peor para el sol", ["JORGE RUIZ"]) == "JORGE RUIZ"
    assert n("CONCIERTO BENÉFICO PARA KASUMAY KIDS EN JAZZVILLE", "Jazzville", ["Fran Fernández"]) == \
        "CONCIERTO BENÉFICO PARA KASUMAY KIDS + Fran Fernández"


def test_movistar_varias_noches():
    """"del 19 al 20 de ene.": las fechas están en la ficha (Muse, Tini, Quevedo… no salían como confirmados)."""
    evs, urls = leer(lambda u: lee("movistar_varias_noches.html") if u == salas.MOVISTAR else lee("movistar_muse.html"),
                     salas.movistar)
    assert urls[1:] == ["https://www.movistararena.es/programacion/evento/muse-the-wow-signal-europa-tour"]
    assert [(str(e.fecha), e.hora, e.artista) for e in evs if e.artista == "Muse"] == [
        ("2027-01-19", "20:30", "Muse"), ("2027-01-20", "20:30", "Muse")]
    assert {"Sidecars", "Chino y Nacho"} <= {e.artista for e in evs}


def test_chango_solo_proximos_con_hora():
    evs = salas.chango_parse(lee("chango_conciertos.html"), "https://www.salachango.es/conciertos", HOY)
    assert [(str(e.fecha), e.hora, e.artista) for e in evs] == [
        ("2027-01-22", "20:00", "Axolotes Mexicanos"), ("2027-02-12", None, "BOMBAI")]


def test_condeduque():
    c = salas.condeduque_parse(lee("condeduque.html"), salas.CONDEDUQUE, HOY)
    assert [(x["nombre"], [str(f) for f in x["fechas"]]) for x in c] == [   # ni el teatro ni lo que no tiene día
        ("Guille Galván", ["2027-01-21", "2027-01-22"]), ("DULZARO", ["2027-02-07"])]
    d = salas.condeduque_ficha(lee("condeduque_ficha.html"))
    assert d["hora"] == "20:00" and d["precio"] == "20 €"
    assert salas.condeduque_fechas("Del 18 de noviembre de 2026 al 31 de enero de 2027") == []
    assert salas.condeduque_fechas("30 de enero y 1 de febrero de 2027") == [date(2027, 1, 30), date(2027, 2, 1)]


def test_live_las_ventas_sin_fiestas():
    evs = salas.livelasventas_parse(lee("livelasventas.json"), salas.LIVELASVENTAS, HOY)
    assert sorted((str(e.fecha), e.hora, e.artista) for e in evs) == [
        ("2027-02-28", "21:00", "La Zowi"), ("2027-03-14", "20:30", "Kaleo")]


def test_big_mama_e_independance():
    b = otras.bigmama_parse(lee("bigmama_portada.html"), otras.BIGMAMA[0], HOY)
    assert [(str(e.fecha), e.hora, e.artista) for e in b] == [
        ("2027-01-07", "22:15", "Gumbo Jam"), ("2027-01-12", "22:10", "Mad Bop"), ("2027-01-14", "22:15", "Gumbo Jam"),
        ("2027-01-16", "22:00", "Savoy Six")]
    i = salas.independance_parse(lee("independance_all.json"), "x", HOY, False)
    assert {(str(e.fecha), e.artista) for e in i} == {
        ("2027-01-30", "Concierto tributo a OASIS"), ("2027-01-09", "Concierto homenaje a BON JOVI"),
        ("2027-01-22", "Concierto homenaje a MECANO")}   # las fiestas, fuera


def test_salirmadrid_sigue_las_paginas():
    def pag(u):
        return f'<a href="{abiertos.SALIR[1]}/20">2</a>' if u == abiertos.SALIR[1] else "<html></html>"
    assert f"{abiertos.SALIR[1]}/20" in leer(pag, abiertos.salirmadrid)[1]


def test_dice_lee_los_generos_que_enlaza():
    def pagina(nombre, dia, filtros=()):
        pp = {"events": [{"id": nombre, "name": nombre, "dates": {"event_start_date": f"2027-{dia}T19:00:00Z"},
                          "venues": [{"name": "El Sol", "city": {"name": "Madrid"}}]}], "secondaryFilters": list(filtros)}
        return f'<script id="__NEXT_DATA__">{json.dumps({"props": {"pageProps": pp}})}</script>'
    rock = {"id": "gig:rock", "name": "Rock", "activateLink": "/browse/madrid-1/music/gig/rock"}
    evs, urls = leer(lambda u: pagina("Lejano", "05-10") if u.endswith("/rock") else pagina("Cerca", "01-05", [rock]), pr.dice)
    assert len(urls) == 2 and [(e.artista, e.estilo) for e in evs] == [("Cerca", None), ("Lejano", "Rock")]


def test_rockgle_formatos_nuevos():
    h = ("<div class='post-body'>🎸 BLOODHUNTER<br>📅 16 de Enero de 2027 · Madrid · Sala Nazca<br>"
         "🎸 STRATOVARIUS<br>📅<br>20 de mayo:<br> Madrid – Sala LAB/Wagon.</div>")
    assert [(str(e.fecha), e.artista, e.ciudad, e.sala) for e in rm.rockgle_parse(h, "x", HOY)] == [
        ("2027-01-16", "BLOODHUNTER", "Madrid", "Sala Nazca"), ("2027-05-20", "STRATOVARIUS", "Madrid", "Sala LAB/Wagon")]


def test_mes_vacio_entre_meses_llenos():
    evs = [RawEvent(fecha=date(2027, m, d), artista="x", url="") for m in (1, 2, 4) for d in range(3, 15)]
    assert "marzo de 2027" in mes_vacio(evs, HOY)
    assert mes_vacio([e for e in evs if e.fecha.month != 4], HOY) is None   # lo que aún no ha publicado no es un hueco
    assert mes_vacio(evs + [RawEvent(fecha=date(2027, 3, 3), artista="x", url="")], HOY) is None


def test_un_anio_antes_que_la_web_de_la_sala():
    """André Rieu: conciertos.club, el 20/1/2027; el Movistar Arena, el 20/1/2028."""
    por_id = {s.id: s for s in FUENTES}

    def ev(a, f):
        return RawEvent(fecha=f, artista=a, url="", sala="Movistar Arena")
    d27, rec = date(2027, 1, 20), {}
    evs = {"movistar": [ev("André Rieu", date(2028, 1, 20)), ev("Muse", d27)],
           "cc_buscador": [ev("André Rieu", d27), ev("Muse", d27)]}
    assert len(quitar_anio_contradicho(evs, por_id, rec, HOY)) == 1
    assert [e.artista for e in evs["cc_buscador"]] == ["Muse"] and len(rec) == 1
    # en una pasada que no lee la web de la sala, se recuerda; pasada la fecha, se olvida
    evs = {"cc_buscador": [ev("André Rieu", d27)]}
    quitar_anio_contradicho(evs, por_id, rec, HOY)
    assert evs["cc_buscador"] == []
    quitar_anio_contradicho({}, por_id, rec, date(2027, 1, 21))
    assert rec == {}


def test_lo_que_no_es_un_concierto():
    from scraper.aportes import no_es_concierto
    for t in ("Freestyle Master Series (FMS)", "Inverfest 2027", "Hivernacle Pop Up Club Madrid 30.01 Maceo Plex",
              "Disney on Ice: Road Trip Adventures"):
        assert no_es_concierto(t), t
    assert not no_es_concierto("Inverfest 2027: Rubén Pozo") and not no_es_concierto("Freestyle")


def test_moe_cambio_sus_enlaces():
    h = ('<a href="/evento/1775/2027-01-08/CUEJERO">Ver más</a><a href="#/evento/9/2027-01-09/SKALONE">21:30 SKALONE</a>'
         '<a href="https://www.giglon.com/todos?idEvent=cuejero">Comprar</a>')
    assert [(str(e.fecha), e.hora, e.artista, e.url) for e in salas.salas_js_parse(h, "https://moeclub.com/", HOY, "Moe")] == [
        ("2027-01-08", None, "CUEJERO", "https://moeclub.com/evento/1775/2027-01-08/CUEJERO"),
        ("2027-01-09", "21:30", "SKALONE", "https://moeclub.com/#/evento/9/2027-01-09/SKALONE")]


def test_avisa_si_una_fuente_pierde_una_de_sus_salas():
    assert "Moe (antes, 26)" in sala_perdida({"Moe": 26, "Intruso Bar": 9}, {"Intruso Bar": 9})
    assert sala_perdida({"Moe": 26}, {"Moe": 1}) is None
    assert sala_perdida({"Moe": 3}, {}) is None and sala_perdida(None, {"Moe": 1}) is None


def test_blog_de_ticketmaster_lee_el_articulo_del_anio():
    b = "https://blog.ticketmaster.es/"
    urls = leer(lambda u: f'<a href="{b}post/agenda-rock-2026-38621/"></a><a href="{b}post/agenda-rock-2027-40001/"></a>',
                ag.tm_blog)[1]
    assert urls == [b, b + "post/agenda-rock-2027-40001/"]


def test_blogs_nombre_de_quien_toca_y_no_el_titular():
    from scraper.sources.blogs import artista_de_titular as a
    assert a("BOCANADA HA PRESENTADO NUEVA GIRA PARA 2027") == "BOCANADA"
    assert a("ULTRALIGERA AGOTA SU TERCERA FECHA EN MADRID") == "ULTRALIGERA"
    assert a("Brann Dailor, batería de MASTODON, se somete a una operación") == "MASTODON"
    assert a("Al Jourgensen pone fecha a la despedida de MINISTRY y el lugar de su último concierto") == "MINISTRY"
    assert a("Dirty Honey presentan «Catch My Butterfly» en Madrid") == "Dirty Honey"


def test_blogs_solo_entradas_de_conciertos_y_reintento_si_la_web_falla():
    from scraper.sources.blogs import blog_incremental

    def ev(url, sala="Sala Nazca"):
        return {**RawEvent(fecha=date(2027, 3, 1), artista="Grupo", url=url, sala=sala).to_dict(), "fecha": "2027-03-01"}
    estado = {"vistos": ["https://b.es/x-viejo/"], "eventos": [
        ev("https://b.es/grupo-gira-2027/"), ev("https://b.es/consejo-a-los-musicos/"),
        ev("https://b.es/otro-en-madrid/", "20 de enero")]}

    def web(u):
        if u.endswith("-nuevo/"):
            raise ConnectionError("reset")
        return '<a href="https://b.es/grupo-nuevo/">x</a><a href="https://b.es/x-viejo/">y</a>'
    ctx = Ctx(fetcher=F(web), today=HOY, horizon=FIN, estado=estado)
    assert [e.url for e in blog_incremental(ctx, "https://b.es/", r"b\.es/[a-z-]+/$")] == ["https://b.es/grupo-gira-2027/"]
    assert "https://b.es/grupo-nuevo/" not in estado["vistos"] and ctx.errors   # mañana se vuelve a intentar
    for _ in range(2):
        list(blog_incremental(ctx, "https://b.es/", r"b\.es/[a-z-]+/$"))
    assert "https://b.es/grupo-nuevo/" in estado["vistos"]


def test_los_titulares_de_blog_antiguos_no_se_arrastran():
    from scraper.pipeline import _titular_de_blog as t

    def r(artista, url, sala="Sala Wagon", fuente="hellpress_melodico"):
        return {"artista": artista, "sala": sala, "fuentes": [{"id": fuente, "url": url}]}
    assert t(r("Métetelo en la cabeza", "https://h.com/noticias/frank-bello-anthrax-consejo-musicos/"))
    assert t(r("ULTRALIGERA AGOTA SU TERCERA FECHA", "https://d.es/conciertos/ultraligera-agota/"))
    assert not t(r("FIREWIND", "https://h.com/noticias/firewind-conciertos-espana/"))
    assert not t(r("Métetelo en la cabeza", "https://x", fuente="madridenvivo"))
