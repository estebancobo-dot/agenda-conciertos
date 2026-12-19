"""Tolerancia a fallos de las fuentes: reintento dentro de la ejecución y caché de la última lectura completa."""
from datetime import date

from scraper import pipeline as P
from scraper.model import RawEvent, Source

HOY = date(2026, 9, 29)
HOR = date(2027, 1, 27)


class Bloqueo(Exception):
    pass


class F:
    """Fetcher mínimo para las fuentes de prueba."""
    def olvidar(self, url):
        pass

    def robots_status(self, url):
        return "ok"


def fuente(sid, parser):
    return Source(sid, sid.upper(), f"https://{sid}.test/", "sala", 1, "alta", sid, parser)


def ev(dia, artista, sid):
    return RawEvent(fecha=date(2026, 10, dia), artista=artista, url=f"https://{sid}.test/x", sala="Sala X", fuente=sid)


def test_reintento_dentro_de_la_ejecucion():
    llamadas = {"n": 0}

    def intermitente(ctx):
        llamadas["n"] += 1
        if llamadas["n"] == 1:
            raise Bloqueo("403 Client Error: Forbidden")
        yield ev(17, "Grupo A", "b")

    eventos, res = P.rastrear([fuente("b", intermitente)], F(), HOY, HOR, {}, pausa_reintento=0)
    assert res["b"]["funciono"] and res["b"]["reintento"] == "funcionó en el 2.º intento"
    assert [e.artista for e in eventos["b"]] == ["Grupo A"]


def test_fuente_caida_usa_su_ultima_lectura_completa():
    cache = {}
    s = fuente("g", None)
    # día 1: se lee bien → se guarda en caché
    eventos = {"g": [ev(17, "Hällas", "g"), ev(20, "Larsen", "g")]}
    res = {"g": {"funciono": True, "completa": True, "estado": "ok"}}
    P.completar_con_cache([s], eventos, res, HOY, HOR, cache)
    assert len(cache["g"]["eventos"]) == 2
    # día 2: 403 → sus conciertos siguen entrando, avisando de que son de la última lectura
    eventos = {"g": []}
    res = {"g": {"funciono": False, "completa": False, "estado": "bloqueado_403"}}
    P.completar_con_cache([s], eventos, res, date(2026, 9, 30), HOR, cache)
    assert [e.artista for e in eventos["g"]] == ["Hällas", "Larsen"]
    assert res["g"]["desde_cache"] == 2 and res["g"]["cache_fecha"] == "2026-09-29"
    assert "última lectura completa" in eventos["g"][0].nota
    # lectura parcial: se completa solo con lo que falta
    eventos = {"g": [ev(17, "Hällas", "g")]}
    res = {"g": {"funciono": True, "completa": False, "estado": "ok"}}
    P.completar_con_cache([s], eventos, res, date(2026, 9, 30), HOR, cache)
    assert sorted(e.artista for e in eventos["g"]) == ["Hällas", "Larsen"] and res["g"]["desde_cache"] == 1


def test_cache_caducada_no_se_usa():
    cache = {"g": {"fecha": "2026-09-01", "eventos": [ev(17, "Viejo", "g").to_dict()]}}
    eventos, res = {"g": []}, {"g": {"funciono": False, "completa": False}}
    P.completar_con_cache([fuente("g", None)], eventos, res, HOY, HOR, cache)
    assert eventos["g"] == []  # más de 14 días: la fuente pudo cambiar o desaparecer


def test_fuentes_no_leidas_en_un_reintento_entran_sin_aviso():
    cache = {"ok": {"fecha": "2026-09-29", "eventos": [ev(17, "Sabbat", "ok").to_dict()]}}
    eventos, res = {}, {"ok": {"funciono": True, "completa": True, "no_leida": True}}
    P.completar_con_cache([fuente("ok", None)], eventos, res, HOY, HOR, cache, no_leidas={"ok"})
    assert [e.artista for e in eventos["ok"]] == ["Sabbat"] and not eventos["ok"][0].nota
    assert cache["ok"]["fecha"] == "2026-09-29"  # no se reescribe con datos no leídos hoy


def test_avisos_de_fuentes():
    from datetime import date as d
    from scraper.pipeline import informe_fuentes
    s = fuente("mev", None)
    recs = [{"id": str(i), "fecha": "2026-10-01", "fuentes": [{"id": "mev"}]} for i in range(5)]
    hist = {"mev": {"ultima_ok": "2026-09-25", "ultimo_conteo": 40}}
    # lee, pero muchos menos de lo habitual: la primera pasada no avisa (puede ser un rato), la segunda seguida sí
    h2 = dict(hist)
    f = informe_fuentes([s], {"mev": {"funciono": True, "brutos": 5}}, recs, set(), h2, d(2026, 9, 30))[0]
    assert f["aviso"] is None
    f = informe_fuentes([s], {"mev": {"funciono": True, "brutos": 5}}, recs, set(), h2, d(2026, 9, 30))[0]
    assert "muchos menos" in f["aviso"]
    # un fallo de un rato, ayer leída bien: sin aviso; si vuelve a fallar en la siguiente pasada, aviso
    h3 = {"mev": {"ultima_ok": "2026-09-30", "ultimo_conteo": 40}}
    assert informe_fuentes([s], {"mev": {"funciono": False}}, [], set(), h3, d(2026, 9, 30))[0]["aviso"] is None
    assert "posible cambio" in informe_fuentes([s], {"mev": {"funciono": False}}, [], set(), h3, d(2026, 9, 30))[0]["aviso"]
    # si se lee bien entre medias, la cuenta vuelve a empezar
    h4 = {"mev": {"ultima_ok": "2026-09-30", "ultimo_conteo": 40}}
    informe_fuentes([s], {"mev": {"funciono": False}}, [], set(), h4, d(2026, 9, 30))
    informe_fuentes([s], {"mev": {"funciono": True, "brutos": 40}}, recs * 8, set(), h4, d(2026, 9, 30))
    assert informe_fuentes([s], {"mev": {"funciono": False}}, [], set(), h4, d(2026, 9, 30))[0]["aviso"] is None
    # las pasadas que no la leen (arrastran el resultado de la última) no cuentan como más fallos
    h6 = {"mev": {"ultima_ok": "2026-09-30", "ultimo_conteo": 40}}
    informe_fuentes([s], {"mev": {"funciono": False}}, [], set(), h6, d(2026, 9, 30))
    for _ in range(3):
        f = informe_fuentes([s], {"mev": {"funciono": False, "no_leida": True}}, [], set(), h6, d(2026, 9, 30))[0]
    assert f["aviso"] is None
    # una agenda de un solo concierto que se queda en 0 (ya pasó): sin aviso
    h5 = {"mev": {"ultima_ok": "2026-09-29", "ultimo_conteo": 1}}
    for _ in range(3):
        f = informe_fuentes([s], {"mev": {"funciono": True, "brutos": 0}}, [], set(), h5, d(2026, 9, 30))[0]
    assert f["aviso"] is None
    # varios días sin leerse
    f = informe_fuentes([s], {"mev": {"funciono": False}}, [], set(), dict(hist), d(2026, 9, 30))[0]
    assert "5 días" in f["aviso"]
    # normal: sin aviso
    f = informe_fuentes([s], {"mev": {"funciono": True, "brutos": 40}}, recs * 8, set(), dict(hist), d(2026, 9, 30))[0]
    assert f["aviso"] is None


def test_restos_de_mala_descodificacion_no_quedan_como_cancelados():
    from datetime import date as d
    from scraper.pipeline import conciliar
    s = fuente("revi", None)
    fantasma = {"id": "x1", "fecha": "2026-11-19", "artista": "Brujer├Ła", "sala": "Revi Live", "invitados": [],
                "fuentes": [{"id": "revi"}], "estado": "1_fuente", "notas": [], "hora": None}
    out = conciliar([], [fantasma], d(2026, 9, 30), {"revi": {"completa": True}}, {"revi": s})
    assert out == []


def test_utf8_sin_declarar_no_se_adivina(monkeypatch):
    import requests
    from scraper.fetch import Fetcher
    r = requests.models.Response()
    r.status_code, r._content, r.encoding = 200, "Brujería · Eskóbula".encode("utf-8"), None
    f = Fetcher()
    monkeypatch.setattr(f.session, "request", lambda *a, **k: r)
    assert f.get("https://revi.test/agenda", check_robots=False) == "Brujería · Eskóbula"
    # una web realmente en latin-1 (no es UTF-8 válido) se sigue leyendo bien
    r2 = requests.models.Response()
    html = "<html><body><h1>Agenda de conciertos</h1><p>Brujería en la sala, próximo sábado. Información y "
    html += "entradas en taquilla.</p></body></html>"
    r2.status_code, r2._content, r2.encoding = 200, html.encode("latin-1"), None
    monkeypatch.setattr(f.session, "request", lambda *a, **k: r2)
    assert "Brujería" in f.get("https://revi.test/otra", check_robots=False)


def test_fuente_que_publica_menos_a_proposito(monkeypatch):
    # Total Stage pasó a enseñar solo los 60 más próximos: lo habitual se cuenta desde esa fecha y no avisa siempre
    from datetime import date as d
    from scraper import pipeline as Pp
    monkeypatch.setitem(Pp.HABITUAL_DESDE, "mev", "2026-09-28")
    s = fuente("mev", None)
    recs = [{"id": str(i), "fecha": "2026-10-01", "fuentes": [{"id": "mev"}]} for i in range(5)]
    h = {"mev": {"ultima_ok": "2026-09-25", "ultimo_conteo": 40}, "_fallos": {"mev": 3}}
    for _ in range(2):
        f = Pp.informe_fuentes([s], {"mev": {"funciono": True, "brutos": 5}}, recs, set(), h, d(2026, 9, 30))[0]
        assert f["aviso"] is None
    assert h["mev"] == {"ultima_ok": "2026-09-30", "ultimo_conteo": 5, "campos": None} and "mev" not in h["_fallos"]
