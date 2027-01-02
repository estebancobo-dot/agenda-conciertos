"""Salas que se leían a medias o con el año mal, y fuentes nuevas (enero de 2027). Páginas reales recortadas."""
import json
from datetime import date
from pathlib import Path

from scraper.normalize import infer_year, parse_fecha_texto
from scraper.sources import otras, promotoras as pr, salas
from scraper.sources.base import Ctx

FIX = Path(__file__).parent / "fixtures"
HOY = date(2027, 1, 2)


def lee(n: str) -> str:
    return (FIX / n).read_text(encoding="utf-8")


def test_anio_sin_anio_a_principios_de_enero():
    # "28 diciembre", leído el 2 de enero, es de hace cinco días: no de dentro de un año
    assert infer_year(28, 12, HOY) == 2026 and parse_fecha_texto("lunes 28 diciembre", HOY) == date(2026, 12, 28)
    assert infer_year(3, 1, HOY) == 2027 and infer_year(15, 3, HOY) == 2027
    assert infer_year(3, 1, date(2026, 12, 20)) == 2027   # y en diciembre, enero sigue siendo el siguiente
    assert infer_year(1, 11, date(2026, 12, 1)) == 2026


def test_el_sol_por_su_calendario_ics():
    e = salas.elsol_ics(lee("elsol_events.ics"), salas.ELSOL, HOY)
    assert [(str(x.fecha), x.hora, x.artista) for x in e][:2] == [
        ("2027-01-02", "20:00", "SEX MUSEUM"), ("2027-01-03", "20:30", "PERRI XMAS: DONDE ANTES BAILABAN")]
    assert e[1].invitados == ["SALMONETES ENFADADOS", "SANTIAGO DE ARANDA"]   # línea partida del .ics
    assert not any("Elements" in x.artista for x in e)   # clubbing
    assert e[0].url == "https://salaelsol.com/eventos/sex-museum-3/"
    assert salas.elsol_ics(lee("elsol_events.ics"), salas.ELSOL, date(2027, 2, 1)) == []   # lo pasado no entra


def test_conciertos_de_otros_anios_de_el_sol_se_eliminan():
    from scraper.pipeline import _anio_mal_deducido, conciliar
    falso = {"id": "a", "fecha": "2027-01-08", "artista": "NORWEN", "sala": "Sala El Sol", "notas": [],
             "fuentes": [{"id": "elsol", "url": "u"}], "estado": "posiblemente cancelado",
             "primera_vez_visto": "2026-10-10", "ultima_vez_visto": "2026-10-11"}
    assert _anio_mal_deducido(falso)
    assert conciliar([], [falso], HOY, {"elsol": {"funciono": False}}, {}) == []
    # un cancelado de verdad (otras webs, o visto después) se sigue mostrando como tal
    assert not _anio_mal_deducido({**falso, "fuentes": [{"id": "elsol"}, {"id": "songkick"}]})
    assert not _anio_mal_deducido({**falso, "primera_vez_visto": "2027-01-05"})
    assert not _anio_mal_deducido({**falso, "estado": "1_fuente"})


def test_movistar_arena_programacion_de_conciertos():
    e = salas.movistar_programa(lee("movistar_programacion.html"), salas.MOVISTAR, HOY)
    x = next(x for x in e if x.artista == "Warcry")
    assert (str(x.fecha), x.hora, x.sala) == ("2027-01-09", "20:30", "Movistar Arena")
    assert x.url.startswith("https://www.movistararena.es/programacion/evento/warcry") and x.entradas
    assert len(e) == 6


def test_moby_dick_programacion_completa():
    e = salas.mobydick_programa(lee("mobydick_programacion.html"), salas.MOBYDICK, HOY)
    assert [(str(x.fecha), x.hora, x.artista) for x in e][:2] == [
        ("2027-01-02", "19:00", "LA CHICA DE AYER"), ("2027-01-05", "20:00", "LOS PERROSTRATOS")]
    assert e[0].precio == "13,20 € anticipada" and "baila.fm" in e[0].entradas
    assert (str(e[-1].fecha), e[-1].hora) == ("2027-04-25", "19:30")


def test_galileo_lista_completa_sin_humor():
    e = otras.galileo_programa(lee("galileo_programacion.html"), "u", HOY)
    assert "Luis Ramiro con Banda" in [x.artista for x in e] and "La Cuota Comedy" not in [x.artista for x in e]
    assert {x.fecha.month for x in e} == {1, 2} and {x.fecha.year for x in e} == {2027}   # año del separador del mes


class F:
    def __init__(self, f):
        self.f, self.urls = f, []

    def get(self, url, **kw):
        self.urls.append(url)
        return self.f(url)


def test_riviera_por_la_api_y_sin_los_que_cambian_de_sala():
    evs = {"total_pages": 1, "events": [
        {"title": "Cariño (Cambio de Sala)", "start_date": "2027-01-07 21:00:00", "url": "a"},
        {"title": "Sienna (SOLD OUT)", "start_date": "2027-01-08 21:00:00", "url": "b"}]}
    e = list(salas.riviera(Ctx(fetcher=F(lambda u: json.dumps(evs)), today=HOY, horizon=date(2027, 7, 1))))
    assert [(x.artista, x.hora, x.sala) for x in e] == [("Sienna", "21:00", "La Riviera")]


def test_clamores_sigue_el_enlace_siguiente():
    f = F(lambda u: '<a href="?abc1_page=2">Siguiente</a>' if "page" not in u else "<p>fin</p>")
    assert list(salas.clamores(Ctx(fetcher=f, today=HOY, horizon=date(2027, 7, 1)))) == []
    assert f.urls == ["https://www.salaclamores.es/calendario", "https://www.salaclamores.es/calendario?abc1_page=2"]


def test_inverfest():
    e = pr.inverfest_parse(lee("inverfest.html"), pr.INVERFEST, HOY)
    assert [(str(x.fecha), x.hora, x.artista, x.sala) for x in e][:2] == [
        ("2027-01-07", "21:00", "Bulo", "Sala El Sol"), ("2027-01-07", "21:00", "Cariño", "La Sala del Movistar Arena")]
    assert len(e) == 3 and "oneboxtds" in e[0].entradas   # el ya celebrado no


def test_ochoymedio_houston_y_dice():
    o = pr.ochoymedio_parse(lee("ochoymedio.html"), pr.OCHOYMEDIO, HOY)
    assert (str(o[1].fecha), o[1].artista, o[1].sala, o[1].precio) == (
        "2027-01-22", "AXOLOTES MEXICANOS", "Sala Changó", "17,60 €")
    h = pr.houston_parse(lee("houston.html"), pr.HOUSTON, HOY)   # el de Barcelona, fuera
    assert [(str(x.fecha), x.hora, x.artista, x.sala) for x in h] == [
        ("2027-01-15", "20:30", "Martin Kohlstedt", "Teatro San Pol"), ("2027-02-27", "19:00", "HENGE", "Sala Villanos")]
    d = {x.artista: x for x in pr.dice_parse(lee("dice.html"), pr.DICE, HOY)}
    assert d["Sex Museum"].hora == "20:00" and d["Sex Museum"].precio == "28,08 €"
    assert d["The New Raemon"].sala == "Sala Clamores"   # sin "en MAZO"


def test_libertad8_solo_conciertos():
    e = pr.libertad8_parse(lee("libertad8.html"), pr.LIBERTAD8, HOY)
    assert [(str(x.fecha), x.hora, x.artista, x.sala) for x in e] == [("2027-01-02", "13:00", "eulalia", "Café Libertad 8")]


def test_letras_nordicas_y_polacas_al_comparar_nombres():
    from scraper.normalize import norm
    assert norm("Underøath") == norm("Underoath") == "underoath"
    assert norm("MGŁA") == "mgla" and norm("Trentemøller") == "trentemoller" and norm("Mötley Crüe") == "motley crue"


def test_validacion_repite_antes_de_dar_un_fallo():
    txt = (Path(__file__).parent.parent / "tools" / "validar_web.py").read_text(encoding="utf-8")
    assert txt.index("    ronda()\n") < txt.index("primera = fallos()") < txt.index("solo falló una de las dos veces")
