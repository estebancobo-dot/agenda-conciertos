# Validación de la web publicada — 2027-01-02 13:24 UTC

https://estebancobo-dot.github.io/agenda-conciertos/ · código de main 2.55.0 · móvil con 4G lenta y CPU 6x

**163 bien · 2 avisos · 0 fallos**

## Publicación

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ⚠️ | Conciertos sin clasificar | 13.4 | aviso > 5 % / fallo > 15 % | 394 de 2939 |
| ⚠️ | Conciertos sin ningún estilo | 30.6 | aviso > 30 % / fallo > 60 % | 900 de 2939 |
| ✅ | index.html publicado = el de main | — |  |  |
| ✅ | sw.js publicado = el de main | — |  |  |
| ✅ | Datos de la agenda recientes | 0.1 | aviso > 26 h / fallo > 50 h |  |
| ✅ | Conciertos próximos publicados | 2939 |  | mínimo 500 |
| ✅ | Ids únicos | 0 |  |  |
| ✅ | Cada concierto con id, fecha y artista | 0 |  |  |
| ✅ | Conciertos sin sala ni municipio | 0 |  |  |
| ✅ | Conciertos sin sala (la agenda no la dice) | 5 |  | Ensemble de Voces Stell en Mer (Madrid), Concierto Extraordinario de Añ (Majadahonda), ALMA, CATALINA DE ARAGÓN (Alcalá de Henares), Música y Teatro Mujeres y homb (Las Rozas de Madrid) |
| ✅ | Imágenes solo por https | 0 |  |  |
| ✅ | Fichero de detalle de cada día | 0 |  |  |
| ✅ | El detalle trae todos los conciertos del día | 0 |  |  |
| ✅ | Detalle y agenda coinciden | 0 |  |  |
| ✅ | Miniaturas y fotos propias servidas | 0 |  |  |
| ✅ | Conciertos próximos sin origen del artista (ni confirmado ni estimado) | 20.8 | aviso > 30 % / fallo > 50 % | 611 de 2939; además 586 deducidos (nombre, grupo local, tributo…) |
| ✅ | Conciertos en 'Otros' (sin género propio) | 0.5 | aviso > 3 % / fallo > 10 % | 16 de 2939 |
| ✅ | Conciertos con etiqueta genérica ("Pop / Rock", "Músicas negras") | 5.8 | aviso > 8 % / fallo > 25 % | 169 de 2939 |
| ✅ | Última lectura completa de las agendas | 2.8 | aviso > 27 h / fallo > 50 h |  |
| ✅ | Fuentes sin alertas | 0 |  |  |

## Funcional

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ✅ | La cabecera dice cuántos conciertos hay y cuándo se actualizó | 2939 conciertos · actualizado 2 ene, 14:17 |  |  |
| ✅ | Semana: salen justo los conciertos de los datos (con los filtros puestos) | 106 de 106 |  | faltan [] sobran [] días sin pintar 0 |
| ✅ | Semana: todos de esa semana y en orden de fecha | 0 |  |  |
| ✅ | Ficha: artista y sala de los datos | Maraya Zydeco |  | esperado 'Maraya Zydeco' en 'La Coquette' |
| ✅ | Ficha: enlaza a sus fuentes | 1 de 1 |  |  |
| ✅ | Filtro de un solo grupo (clásica y lírica): solo salen de ese grupo | 25 tarjetas |  | 0 de otros grupos |
| ✅ | 'Borrar filtros' deja la agenda sin filtros | — |  |  |
| ✅ | Subgéneros: buscando y marcando dos estilos de géneros distintos salen justo sus conciertos | ['Brit Pop', 'Mod']: 4 de 4 |  | {'n': 4, 'malos': 0, 'esperados': 4} |
| ✅ | Subgénero «(general)»: salen los del género sin estilo concreto, y solo esos | Rock y metal (general): 334 |  | {'n': 334, 'malos': 0} |
| ✅ | Tributos: su estilo como subgénero (todos tienen uno) | 277 tributos, 47 de rock |  | {'n': 277, 'sin': 0, 'rock': 47, 'ej': []} |
| ✅ | Buscar un artista lo encuentra | QUIQUE NIVEIRO y ROCIO ENHE |  |  |
| ✅ | Buscar encuentra también conciertos de géneros ocultos por el filtro | Concierto de versiones |  |  |
| ✅ | Filtros de origen: España, Latinoamérica, internacional y sin confirmar cuadran | 2939 de 2939 |  | {'total': 2939, 'es': 1233, 'lat': 88, 'ext': 331, 'nc': 611, 'na': 676, 'otra': 0} |
| ✅ | Mes: la lista del día son los conciertos de ese día | 23 de 23 |  |  |
| ✅ | Ficha: el enlace de compra de la página de entradas es el botón principal | Comprar entradas en Ticket&Roll ↗ |  | {'ok': True, 'texto': 'Comprar entradas en Ticket&Roll ↗', 'agotado': False, 'aviso': True} |
| ✅ | A media lista, el menú ☰ se abre a la vista | — |  |  |
| ✅ | A media lista, Filtros abre la hoja sin mover la lista | — |  |  |
| ✅ | A media lista, la lupa abre la búsqueda en la cabecera lista para escribir, sin mover la lista | — |  |  |
| ✅ | Buscar desde media lista y cancelar: vuelve a la misma tarjeta | 34 resultados |  |  |
| ✅ | Festivales: insignia y cartel en la ficha | 'FESTIVAL HONKY METAL FEST': 2 de 2 |  |  |
| ✅ | Teloneros: el concierto sale al filtrar por el género del telonero (y la tarjeta lo dice) | pop e indie el 2027-01-03 |  | {'sale': True, 'tag': True} |
| ✅ | Salas: lista, búsqueda, página de la sala con su programación y Volver | 258 salas · La Riviera: 109 conciertos · volver a #salas |  | {'nombre': 'La Riviera', 'cards': 109, 'esperadas': 109, 'ics': 'calendario/sala-la-riviera.ics', 'lateral': 0, 'filtro': ['La Riviera']} |
| ✅ | Calendario de la sala: suscripción (webcal, Google, Outlook) y .ics válido con sus conciertos | 112 eventos en calendario/sala-la-riviera.ics |  | ['webcal://estebancobo-dot.github.io/agenda-conciertos/calendario/sala-la-riviera.ics', 'https://calendar.google.com/calendar/render?cid=webcal%3A%2F%2Festebancobo-dot.github.io%2Fagenda-conciertos%2F |
| ✅ | Calendarios por género: uno por género y se descargan | 20 géneros · 638 eventos en calendario/genero-rock-y-metal.i |  | {'n': 20, 'ics': 'calendario/genero-rock-y-metal.ics', 'ok': True, 'ev': 638} |
| ✅ | Historial de cambios en la ficha (y aviso en la tarjeta) | 85 conciertos con cambios · 28 dicHora: 22:00 → 21:00 |  | ['28 dicHora: 22:00 → 21:00', '3 octAparece en la agenda'] |
| ✅ | Fin de semana: viernes a domingo de la semana (también al cambiar de año), lo que dicen los datos | 2 de 2 bien |  |  |
| ✅ | Todos: todos los conciertos desde hoy en orden, con su total, pintado progresivo y saltos por meses | 1671 de 2939 conciertos desde hoy · 35 pintados al abrir · 1 |  | {'pintadas': 35, 'orden': True, 'desdeHoy': True, 'n': 1671, 'cab': '1671 de 2939 conciertos desde hoy', 'meses': 6, 'lateral': 0, 'salto': {'mes': '2027-02', 'dia': '2027-02-01', 'marcado': True}} |
| ✅ | Confirmación: nivel y motivos en la ficha; filtro 'Solo confirmados' | 1258 confirmados · 1300 probables · 381 sin confirmar · fich |  | {'con': 2939, 'n': 96, 'c': 1258, 'p': 1300, 's': 381, 'bien': True} |
| ✅ | Estado de estilo y origen en la ficha (sin etiqueta si es un dato conocido) y recuento en Fuentes (N3/N4) | ficha: ['No aplica'] · ['Estilo', 'Dato conocido: 2132'] |  | Datos de cada concierto
Estilo
Dato conocido: 2132
Estimado: 260
No aplica: 184
No encontrado: 404
Origen
Dato conocido: 999
Estimado: 666
No aplica: 678
No encontrado: 637
Hora
Dato conocido: 2521
Es |
| ✅ | Conflicto de fecha en la tarjeta y la ficha | 2 fechas |  | ⚠ Las webs no coinciden
Fecha
viernes, 22 de enero
8 webs: Condeduque, conciertos.club, JacksOnLive, Festify Indie, MariskalRock, Inverfest
jueves, 21 de enero
1 web: JacksOnLive
JacksOnLive anuncia u |
| ✅ | Nivel del concierto: «gran formato» en la tarjeta y nivel con su porqué en la ficha | 118 de gran formato · 'Movistar Arena: gran recinto' |  |  |
| ✅ | Fase B: guardar en Mis conciertos (★), Novedades y artistas similares | guardado y en la lista: True · ★: 1 · 246 conciertos nuevos  |  |  |
| ✅ | Informe se abre | — |  |  |
| ✅ | Paso de días, semanas, meses y años (con cambios de hora y febrero) con las flechas | 103 de 103 pasos bien |  |  |
| ✅ | Enlace directo a una ficha la abre | EL PEQUEÑO DE LOS DALTON |  |  |
| ✅ | Peor caso semana del 18/01 (324 conciertos): con 'Todos' salen todos | 324 de 324 |  |  |

## UX

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ✅ | Ficha: no se queda en 'Cargando…' | — |  |  |
| ✅ | Volver (atrás del navegador) deja la lista en el concierto que abriste | — |  |  |
| ✅ | Volver (botón ‹ Volver) deja la lista en el concierto que abriste | — |  |  |
| ✅ | Ficha con una sola foto (sin miniatura provisional encima) | 1 |  |  |
| ✅ | Filtros: al elegir géneros a mano no queda marcado ningún preajuste y el título dice 'a tu medida' | [] · '1 de 21 · a tu medida' |  |  |
| ✅ | Filtros: el preajuste por defecto ('Rock, pop y afines') queda marcado al elegirlo | ['def'] |  |  |
| ✅ | Filtros: la hoja es corta (géneros en chips; estilos en su propio panel) | 1978 | aviso > 2000 px / fallo > 3000 px |  |
| ✅ | Con filtros, la fila de chips tiene '✕ Quitar filtros' y deja la agenda sin filtros | — |  |  |
| ✅ | Chips de género: sin filtro solo el preajuste está marcado; al tocar uno se filtra por él y solo él sale relleno; al quitarlo se vuelve al preajuste | ['pre'] → ['rock y metal'] → ['pre'] |  |  |
| ✅ | Por defecto se dice cuántos conciertos de otros géneros quedan ocultos, con un botón para verlos | 1268 conciertos más de otros géneros (jazz, flamenco, soul,  |  |  |
| ✅ | Búsqueda sin resultados lo dice | — |  |  |
| ✅ | La barra dice que se está buscando | Filtrando: búsqueda «Leiva» · Quitar filtros · Compartir |  |  |
| ✅ | La búsqueda se ve dentro de la hoja de filtros | — |  |  |
| ✅ | 'Todos' (grupos) no borra la búsqueda a escondidas | — |  |  |
| ✅ | 'Borrar filtros' en la hoja quita también la búsqueda | — |  |  |
| ✅ | El cuadro de búsqueda queda vacío al borrar | — |  |  |
| ✅ | Mes: al tocar un día, su lista queda a la vista | — |  |  |
| ✅ | Semana: al bajar, la fecha completa del día se queda fija arriba | Jueves, 31 de diciembre11 conciertos |  | {'pegada': True, 'fecha': '2026-12-31', 'texto': 'Jueves, 31 de diciembre11 conciertos', 'marcado': '2026-12-31', 'alto': 170} |
| ✅ | Semana: la tira de días marca el día por el que vas | 2026-12-31 / 2026-12-31 |  |  |
| ✅ | Semana: lo fijo arriba (cabecera, tira y fecha) no ocupa más de un tercio de la pantalla | 210 | aviso > 281 px / fallo > 422 px |  |
| ✅ | Semana: tocar un día de la tira lleva justo a ese día | 2027-01-03 (pedido 2027-01-03) |  | {'pegada': True, 'fecha': '2027-01-03', 'texto': 'Mañana, domingo, 3 de enero11 conciertos', 'marcado': '2027-01-03', 'alto': 170} |
| ✅ | Día: al bajar, la fecha completa se queda fija arriba con la tira de días | Hoy, sábado, 2 de enero24 conciertos |  | {'pegada': True, 'fecha': '2027-01-02', 'texto': 'Hoy, sábado, 2 de enero24 conciertos', 'marcado': '2027-01-02', 'alto': 170} |
| ✅ | Mes: al bajar por la lista del día, su fecha completa se queda fija arriba | Hoy, sábado, 2 de enero24 conciertos |  | {'pegada': True, 'fecha': '2027-01-02', 'texto': 'Hoy, sábado, 2 de enero24 conciertos', 'marcado': None, 'alto': 109} |
| ✅ | Al bajar por la lista, Buscar y Filtros siguen a mano en la cabecera (y arriba no se duplican) | — |  |  |
| ✅ | A media lista, ‹ semana › en la cabecera: pasa a la siguiente y deja su primer día a la vista | 2027-01-04 · '4–10 ene\n156 conciertos' |  | {'fecha': '2027-01-04', 'fija': True, 'titulo': '4–10 ene\n156 conciertos', 'cabecera': True} |
| ✅ | Cambiar de día, semana o mes desde media lista deja la vista nueva desde su principio; Hoy siempre a mano | 10 de 10 casos bien |  |  |
| ✅ | Fuentes: una tarjeta por web con estado, 14 días y datos; filtros y búsqueda; sin scroll lateral | 96 de 96 webs · 37 salas · 72 salas sin web leída |  | {'n': 37, 'total': 96, 'tiras': 96, 'metricas': 96, 'lateral': 0, 'salas': 72, 'bien': True, 'esperadas': 37, 'busca': True} |
| ✅ | Saltos de diseño (CLS) | 0.048 | aviso > 0.1  / fallo > 0.25  | 0.048 a los 914 ms: #main |
| ✅ | Semana sin conciertos: lo dice | — |  |  |
| ✅ | Peor caso semana del 18/01 (324 conciertos): volver deja la lista en el concierto | — |  |  |
| ✅ | Sin scroll lateral (móvil pequeño 320 px) | 0 |  | 0 px de más |
| ✅ | Botones con tamaño de dedo (≥ 32 px) | 0 |  |  |
| ✅ | Contraste de color suficiente (modo claro) | 0 |  |  |
| ✅ | Accesibilidad (axe-core): otros problemas graves (modo claro) | 0 |  |  |
| ✅ | Sin scroll lateral (ordenador 1366 px) | 0 |  | 0 px de más |
| ✅ | Sin scroll lateral (móvil en modo oscuro) | 0 |  | 0 px de más |
| ✅ | Modo oscuro: fondo oscuro | 22 |  |  |
| ✅ | Contraste de color suficiente (modo oscuro) | 0 |  |  |
| ✅ | Accesibilidad (axe-core): otros problemas graves (modo oscuro) | 0 |  |  |
| ✅ | Modos de vista: lista, compacta y cuadrícula; la compacta enseña más conciertos; se recuerda al volver | lista: 3 · compacta: 5 · cuadricula: 2 en pantalla · guardad |  | {'lista': {'bien': True, 'enPantalla': 3}, 'compacta': {'bien': True, 'enPantalla': 5}, 'cuadricula': {'bien': True, 'enPantalla': 2}} |
| ✅ | Ordenador: la ficha se abre al lado de la lista (la lista sigue a la vista) y Escape la cierra | al lado · cerrada |  | {'hash': '#semana/2026-12-28', 'lado': True, 'marcado': True, 'lateral': 0} |

## Rendimiento

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ✅ | Conciertos con miniatura propia (servida desde la web) | 100.0 |  | de 2325 con imagen; mínimo 97 % |
| ✅ | Conciertos con foto de ficha propia (servida desde la web) | 100.0 |  | de 2325 con imagen; mínimo 97 % |
| ✅ | Primera visita: datos y lista pintados | 3479 | aviso > 5000 ms / fallo > 8000 ms |  |
| ✅ | Primera visita: LCP | 3604 | aviso > 4000 ms / fallo > 6000 ms |  |
| ✅ | Primera visita: KB descargados | 473 | aviso > 1500 KB / fallo > 3000 KB |  |
| ✅ | Bajar despacio: miniaturas sin cargar a los 0,4 s (peor pantalla) | 0 | aviso > 1 miniaturas / fallo > 3 miniaturas |  |
| ✅ | Bajar deprisa: al parar, miniaturas visibles cargadas en | 20 | aviso > 1500 ms / fallo > 3000 ms |  |
| ✅ | Cambiar de semana (mediana de 3) | 186 | aviso > 700 ms / fallo > 1500 ms |  |
| ✅ | Abrir ficha desde la lista (datos) | 181 | aviso > 500 ms / fallo > 1500 ms |  |
| ✅ | Ficha completa (fuentes y precio) | 185 | aviso > 1500 ms / fallo > 4000 ms |  |
| ✅ | Foto de la ficha tras ver la lista 2 s (mediana) | 160 | aviso > 600 ms / fallo > 1500 ms |  |
| ✅ | Fichas cuya foto ya estaba descargada al abrir | 5 |  | 5 de 5 |
| ✅ | Ficha lejana (discogs): datos | 94 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (discogs): foto | 229 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Ficha lejana (wikimedia): datos | 91 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (wikimedia): foto | 186 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Ficha lejana (conciertos.club): datos | 38 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (conciertos.club): foto | 115 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Ficha lejana (otros): datos | 53 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (otros): foto | 204 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Ficha lejana (sin foto): datos | 63 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (madridenvivo): datos | 49 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (madridenvivo): foto | 161 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Filtros: abrir la hoja | 226 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: 'Ninguno' | 85 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: aplicar | 170 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: borrar filtros | 185 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: 'Los de siempre' | 83 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: chip de grupo | 188 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Vista mes | 123 | aviso > 700 ms / fallo > 1500 ms |  |
| ✅ | Todos: pintar la lista | 148 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Segunda visita: lista pintada | 1161 | aviso > 1500 ms / fallo > 3000 ms |  |
| ✅ | Segunda visita: miniaturas visibles cargadas | 78 | aviso > 800 ms / fallo > 2500 ms |  |
| ✅ | Bloqueo de JavaScript más largo (CPU 6x) | 245 | aviso > 300 ms / fallo > 1000 ms |  |
| ✅ | Imágenes que no cargan | 0.0 | aviso > 1 % / fallo > 5 % |  |
| ✅ | Enlace directo a una ficha (visita nueva) | 3627 | aviso > 5000 ms / fallo > 9000 ms |  |
| ✅ | Vista día sin caché: miniaturas visibles cargadas (peor de 3 fechas al azar) | 19 | aviso > 1000 ms / fallo > 2500 ms | [6, 19, 4] |
| ✅ | Vista mes sin caché: miniaturas visibles cargadas (peor de 3 fechas al azar) | 21 | aviso > 1000 ms / fallo > 2500 ms | [8, 21, 16] |
| ✅ | Ficha sin caché: foto desde que se ve la ficha (peor de 4 al azar) | 99 | aviso > 1200 ms / fallo > 2500 ms | [92, 53, 99, 96] ['estebancobo-dot.github.io', 'estebancobo-dot.github.io', 'estebancobo-dot.github.io', 'estebancobo-dot.github.io'] |
| ✅ | Imágenes de las listas pedidas fuera de la web (wsrv.nl, agendas) | 0 |  |  |
| ✅ | Peor caso semana del 18/01 (324 conciertos): pintar con 'Todos' | 247 | aviso > 700 ms / fallo > 1500 ms |  |
| ✅ | Peor caso semana del 18/01 (324 conciertos): miniaturas de la primera pantalla | 36 | aviso > 1000 ms / fallo > 2500 ms |  |
| ✅ | Peor caso semana del 18/01 (324 conciertos): bajando despacio, miniaturas sin cargar a los 0,4 s (peor pantalla) | 0 | aviso > 1 miniaturas / fallo > 3 miniaturas | 52 pantallas; peores [0, 0, 0]; pantallas con alguna sin cargar: 0 |
| ✅ | Peor caso semana del 18/01 (324 conciertos): bloqueo de JavaScript más largo al bajar | 0 | aviso > 300 ms / fallo > 1000 ms |  |
| ✅ | Peor caso semana del 18/01 (324 conciertos): bajando seguido, miniaturas a la vista sin cargar | 0.0 | aviso > 5 % / fallo > 15 % | 0 de 351 vistas en 12 s |
| ✅ | Peor caso semana del 18/01 (324 conciertos): bajando deprisa, al parar miniaturas visibles cargadas en | 98 | aviso > 1000 ms / fallo > 2500 ms |  |
| ✅ | Peor caso semana del 18/01 (324 conciertos): foto de una ficha del final de la lista | 193 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Peor caso semana del 18/01 (324 conciertos): imágenes pedidas fuera de la web | 0 |  |  |
| ✅ | Peor caso día 23/01 (98 conciertos): miniaturas de la primera pantalla | 210 | aviso > 1000 ms / fallo > 2500 ms |  |
| ✅ | Peor caso día 23/01 (98 conciertos): bajando despacio, miniaturas sin cargar a los 0,4 s (peor pantalla) | 0 | aviso > 1 miniaturas / fallo > 3 miniaturas | 17 pantallas |
| ✅ | Peor caso mes 01/2027 (1329 conciertos), día 16/01: al tocar el día, miniaturas visibles cargadas | 96 | aviso > 1000 ms / fallo > 2500 ms | desde el toque: 988 ms |

## Fallos

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ✅ | Enlace a un concierto que ya no existe: lo dice y deja volver | — |  |  |
| ✅ | Detalle que no llega: se ve la ficha básica y avisa | — |  | ‹ Volver CD Foto: (imagen del anuncio) Concierto de versiones No se pudieron cargar las fuentes y el precio: comprueba la conexión. 📅 sábado, 2 de eneroEmpieza  |
| ✅ | Fotos que no cargan: sin iconos de imagen rota | 0 |  |  |
| ✅ | Agenda que no llega: mensaje claro para recargar | — |  | No se pudieron cargar los datos (data/concerts.json). Comprueba la conexión y recarga la página. |
| ✅ | Agenda lenta: indica 'Cargando…' y luego se pinta | — |  |  |
| ✅ | Sin taxonomía de estilos: la agenda sigue funcionando | — |  |  |
| ✅ | Sin conexión: la agenda se abre con la copia guardada | 93 | aviso > 4500 ms / fallo > 8000 ms |  |
| ✅ | Sin conexión: se ven los conciertos | — |  |  |
| ✅ | Sin conexión: una ficha no guardada avisa en vez de quedarse cargando | — |  | ‹ Volver Foto: (imagen del anuncio) La Carbonería del Galván. Die Antwoord ​ No se pudieron cargar las fuentes y el precio: comprueba la conexión. 📅 jueves, 1 d |
| ✅ | Errores de JavaScript en todo el recorrido | 0 |  |  |

## Seguridad

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ✅ | La web declara su política de seguridad del contenido | — |  |  |
| ✅ | La política no bloquea nada de la propia web | 0 |  |  |

## Otros

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ✅ | Enlaces a las fuentes responden | 0 |  |  |
| ✅ | Próximos 10 días: conciertos con enlace de compra directo | 107 de 412 |  | con cartel de gira 75, con hora 339 |
| ✅ | Todo por https (sin contenido mixto) | 0 |  |  |
| ✅ | Miniaturas de las agendas a través del proxy | 0 de 0 |  |  |
| ✅ | Errores en la consola | 0 |  |  |
