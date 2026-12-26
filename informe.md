# Validación de la web publicada — 2026-12-26 18:48 UTC

https://estebancobo-dot.github.io/agenda-conciertos/ · código de main 2.55.0 · móvil con 4G lenta y CPU 6x

**164 bien · 1 avisos · 0 fallos**

## Publicación

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ⚠️ | Conciertos sin clasificar | 12.2 | aviso > 5 % / fallo > 15 % | 330 de 2706 |
| ✅ | index.html publicado = el de main | — |  |  |
| ✅ | sw.js publicado = el de main | — |  |  |
| ✅ | Datos de la agenda recientes | 0.3 | aviso > 26 h / fallo > 50 h |  |
| ✅ | Conciertos próximos publicados | 2706 |  | mínimo 500 |
| ✅ | Ids únicos | 0 |  |  |
| ✅ | Cada concierto con id, fecha y artista | 0 |  |  |
| ✅ | Conciertos sin sala ni municipio | 0 |  |  |
| ✅ | Conciertos sin sala (la agenda no la dice) | 17 |  | Coro en Plaza del Duque de Pas (Madrid), Coro en Plaza de Lima (Madrid), Coro en Plaza de Cuzco (Madrid), Rebeca Rods & Black Light Gosp (Majadahonda) |
| ✅ | Imágenes solo por https | 0 |  |  |
| ✅ | Fichero de detalle de cada día | 0 |  |  |
| ✅ | El detalle trae todos los conciertos del día | 0 |  |  |
| ✅ | Detalle y agenda coinciden | 0 |  |  |
| ✅ | Miniaturas y fotos propias servidas | 0 |  |  |
| ✅ | Conciertos próximos sin origen del artista (ni confirmado ni estimado) | 17.9 | aviso > 30 % / fallo > 50 % | 484 de 2706; además 490 deducidos (nombre, grupo local, tributo…) |
| ✅ | Conciertos en 'Otros' (sin género propio) | 0.6 | aviso > 3 % / fallo > 10 % | 15 de 2706 |
| ✅ | Conciertos con etiqueta genérica ("Pop / Rock", "Músicas negras") | 6.1 | aviso > 8 % / fallo > 25 % | 164 de 2706 |
| ✅ | Conciertos sin ningún estilo | 26.5 | aviso > 30 % / fallo > 60 % | 718 de 2706 |
| ✅ | Última lectura completa de las agendas | 0.3 | aviso > 27 h / fallo > 50 h |  |
| ✅ | Fuentes sin alertas | 0 |  |  |

## Funcional

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ✅ | La cabecera dice cuántos conciertos hay y cuándo se actualizó | 2706 conciertos · actualizado 26 dic, 19:31 |  |  |
| ✅ | Semana: salen justo los conciertos de los datos (con los filtros puestos) | 118 de 118 |  | faltan [] sobran [] días sin pintar 0 |
| ✅ | Semana: todos de esa semana y en orden de fecha | 0 |  |  |
| ✅ | Ficha: artista y sala de los datos | PERRI XMAS: RAW |  | esperado 'PERRI XMAS: RAW' en 'Sala El Sol' |
| ✅ | Ficha: enlaza a sus fuentes | 4 de 4 |  |  |
| ✅ | Filtro de un solo grupo (clásica y lírica): solo salen de ese grupo | 32 tarjetas |  | 0 de otros grupos |
| ✅ | 'Borrar filtros' deja la agenda sin filtros | — |  |  |
| ✅ | Subgéneros: buscando y marcando dos estilos de géneros distintos salen justo sus conciertos | ['Mod', 'Italo-Disco']: 4 de 4 |  | {'n': 4, 'malos': 0, 'esperados': 4} |
| ✅ | Subgénero «(general)»: salen los del género sin estilo concreto, y solo esos | Rock y metal (general): 267 |  | {'n': 267, 'malos': 0} |
| ✅ | Tributos: su estilo como subgénero (todos tienen uno) | 249 tributos, 37 de rock |  | {'n': 249, 'sin': 0, 'rock': 37, 'ej': []} |
| ✅ | Buscar un artista lo encuentra | Concierto de Blues |  |  |
| ✅ | Buscar encuentra también conciertos de géneros ocultos por el filtro | The Walkers |  |  |
| ✅ | Filtros de origen: España, Latinoamérica, internacional y sin confirmar cuadran | 2706 de 2706 |  | {'total': 2706, 'es': 1143, 'lat': 87, 'ext': 331, 'nc': 484, 'na': 661, 'otra': 0} |
| ✅ | Mes: la lista del día son los conciertos de ese día | 17 de 17 |  |  |
| ✅ | Ficha: el enlace de compra de la página de entradas es el botón principal | Comprar entradas en Mutick ↗ |  | {'ok': True, 'texto': 'Comprar entradas en Mutick ↗', 'agotado': False, 'aviso': True} |
| ✅ | A media lista, el menú ☰ se abre a la vista | — |  |  |
| ✅ | A media lista, Filtros abre la hoja sin mover la lista | — |  |  |
| ✅ | A media lista, la lupa abre la búsqueda en la cabecera lista para escribir, sin mover la lista | — |  |  |
| ✅ | Buscar desde media lista y cancelar: vuelve a la misma tarjeta | 30 resultados |  |  |
| ✅ | Festivales: insignia y cartel en la ficha | 'FESTIVAL LOOP NYD FESTIVAL 2027 2027': 35 de 35 |  |  |
| ✅ | Teloneros: el concierto sale al filtrar por el género del telonero (y la tarjeta lo dice) | pop e indie el 2026-12-29 |  | {'sale': True, 'tag': True} |
| ✅ | Salas: lista, búsqueda, página de la sala con su programación y Volver | 236 salas · Sala El Sol: 175 conciertos · volver a #salas |  | {'nombre': 'Sala El Sol', 'cards': 175, 'esperadas': 175, 'ics': 'calendario/sala-sala-el-sol.ics', 'lateral': 0, 'filtro': ['La Riviera']} |
| ✅ | Calendario de la sala: suscripción (webcal, Google, Outlook) y .ics válido con sus conciertos | 181 eventos en calendario/sala-sala-el-sol.ics |  | ['webcal://estebancobo-dot.github.io/agenda-conciertos/calendario/sala-sala-el-sol.ics', 'https://calendar.google.com/calendar/render?cid=webcal%3A%2F%2Festebancobo-dot.github.io%2Fagenda-conciertos%2 |
| ✅ | Calendarios por género: uno por género y se descargan | 20 géneros · 593 eventos en calendario/genero-rock-y-metal.i |  | {'n': 20, 'ics': 'calendario/genero-rock-y-metal.ics', 'ok': True, 'ev': 593} |
| ✅ | Historial de cambios en la ficha (y aviso en la tarjeta) | 138 conciertos con cambios · 19 dicPrecio: 35€ → 39 € |  | ['19 dicPrecio: 35€ → 39 €', '29 septAparece en la agenda'] |
| ✅ | Fin de semana: viernes a domingo de la semana (también al cambiar de año), lo que dicen los datos | 2 de 2 bien |  |  |
| ✅ | Todos: todos los conciertos desde hoy en orden, con su total, pintado progresivo y saltos por meses | 1483 de 2706 conciertos desde hoy · 38 pintados al abrir · 1 |  | {'pintadas': 38, 'orden': True, 'desdeHoy': True, 'n': 1483, 'cab': '1483 de 2706 conciertos desde hoy', 'meses': 7, 'lateral': 0, 'salto': {'mes': '2027-01', 'dia': '2027-01-01', 'marcado': True}} |
| ✅ | Confirmación: nivel y motivos en la ficha; filtro 'Solo confirmados' | 940 confirmados · 1233 probables · 533 sin confirmar · ficha |  | {'con': 2706, 'n': 86, 'c': 940, 'p': 1233, 's': 533, 'bien': True} |
| ✅ | Estado de estilo y origen en la ficha (sin etiqueta si es un dato conocido) y recuento en Fuentes (N3/N4) | ficha: ['Estimado', 'No encontrado'] · ['Estilo', 'Dato cono |  | Datos de cada concierto
Estilo
Dato conocido: 1958
Estimado: 236
No aplica: 219
No encontrado: 330
Origen
Dato conocido: 1023
Estimado: 556
No aplica: 663
No encontrado: 501
Hora
Dato conocido: 2240
E |
| ✅ | Conflicto de fecha en la tarjeta y la ficha | 2 fechas |  | ⚠ Las webs no coinciden
Fecha
sábado, 30 de enero
1 web: Tempo Audiophile Club
miércoles, 13 de enero
1 web: Madrid en Vivo
La web oficial de la sala lo anuncia otro día. Confírmalo allí antes de ir. |
| ✅ | Nivel del concierto: «gran formato» en la tarjeta y nivel con su porqué en la ficha | 122 de gran formato · 'Movistar Arena: gran recinto' |  |  |
| ✅ | Fase B: guardar en Mis conciertos (★), Novedades y artistas similares | guardado y en la lista: True · ★: 1 · 43 conciertos nuevos · |  |  |
| ✅ | Informe se abre | — |  |  |
| ✅ | Paso de días, semanas, meses y años (con cambios de hora y febrero) con las flechas | 103 de 103 pasos bien |  |  |
| ✅ | Enlace directo a una ficha la abre | MALVADOS |  |  |
| ✅ | Peor caso semana del 18/01 (262 conciertos): con 'Todos' salen todos | 262 de 262 |  |  |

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
| ✅ | Por defecto se dice cuántos conciertos de otros géneros quedan ocultos, con un botón para verlos | 1223 conciertos más de otros géneros (jazz, flamenco, soul,  |  |  |
| ✅ | Búsqueda sin resultados lo dice | — |  |  |
| ✅ | La barra dice que se está buscando | Filtrando: búsqueda «Leiva» · Quitar filtros · Compartir |  |  |
| ✅ | La búsqueda se ve dentro de la hoja de filtros | — |  |  |
| ✅ | 'Todos' (grupos) no borra la búsqueda a escondidas | — |  |  |
| ✅ | 'Borrar filtros' en la hoja quita también la búsqueda | — |  |  |
| ✅ | El cuadro de búsqueda queda vacío al borrar | — |  |  |
| ✅ | Mes: al tocar un día, su lista queda a la vista | — |  |  |
| ✅ | Semana: al bajar, la fecha completa del día se queda fija arriba | Viernes, 25 de diciembre10 conciertos |  | {'pegada': True, 'fecha': '2026-12-25', 'texto': 'Viernes, 25 de diciembre10 conciertos', 'marcado': '2026-12-25', 'alto': 170} |
| ✅ | Semana: la tira de días marca el día por el que vas | 2026-12-25 / 2026-12-25 |  |  |
| ✅ | Semana: lo fijo arriba (cabecera, tira y fecha) no ocupa más de un tercio de la pantalla | 210 | aviso > 281 px / fallo > 422 px |  |
| ✅ | Semana: tocar un día de la tira lleva justo a ese día | 2026-12-27 (pedido 2026-12-27) |  | {'pegada': True, 'fecha': '2026-12-27', 'texto': 'Mañana, domingo, 27 de diciembre17 conciertos', 'marcado': '2026-12-27', 'alto': 170} |
| ✅ | Día: al bajar, la fecha completa se queda fija arriba con la tira de días | Hoy, sábado, 26 de diciembre38 conciertos |  | {'pegada': True, 'fecha': '2026-12-26', 'texto': 'Hoy, sábado, 26 de diciembre38 conciertos', 'marcado': '2026-12-26', 'alto': 170} |
| ✅ | Mes: al bajar por la lista del día, su fecha completa se queda fija arriba | Hoy, sábado, 26 de diciembre38 conciertos |  | {'pegada': True, 'fecha': '2026-12-26', 'texto': 'Hoy, sábado, 26 de diciembre38 conciertos', 'marcado': None, 'alto': 109} |
| ✅ | Al bajar por la lista, Buscar y Filtros siguen a mano en la cabecera (y arriba no se duplican) | — |  |  |
| ✅ | A media lista, ‹ semana › en la cabecera: pasa a la siguiente y deja su primer día a la vista | 2026-12-28 · '28 dic–3 ene\n93 conciertos' |  | {'fecha': '2026-12-28', 'fija': True, 'titulo': '28 dic–3 ene\n93 conciertos', 'cabecera': True} |
| ✅ | Cambiar de día, semana o mes desde media lista deja la vista nueva desde su principio; Hoy siempre a mano | 10 de 10 casos bien |  |  |
| ✅ | Fuentes: una tarjeta por web con estado, 14 días y datos; filtros y búsqueda; sin scroll lateral | 89 de 89 webs · 34 salas · 63 salas sin web leída |  | {'n': 34, 'total': 89, 'tiras': 89, 'metricas': 89, 'lateral': 0, 'salas': 63, 'bien': True, 'esperadas': 34, 'busca': True} |
| ✅ | Saltos de diseño (CLS) | 0 | aviso > 0.1  / fallo > 0.25  |  |
| ✅ | Semana sin conciertos: lo dice | — |  |  |
| ✅ | Peor caso semana del 18/01 (262 conciertos): volver deja la lista en el concierto | — |  |  |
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
| ✅ | Ordenador: la ficha se abre al lado de la lista (la lista sigue a la vista) y Escape la cierra | al lado · cerrada |  | {'hash': '#semana/2026-12-21', 'lado': True, 'marcado': True, 'lateral': 0} |

## Rendimiento

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ✅ | Conciertos con miniatura propia (servida desde la web) | 100.0 |  | de 2094 con imagen; mínimo 97 % |
| ✅ | Conciertos con foto de ficha propia (servida desde la web) | 100.0 |  | de 2094 con imagen; mínimo 97 % |
| ✅ | Primera visita: datos y lista pintados | 3560 | aviso > 5000 ms / fallo > 8000 ms |  |
| ✅ | Primera visita: LCP | 3664 | aviso > 4000 ms / fallo > 6000 ms |  |
| ✅ | Primera visita: KB descargados | 471 | aviso > 1500 KB / fallo > 3000 KB |  |
| ✅ | Bajar despacio: miniaturas sin cargar a los 0,4 s (peor pantalla) | 0 | aviso > 1 miniaturas / fallo > 3 miniaturas |  |
| ✅ | Bajar deprisa: al parar, miniaturas visibles cargadas en | 21 | aviso > 1500 ms / fallo > 3000 ms |  |
| ✅ | Cambiar de semana (mediana de 3) | 195 | aviso > 700 ms / fallo > 1500 ms |  |
| ✅ | Abrir ficha desde la lista (datos) | 257 | aviso > 500 ms / fallo > 1500 ms |  |
| ✅ | Ficha completa (fuentes y precio) | 263 | aviso > 1500 ms / fallo > 4000 ms |  |
| ✅ | Foto de la ficha tras ver la lista 2 s (mediana) | 122 | aviso > 600 ms / fallo > 1500 ms |  |
| ✅ | Fichas cuya foto ya estaba descargada al abrir | 5 |  | 5 de 5 |
| ✅ | Ficha lejana (discogs): datos | 123 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (discogs): foto | 158 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Ficha lejana (wikimedia): datos | 118 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (wikimedia): foto | 145 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Ficha lejana (otros): datos | 85 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (otros): foto | 177 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Ficha lejana (conciertos.club): datos | 63 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (conciertos.club): foto | 70 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Ficha lejana (sin foto): datos | 36 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (madridenvivo): datos | 157 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (madridenvivo): foto | 162 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Filtros: abrir la hoja | 239 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: 'Ninguno' | 115 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: aplicar | 195 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: borrar filtros | 211 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: 'Los de siempre' | 107 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: chip de grupo | 162 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Vista mes | 186 | aviso > 700 ms / fallo > 1500 ms |  |
| ✅ | Todos: pintar la lista | 175 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Segunda visita: lista pintada | 1103 | aviso > 1500 ms / fallo > 3000 ms |  |
| ✅ | Segunda visita: miniaturas visibles cargadas | 78 | aviso > 800 ms / fallo > 2500 ms |  |
| ✅ | Bloqueo de JavaScript más largo (CPU 6x) | 230 | aviso > 300 ms / fallo > 1000 ms |  |
| ✅ | Imágenes que no cargan | 0.0 | aviso > 1 % / fallo > 5 % |  |
| ✅ | Enlace directo a una ficha (visita nueva) | 3703 | aviso > 5000 ms / fallo > 9000 ms |  |
| ✅ | Vista día sin caché: miniaturas visibles cargadas (peor de 3 fechas al azar) | 32 | aviso > 1000 ms / fallo > 2500 ms | [4, 32, 4] |
| ✅ | Vista mes sin caché: miniaturas visibles cargadas (peor de 3 fechas al azar) | 7 | aviso > 1000 ms / fallo > 2500 ms | [7, 6, 5] |
| ✅ | Ficha sin caché: foto desde que se ve la ficha (peor de 4 al azar) | 86 | aviso > 1200 ms / fallo > 2500 ms | [73, 81, 86, 61] ['estebancobo-dot.github.io', 'estebancobo-dot.github.io', 'estebancobo-dot.github.io', 'estebancobo-dot.github.io'] |
| ✅ | Imágenes de las listas pedidas fuera de la web (wsrv.nl, agendas) | 0 |  |  |
| ✅ | Peor caso semana del 18/01 (262 conciertos): pintar con 'Todos' | 225 | aviso > 700 ms / fallo > 1500 ms |  |
| ✅ | Peor caso semana del 18/01 (262 conciertos): miniaturas de la primera pantalla | 23 | aviso > 1000 ms / fallo > 2500 ms |  |
| ✅ | Peor caso semana del 18/01 (262 conciertos): bajando despacio, miniaturas sin cargar a los 0,4 s (peor pantalla) | 0 | aviso > 1 miniaturas / fallo > 3 miniaturas | 43 pantallas; peores [0, 0, 0]; pantallas con alguna sin cargar: 0 |
| ✅ | Peor caso semana del 18/01 (262 conciertos): bloqueo de JavaScript más largo al bajar | 0 | aviso > 300 ms / fallo > 1000 ms |  |
| ✅ | Peor caso semana del 18/01 (262 conciertos): bajando seguido, miniaturas a la vista sin cargar | 0.0 | aviso > 5 % / fallo > 15 % | 0 de 342 vistas en 12 s |
| ✅ | Peor caso semana del 18/01 (262 conciertos): bajando deprisa, al parar miniaturas visibles cargadas en | 71 | aviso > 1000 ms / fallo > 2500 ms |  |
| ✅ | Peor caso semana del 18/01 (262 conciertos): foto de una ficha del final de la lista | 308 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Peor caso semana del 18/01 (262 conciertos): imágenes pedidas fuera de la web | 0 |  |  |
| ✅ | Peor caso día 23/01 (85 conciertos): miniaturas de la primera pantalla | 91 | aviso > 1000 ms / fallo > 2500 ms |  |
| ✅ | Peor caso día 23/01 (85 conciertos): bajando despacio, miniaturas sin cargar a los 0,4 s (peor pantalla) | 0 | aviso > 1 miniaturas / fallo > 3 miniaturas | 15 pantallas |
| ✅ | Peor caso mes 01/2027 (1082 conciertos), día 16/01: al tocar el día, miniaturas visibles cargadas | 83 | aviso > 1000 ms / fallo > 2500 ms | desde el toque: 1001 ms |

## Fallos

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ✅ | Enlace a un concierto que ya no existe: lo dice y deja volver | — |  |  |
| ✅ | Detalle que no llega: se ve la ficha básica y avisa | — |  | ‹ Volver THE BANG No se pudieron cargar las fuentes y el precio: comprueba la conexión. 📅 sábado, 26 de diciembreEmpieza en 4 h 39 min 00:30 h 📍 Thundercat Madr |
| ✅ | Fotos que no cargan: sin iconos de imagen rota | 0 |  |  |
| ✅ | Agenda que no llega: mensaje claro para recargar | — |  | No se pudieron cargar los datos (data/concerts.json). Comprueba la conexión y recarga la página. |
| ✅ | Agenda lenta: indica 'Cargando…' y luego se pinta | — |  |  |
| ✅ | Sin taxonomía de estilos: la agenda sigue funcionando | — |  |  |
| ✅ | Sin conexión: la agenda se abre con la copia guardada | 118 | aviso > 4500 ms / fallo > 8000 ms |  |
| ✅ | Sin conexión: se ven los conciertos | — |  |  |
| ✅ | Sin conexión: una ficha no guardada avisa en vez de quedarse cargando | — |  | ‹ Volver Foto: (imagen del anuncio) Orquesta Sinfónica de Madrid No se pudieron cargar las fuentes y el precio: comprueba la conexión. 📅 jueves, 24 de junio Hor |
| ✅ | Errores de JavaScript en todo el recorrido | 0 |  |  |

## Seguridad

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ✅ | La web declara su política de seguridad del contenido | — |  |  |
| ✅ | La política no bloquea nada de la propia web | 0 |  |  |

## Otros

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ✅ | Enlaces a las fuentes responden | 1 |  | https://madridenvivo.com/evento/rincon-del-arte-nuevo-pop-rock-10/ (404) |
| ✅ | Próximos 10 días: conciertos con enlace de compra directo | 63 de 360 |  | con cartel de gira 64, con hora 287 |
| ✅ | Todo por https (sin contenido mixto) | 0 |  |  |
| ✅ | Miniaturas de las agendas a través del proxy | 0 de 0 |  |  |
| ✅ | Errores en la consola | 0 |  |  |
