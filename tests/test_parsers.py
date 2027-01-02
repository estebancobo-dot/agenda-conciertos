"""Cada parser contra HTML real guardado en tests/fixtures (capturado el 29-09-2026)."""
from datetime import date
from pathlib import Path

import pytest

from scraper.normalize import municipio
from scraper.sources import agregadores as ag
from scraper.sources import blogs, conciertos_club as cc, otras, rock_metal as rm, salas
from scraper.sources.municipios import municipal_parse

HOY = date(2026, 9, 29)
FIX = Path(__file__).parent / "fixtures"


def html(name: str) -> str:
    return (FIX / f"{name}.html").read_text(encoding="utf-8")


def buscar(evs, fecha, artista):
    f = date.fromisoformat(fecha)
    return [e for e in evs if e.fecha == f and artista.lower() in e.artista.lower()]


def uno(evs, fecha, artista):
    r = buscar(evs, fecha, artista)
    assert r, f"no se encontró {artista} el {fecha}"
    return r[0]


# ---------------------------------------------------------------- A. agregadores
def test_conciertos_club_buscador():
    evs = cc.parse_list(html("cc_search"), "u")
    assert len(evs) == 140
    e = uno(evs, "2026-10-17", "Hällas")
    assert (e.hora, e.sala, e.precio) == ("21:00", "Sala Nazca", "28€")
    e = uno(evs, "2026-10-17", "Larsen")
    assert e.invitados == ["Klobber"] and e.sala == "Gruta 77" and e.estilo == "Rock/Rock Alternativo"
    e = uno(evs, "2026-10-17", "Amann")
    assert e.hora == "22:00" and e.sala == "Tempo Audiophile Club"
    # hora 00:00 = sin hora
    assert uno(evs, "2026-10-17", "Concierto de versiones").hora is None


def test_conciertos_club_estilo():
    evs = cc.parse_list(html("cc_estilo_metal"), "u")
    assert len(evs) == 59
    assert all(e.estilo == "Metal/Rock duro" for e in evs)
    e = uno(evs, "2026-10-01", "Saturna")
    assert e.invitados == ["Troy Torino"] and e.sala == "Dime que me Quieres"


def test_laganzua():
    evs = ag.laganzua_parse(html("laganzua_oct"), "u", HOY)
    assert len(evs) == 20
    e = uno(evs, "2026-10-01", "Blood Red Shoes")
    assert e.hora == "21:00" and e.sala == "Sala Moby Dick" and e.estilo == "Indie Rock, Post Punk"


def test_conciertospormadrid():
    evs = ag.cpm_parse(html("cpm_oct"), "u", HOY)
    e = uno(evs, "2026-10-20", "LAURA COX")
    assert e.sala == "Sala Villanos"
    e = uno(evs, "2026-10-10", "EUROPE")
    assert e.sala == "La Nueva Cubierta" and e.ciudad == "Leganés"
    e = uno(evs, "2026-10-02", "EVANESCENCE")
    assert e.invitados == ["NOVA TWINS", "POPPY"]


def test_madridenvivo_ajax():
    import json
    data = json.loads(html("mev_ajax_p1"))
    evs = ag.mev_parse(data["html"], "u", HOY, "Pop / Rock")
    assert len(evs) >= 5
    assert all(e.estilo == "Pop / Rock" and e.sala for e in evs)


def test_songkick():
    evs = ag.songkick_parse(html("songkick_madrid"), "u", HOY)
    assert len(evs) == 50
    e = uno(evs, "2026-09-29", "Isabel van Gelder")
    assert e.invitados == ["Orange Oak"] and e.hora == "20:00"
    e = uno(evs, "2026-09-30", "Lera Lynn")
    assert e.estilo == "folk_blues"


def test_rockandblog():
    evs = ag.rockandblog_parse(html("rockandblog"), "u", HOY)
    assert len(evs) == 106
    assert uno(evs, "2026-10-01", "Blood Red Shoes").sala == "Moby Dick Club"


def test_tm_blog_ignora_tachadas_y_separa_ciudad():
    evs = ag.tm_blog_parse(html("tm_blog_rock"), "u", HOY)
    assert not buscar(evs, "2026-01-17", "Robby Valentine")  # tachada (<del>)
    e = uno(evs, "2026-11-28", "Baron Rojo")
    assert (e.sala, e.ciudad) == ("La Riviera", "Madrid")


# ---------------------------------------------------------------- B. rock y metal
def test_metallegion():
    evs = rm.metallegion_parse(html("metallegion"), "u", HOY)
    e = uno(evs, "2026-11-14", "AMON AMARTH")
    assert e.invitados == ["ORBIT CULTURE", "SOILWORK"] and e.sala == "Palacio Vistalegre" and e.ciudad == "Madrid"


def test_hellpress():
    evs = rm.hellpress_parse(html("hellpress_agenda"), "u", HOY)
    e = uno(evs, "2026-10-18", "GLORYHAMMER")
    assert e.sala == "Sala But" and e.invitados == ["MAJESTICA", "ARION"]
    e = uno(evs, "2026-10-29", "TANKARD")
    assert e.sala == "Sala Independence" and e.invitados == ["HIDDEN", "EXODIA"]
    e = uno(evs, "2026-10-17", "HÄLLAS")
    assert e.sala == "Sala Nazca"


def test_parse_linea_formatos():
    assert rm.parse_linea("28 Noviembre - Leganés (Madrid) - La Cubierta", HOY)[1:3] == ("Leganés", "La Cubierta")
    assert rm.parse_linea("Sábado 10 de octubre de 2026 - Madrid (Leganés, La Nueva Cubierta)", HOY)[1:3] == (
        "Leganés", "La Nueva Cubierta")
    assert rm.parse_linea("7 noviembre – Palacio Vistalegre – Madrid", HOY)[1:3] == ("Madrid", "Palacio Vistalegre")
    assert rm.parse_linea("Martes 13 de octubre de 2026 | Nazca (Madrid) | Anticipada: 25€", HOY)[1:3] == (
        "Madrid", "Nazca")
    f, ciudad, sala, extra = rm.parse_linea(
        "29 de octubre de 2026 – Madrid (sala Independence | Nueva sala) + HIDDEN + EXODIA", HOY)
    assert (str(f), ciudad, sala, extra) == ("2026-10-29", "Madrid", "Sala Independence", ["HIDDEN", "EXODIA"])


def test_mariskal_fiabilidad_baja():
    evs = rm.mariskal_parse(html("mariskal"), "u", HOY)
    e = uno(evs, "2027-01-08", "ADRIAN VANDENBERG")
    assert e.invitados == ["TABÜ"] and e.sala == "Revi Live" and "fiabilidad baja" in e.nota


def test_madness():
    evs = rm.madness_parse(html("madness"), "u", HOY)
    e = uno(evs, "2026-10-21", "Myrath")
    assert e.invitados == ["Roses of Thieves"] and e.sala == "Revi Live"


def test_getrock():
    evs = rm.getrock_parse(html("getrock"), "u", HOY)
    e = uno(evs, "2026-10-18", "GLORYHAMMER")
    assert (e.sala, e.hora) == ("Sala But", "18:00") and e.invitados == ["Majestica", "Arion"]


def test_metalcry_ignora_hora():
    evs = otras.metalcry_parse(html("metalcry"), "u", HOY)
    e = uno(evs, "2026-11-03", "THE BROWNING")
    assert e.hora is None and e.sala == "Sala Nazca" and e.invitados == ["WITHIN DESTRUCTION", "ABBIE FALLS"]


def test_todoheavymetal():
    evs = otras.thm_parse(html("thm_agenda"), "u", HOY)
    e = uno(evs, "2027-02-05", "ATLANTEAN KODEX")
    assert (e.sala, e.ciudad) == ("Sala Silikona", "Madrid") and e.invitados == ["TRIUMPHER", "CRIMSON COVEN"]


def test_metalsymphony_busca_el_articulo_en_las_primeras_paginas():
    from scraper.sources.base import Ctx
    from tests.fakefetch import FakeFetcher
    art = "https://www.metalsymphony.com/conciertos-de-rock-y-metal-en-espana-otono-2026/"
    portada = '<a href="https://www.metalsymphony.com/striker-espana-2027-udo/">Striker</a>'
    ff = FakeFetcher({"https://www.metalsymphony.com/agenda/": lambda u, k: portada,
                      "https://www.metalsymphony.com/agenda/page/2/": lambda u, k: f'<a href="{art}">Agenda otoño</a>',
                      art: lambda u, k: html("metalsymphony_art")})
    evs = list(otras.metalsymphony(Ctx(ff, HOY, date(2027, 3, 1))))
    assert uno(evs, "2026-10-17", "Hällas").sala == "Sala Nazca"
    assert "https://www.metalsymphony.com/agenda/page/3/" not in ff.urls  # en cuanto lo encuentra, no sigue


def test_metalsymphony_articulo():
    evs = otras.articulo_agenda_parse(html("metalsymphony_art"), "u", HOY)
    assert uno(evs, "2026-10-17", "Hällas").sala == "Sala Nazca"
    e = uno(evs, "2026-11-08", "Joe Bonamassa")
    assert (e.sala, e.ciudad) == ("Palacio Vistalegre", "Madrid")


def test_neverland_tabla():
    evs = otras.articulo_agenda_parse(html("neverland"), "u", HOY)
    e = uno(evs, "2026-10-06", "Big Big Train")
    assert (e.sala, e.hora, e.ciudad) == ("La Sala del Movistar Arena", "19:45", "Madrid")


def test_rockforeveryone():
    evs = otras.rfe_parse(html("rfe_madrid_oct"), "u", HOY)
    e = uno(evs, "2026-10-17", "La Pestilencia")
    assert (e.sala, e.hora) == ("Sala Gruta 77", "21:30")
    assert uno(evs, "2026-10-07", "Mercury Rev").sala == "Sala Wagon"


def test_rockprog_calendario():
    evs = otras.rockprog_cal_parse(html("rockprog_agenda"), "u", HOY, 2026, 9)
    e = uno(evs, "2026-09-12", "Red Zone")
    assert e.ciudad == "Madrid"


# ---------------------------------------------------------------- C. blogs
def test_blog_dirtyrock_articulo():
    evs = blogs.parse_articulo(html("dirtyrock_art"), "u", HOY)
    assert [(str(e.fecha), e.artista, e.sala, e.ciudad) for e in evs] == [("2027-02-26", "Dirty Honey", "Mon", "Madrid")]


def test_blog_viriaor_articulo():
    evs = blogs.parse_articulo(html("viriaor_art"), "u", HOY)
    assert [(str(e.fecha), e.artista, e.sala) for e in evs] == [("2026-09-24", "THE VOLCANICS", "GRUTA 77")]


def test_blog_incremental_solo_lee_nuevas():
    from scraper.sources.base import Ctx
    from tests.fakefetch import FakeFetcher
    art = "https://www.dirtyrock.info/2026/09/dirty-honey-presentan-catch-my-butterfly-en-madrid-y-pamplona/"
    ff = FakeFetcher({"https://www.dirtyrock.info/category/giras/": FIX / "dirtyrock.html",
                      art: FIX / "dirtyrock_art.html",
                      "https://www.dirtyrock.info/2026/*": lambda u, kw: "<html><body><h1>x</h1></body></html>"})
    estado = {}
    evs = list(blogs.dirtyrock(Ctx(ff, HOY, date(2027, 1, 27), estado=estado)))
    assert any(e.artista == "Dirty Honey" for e in evs)
    n = ff.requests_count
    evs2 = list(blogs.dirtyrock(Ctx(ff, HOY, date(2027, 1, 27), estado=estado)))
    assert ff.requests_count == n + 1  # solo el listado: ninguna entrada nueva que leer
    assert any(e.artista == "Dirty Honey" for e in evs2)  # se conserva lo ya extraído


# ---------------------------------------------------------------- D. americana / blues
def test_mutick_momentazos():
    evs = otras.mutick_evento_parse(html("mutick_evento"), "u", HOY)
    assert len(evs) == 1
    e = evs[0]
    assert (e.artista, str(e.fecha), e.hora, e.nacionalidad) == ("STEVE WYNN & CHRIS CACAVAS", "2026-11-19", "21:30", "US")


def test_sociedad_blues():
    e = uno(otras.sbm_parse(html("sbm"), "u", HOY), "2026-10-03", "MIDNITE BRAWLERS")
    assert e.sala.startswith("Centro Cívico Zigia28") and "Blues" in e.estilo


def test_qconciertos():
    e = uno(otras.qconciertos_parse(html("qconciertos_madrid"), "u", HOY, None), "2026-09-30", "Noel McKay")
    assert e.sala == "Fun House"


def test_bigmama():
    evs = salas.secuencia(html("bigmama"), "u", HOY, orden="despues", sala="Big Mama Ballroom")
    assert [(str(e.fecha), e.hora, e.artista) for e in evs][0] == ("2026-10-03", "21:00", "Fine and Mellow Blues Night")


# ---------------------------------------------------------------- E. salas oficiales
@pytest.mark.parametrize("fn,fixture,fecha,artista,esperado", [
    (salas.gruta77_parse, "gruta77", "2026-10-02", "G.A.S. DRUMMERS", {"hora": "21:30", "estilo": "Punk Rock"}),
    (salas.gruta77_parse, "gruta77", "2026-10-09", "THE SLACKERS", {"sala": "Sala Copérnico", "nacionalidad": "US"}),
    (salas.villanos_parse, "villanos", "2026-10-03", "LOS VINAGRES", {"hora": "21:00", "estilo": "Rock"}),
    (salas.wurlitzer_parse, "wurlitzer", "2026-10-04", "YAWNING MAN", {"estilo": "PSYCH, DESERT ROCK, KRAUTROCK"}),
    (salas.rockville_parse, "rockville", "2026-10-04", "TOXIC RAVIOLIS", {"hora": "13:00",
                                                                          "estilo": "Versiones Rock-Metal"}),
    (salas.elsol_parse, "elsol", "2026-09-30", "LUCÍA FERNÁNDEZ", {"hora": "20:30"}),
    (salas.silikona_parse, "silikona", "2026-10-17", "SABBAT", {"hora": "20:00"}),
    (salas.revi_parse, "revi_eventos", "2026-10-17", "Leyenda", {"sala": "Revi Space"}),
    (salas.movistar_parse, "movistar", "2026-10-01", "Placebo", {"hora": "20:45", "sala": "Movistar Arena"}),
    (salas.riviera_parse, "riviera_conciertos", "2026-10-06", "GONDWANA", {"hora": "20:00"}),
    (salas.funhouse_parse, "funhouse", "2026-10-04", "MFC CHICKEN", {"hora": "19:00"}),
    (salas.mobydick_parse, "mobydick", "2026-10-01", "BLOOD RED SHOES", {"hora": "19:30"}),
    (salas.siroco_parse, "siroco", "2026-10-01", "Baloncesto", {"hora": "21:00"}),
    (salas.cubierta_parse, "nuevacubierta", "2026-10-10", "EUROPE", {"ciudad": "Leganés"}),
])
def test_salas(fn, fixture, fecha, artista, esperado):
    e = uno(fn(html(fixture), "u", HOY), fecha, artista)
    for k, v in esperado.items():
        assert getattr(e, k) == v, (k, getattr(e, k))


@pytest.mark.parametrize("fixture,fecha,artista", [
    ("nazca", "2026-10-17", "HÄLLAS"), ("wagon_home", "2026-10-08", "Primal Fear"),
    ("salabut", "2026-10-18", "GLORYHAMMER"), ("independance", "2026-10-29", "TANKARD"),
    ("clamores", "2026-10-02", "Clarence Bekker"), ("salab2", "2026-10-16", "GRETA"),
    ("chango2", "2026-10-07", "Mercury Rev"),
])
def test_salas_secuencia(fixture, fecha, artista):
    uno(salas.secuencia(html(fixture), "u", HOY, sala="X"), fecha, artista)


def test_galileo():
    e = uno(otras.galileo_parse(html("galileo"), "u", HOY), "2026-10-07", "Track Dogs")
    assert e.hora == "21:00"


def test_honky_mes_por_dia_semana():
    # la página no dice el mes: 'Martes 01' se interpreta como el martes 1 más cercano (1-sep-2026)
    evs = salas.honky_parse(html("honky"), "u", HOY)
    assert str(evs[0].fecha) == "2026-09-01"


# ---------------------------------------------------------------- F. municipios
def test_municipal_solo_musica():
    evs = municipal_parse(html("m_aranjuez"), "u", HOY, "Aranjuez")
    assert evs and all(municipio(e.ciudad) == "Aranjuez" for e in evs)


def test_radar_joven_cpm():
    evs = ag.radar_cpm_parse(html("radar_cpm"), "u", HOY)
    e = uno(evs, "2026-10-15", "Toldos Verdes")
    assert (e.invitados, e.sala) == (["Garbí"], "Shoko")
    assert uno(evs, "2026-11-04", "Mala Gestión").sala == "Sala But"


# ---------------------------------------------------------------- agendas municipales (capturas del 29-09-2026)
def _muni(nombre, fixture):
    from scraper.sources.municipios import AGENDAS, municipal_parse
    url, lector = AGENDAS[nombre]
    return [e for e in municipal_parse(html(fixture), url, HOY, nombre, lector) if e.fecha >= HOY]


def test_municipal_fullcalendar_las_rozas():
    evs = _muni("Las Rozas de Madrid", "m_lasrozas_cal")
    t = {e.artista: e for e in evs}
    assert "Flamenco - José Mercé" in t and t["Flamenco - José Mercé"].hora == "20:00"
    assert not any("Película" in a for a in t)  # cine y otros actos no musicales se descartan
    assert all("&amp;" not in a for a in t)


def test_municipal_microdatos_y_jsonld():
    e = _muni("Alcalá de Henares", "m_alcala")
    assert [(x.artista, x.hora, x.sala) for x in e] == [("ETERNAL", "19:00", "CORRAL DE COMEDIAS")]
    v = _muni("Collado Villalba", "m_villalba")
    assert v and v[0].fecha.isoformat() == "2026-10-17" and "CORAL" in v[0].artista


def test_municipal_lectores_propios():
    t = _muni("Torrejón de Ardoz", "m_torrejon")
    assert [x.artista[:36] for x in t] == ["CONCIERTO INAUGURAL DE LA ORQUESTA S"]  # el teatro que habla de música no
    assert t[0].sala == "Teatro Municipal José María Rodero" and t[0].hora == "20:00"
    assert _muni("Valdemoro", "m_valdemoro") == []   # zarzuela, musicales y comedias: no son conciertos
    assert _muni("Leganés", "m_leganes") == []       # solo teatro y humor en esas fechas
    assert _muni("Pinto", "m_pinto_act") == []       # talleres, rutas y ferias
    assert _muni("Boadilla del Monte", "m_boadilla") == []  # exposiciones de varias semanas
    from scraper.sources.municipios import leganes
    assert len(leganes(html("m_leganes"), "u", HOY, "Leganés")) == 0


def test_municipal_antibots_detectado():
    from scraper.fetch import es_antibot
    assert es_antibot(html("m_ssreyes"))


def test_rockgle_sin_parametro_movil():
    from scraper.sources.rock_metal import rockgle_parse
    evs = rockgle_parse(html("rockgle_2"), "u", HOY)
    assert len(evs) >= 100
    t = {(e.artista, e.fecha.isoformat()): e for e in evs}
    assert t[("TANKARD", "2026-10-29")].ciudad == "Madrid" and t[("TANKARD", "2026-10-29")].sala == "Nazca"
    assert t[("EUROPE", "2026-10-10")].sala == "La Nueva Cubierta"          # sin el nombre de la gira
    assert t[("MIGUEL RÍOS", "2026-12-08")].sala == "Movistar Arena"         # sin "FIN DE GIRA"
    assert t[("AZRAEL", "2026-11-21")].ciudad == "Coslada"


def test_blogs_enlaces_de_entradas():
    import re
    from bs4 import BeautifulSoup
    pat_rp = r"rock-progresivo\.com/[a-z0-9-]{12,}/20\d\d/\d\d/?$"
    pat_dr = r"diariodeunrockero\.es/conciertos/[a-z0-9-]{10,}/?$"
    s = BeautifulSoup(html("rockprog_previas"), "lxml")
    assert len({a["href"] for a in s.find_all("a", href=True) if re.search(pat_rp, a["href"])}) >= 15
    s = BeautifulSoup(html("diariorockero_conc"), "lxml")
    assert len({a["href"] for a in s.find_all("a", href=True) if re.search(pat_dr, a["href"])}) >= 10


def test_revi_portada_noviembre_2026():
    # 'Sala :' con espacio y el valor en la línea siguiente; sin sala es Revi Live (no la del evento siguiente)
    evs = salas.revi_parse(html("revi_portada_2026_11"), "https://conciertos.revi.live/", date(2026, 11, 21))
    por = {(str(e.fecha), e.artista): e for e in evs}
    assert por[("2026-12-04", "Litost")].sala == "Revi Space"
    assert por[("2027-01-22", "Spheres")].sala == "Revi Space"
    assert por[("2027-01-19", "Rhapsody of Fire")].sala == "Revi Live"
    assert por[("2027-02-06", "Obscura")].sala == "Revi Live"
    assert por[("2026-11-25", "Flotsam & Jetsam")].url.startswith("https://tickets.itp-promotions.com/")
    # "11 y 12 diciembre 2026": los dos días
    assert {str(e.fecha) for e in evs if e.artista == "FESTIVAL NAVIDAD"} == {"2026-12-11", "2026-12-12"}


def test_siroco_agenda_noviembre_2026():
    # tarjetas sa-card: solo los conciertos (no las sesiones de club ni la exposición)
    evs = salas.siroco_parse(html("siroco_agenda_2026_11"), "https://siroco.es/agenda/", date(2026, 11, 21))
    assert len(evs) == 7
    m = next(e for e in evs if e.artista == "Mothercrow")
    assert (str(m.fecha), m.hora, m.sala, m.url) == ("2026-11-21", "21:00", "Sala Siroco",
                                                      "https://siroco.es/eventos/mothercrow-electric-fence/")
    assert m.invitados == ["Electric Fence"]
    assert not any("Fast Expo" in e.artista or "Fernando Pineda" in e.artista for e in evs)


def test_municipal_formatos_noviembre_2026():
    from scraper.sources.municipios import leganes, valdemoro
    hoy = date(2026, 11, 21)
    # Leganés: [data-event-key]; de teatro, deportes y villancicos, solo el certamen de villancicos es música
    lg = leganes(html("leganes_agenda_2026_11"), "https://www.leganes.org/agenda/", hoy, "Leganés")
    assert [(str(e.fecha), e.artista, e.sala) for e in lg] == [
        ("2026-12-13", "CERTAMEN DE VILLANCICOS", "Teatro José Monleón")]
    # Valdemoro: la tienda del teatro; una comedia y un musical no son conciertos
    vh = html("valdemoro_teatro_2026_11")
    assert valdemoro(vh, "u", hoy, "Valdemoro") == []
    # la misma función, si fuera un concierto: fecha de data-fecha, hora de la descripción y la sala de 'Lugar'
    v = valdemoro(vh.replace("18.00 horas. Comedia.", "18.00 horas. Concierto."), "u", hoy, "Valdemoro")
    assert [(str(e.fecha), e.hora, e.artista, e.sala) for e in v] == [
        ("2026-11-22", "18:00", "GOOL!", "Teatro Municipal Juan Prado")]
    assert v[0].url == "https://teatrodevaldemoro.sacatuentrada.es/es/entradas/gool-"


def test_municipal_majadahonda_tarjetas():
    from scraper.sources.municipios import majadahonda
    e = majadahonda(html("majadahonda_2026_11"), "u", date(2026, 11, 21), "Majadahonda")
    # de exposición, teatro infantil, libro, cuento, concierto y coral: solo los dos de música
    assert [(str(x.fecha), x.hora, x.artista) for x in e] == [
        ("2026-11-21", "20:00", 'Concierto "Melodías inolvidables"'),
        ("2026-11-26", "20:00", "XVII Encuentro Coral Majadahonda Canta")]


def test_wix_eventos_rocklab():
    # Wix: los conciertos van en los datos del widget de eventos; la hora, en la zona del evento (no en UTC)
    e = salas.wix_eventos_parse(html("rocklab_eventos_2026_11"), "https://www.therocklab.es/eventosrocklab",
                                date(2026, 11, 21), sala="The RockLab", ciudad="Coslada")
    assert [(str(x.fecha), x.hora, x.artista) for x in e][:2] == [("2026-11-21", "22:30", "BAI BANG"),
                                                                  ("2026-11-27", "22:30", "FLAMMA SORA")]
    assert len(e) == 5 and e[-1].hora == "22:00" and e[0].invitados == ["TORQUË"]
    assert e[0].sala == "The RockLab" and e[0].ciudad == "Coslada"
    assert e[0].url == "https://www.therocklab.es/event-details/bai-bang-torque"


def test_municipal_pozuelo_fichas():
    # la tarjeta no dice el género: la ficha decide. Paquito D'Rivera es un concierto; la ópera escenificada y el
    # teatro, no. "El imitador (Cancelado)" no entra
    from scraper.sources import municipios as mu
    lista = mu.pozuelo_lista(html("pozuelo_mira_2026_11"), "https://cultura.pozuelodealarcon.org/teatro-mira/x",
                             date(2026, 11, 21))
    titulos = [t for _, t, _, _ in lista]
    assert "Paquito D´Rivera Trío" in titulos and not any("imitador" in t for t in titulos)
    fichas = {"paquito-drivera-trio": "pozuelo_ficha_paquito",
              "la-opera-de-los-tres-centavos-con-coque-malla": "pozuelo_ficha_opera",
              "campeones-2-en-el-teatro-si-lorca-levantara-la-cabeza": "pozuelo_ficha_campeones"}

    class C:
        today = date(2026, 11, 21)

        def get(self, url):
            if "/agenda/" in url:
                slug = url.rsplit("/", 1)[1]
                return html(fichas[slug]) if slug in fichas else "<main>Visita guiada</main>"
            return html("pozuelo_mira_2026_11")
    e = {x.artista: x for x in mu.pozuelo(C(), "https://cultura.pozuelodealarcon.org/teatro-mira/x", "Pozuelo")}
    assert (str(e["Paquito D´Rivera Trío"].fecha), e["Paquito D´Rivera Trío"].hora) == ("2026-11-28", "19:30")
    assert e["Paquito D´Rivera Trío"].sala == "Teatro MIRA"
    assert "Concierto de Santa Cecilia: Sonidos de gala" in e
    assert not any("ópera" in a.lower() or "Campeones" in a for a in e)


def test_hoja_publica_de_conciertos():
    from scraper.sources.agregadores import HOJA, hoja_parse
    e = {x.artista: x for x in hoja_parse((FIX / "hoja_conciertos.csv").read_text(encoding="utf-8"), HOJA,
                                          date(2026, 11, 21))}
    b = e["Beth Orton"]
    assert (str(b.fecha), b.sala, b.precio, b.hora, b.ciudad) == ("2026-11-16", "Villanos", "31,30 €", None, "Madrid")
    p = e["Las Pichonas"]
    assert p.invitados == ["4 Patas", "Superchock"] and p.hora == "13:00" and p.precio is None   # "????"
    assert e["Miss Blanche"].precio == "Gratis"
    assert e["Los Pintores"].precio is None and e["Los Pintores"].hora == "19:30"   # "el precio es un limón"
    # la duda de la hoja sobre la fecha queda a la vista
    assert "a saber cuándo es" in e["Destroyer"].nota


def test_madness_diciembre_2026():
    # el título es el propio enlace (a.product-title) y la sala va en negrita con la dirección pegada detrás
    evs = {e.artista: e for e in rm.madness_parse(html("madness_2026_12"), "u", date(2026, 12, 19))}
    assert len(evs) == 4
    s = evs["SLIFT"]
    assert (str(s.fecha), s.sala, s.ciudad, s.precio, s.hora) == ("2027-02-05", "Copérnico", "Madrid", "20,00 €", None)
    assert evs["Obscura"].sala == "Revi Live"


def test_madness_no_repite_si_la_pagina_2_es_la_1():
    from datetime import timedelta
    from scraper.sources.base import Ctx

    class F:
        def __init__(self):
            self.urls = []

        def get(self, url, **kw):
            self.urls.append(url)
            return html("madness")   # ?page=2, 3… devuelven lo mismo que la primera
    f = F()
    evs = list(rm.madness(Ctx(fetcher=f, today=HOY, horizon=HOY + timedelta(days=400))))
    unicos = rm.madness_parse(html("madness"), "u", HOY)
    assert len(evs) == len(unicos) and len(f.urls) <= 2


def test_laganzua_anio_siguiente_por_su_pagina_del_anio():
    # "enero-2027" enseñaba enero de 2026: el año en curso va por meses y los siguientes, por la página del año
    from scraper.sources import agregadores as ag
    from scraper.sources.base import Ctx

    class F:
        def __init__(self):
            self.urls = []

        def get(self, url, **kw):
            self.urls.append(url)
            if url.endswith("/2027"):
                return html("laganzua_2027")
            return "<html></html>"
    f = F()
    evs = list(ag.laganzua(Ctx(fetcher=f, today=date(2026, 12, 19), horizon=date(2027, 3, 31))))
    assert "https://www.laganzua.net/conciertos/madrid/diciembre-2026" in f.urls
    assert not any("enero-2027" in u or "febrero-2027" in u for u in f.urls)
    assert "https://www.laganzua.net/conciertos/madrid/2027" in f.urls
    assert len(evs) == 20 and min(e.fecha for e in evs) == date(2027, 1, 2)


def test_circo_price():
    # tarjetas: solo "Música"; la ficha da inicio y fin con año; un rango sale en su primera fecha con aviso
    tarjetas = salas.price_tarjetas(html("price_programacion"), salas.PRICE)
    assert {t["categoria"] for t in tarjetas} == {"Circo", "Música"}
    m = next(t for t in tarjetas if t["titulo"] == "MARWÁN")
    assert m["url"] == "https://www.teatrocircoprice.es/programacion/marwan-2" and "madrid-destino" in m["entradas"]
    assert salas.price_ficha(html("price_ficha_marwan")) == (date(2027, 1, 21), date(2027, 1, 29))
    from datetime import timedelta
    from scraper.sources.base import Ctx

    class F:
        def get(self, url, **kw):
            if "?page=" in url:
                return "<html></html>"
            return html("price_programacion") if url == salas.PRICE else html("price_ficha_marwan")
    evs = list(salas.price(Ctx(fetcher=F(), today=date(2026, 12, 19), horizon=date(2027, 12, 31))))
    assert {e.artista for e in evs} == {"MARWÁN", "RUFUS T. FIREFLY"}   # el circo no
    e = next(x for x in evs if x.artista == "MARWÁN")
    assert e.fecha == date(2027, 1, 21) and e.hora is None and "la última el 29/1" in e.nota
    assert [e.fecha.day for e in evs if e.artista == "MARWÁN"] == [21, 29]   # el primer día y el último


def test_la_hora_del_blues_solo_madrid():
    from scraper.sources.otras import LHB, lhb_parse
    evs = lhb_parse(html("lahoradelblues_agenda"), LHB, date(2026, 12, 19))
    assert len(evs) == 19 and {e.ciudad for e in evs} == {"Madrid"}   # Barcelona, Valencia… fuera
    d = next(e for e in evs if e.artista == "Doctor Velvet Revival")
    assert (str(d.fecha), d.sala, d.precio, d.hora) == ("2026-12-19", "Sala Villanos", "18 €", None)
    assert next(e for e in evs if e.artista == "Del Toro Blues Band").precio == "Entrada libre"
