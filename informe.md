# Validación de la web publicada — 2026-12-19 20:48 UTC

https://estebancobo-dot.github.io/agenda-conciertos/ · código de main 2.55.0 · móvil con 4G lenta y CPU 6x

**161 bien · 2 avisos · 1 fallos**

## Publicación

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ❌ | informe.json legible | — |  | Expecting value: line 2 column 1 (char 1) |
| ⚠️ | Conciertos sin sala (la agenda no la dice) | 33 |  | Coro de Cámara Stellarum en Me (Madrid), Coro en Plaza del Perú (Madrid), Gala de Navidad. Montserrat Ma (Las Rozas de Madrid), Concierto de Navidad en la par (Madrid) |
| ⚠️ | Conciertos sin clasificar | 11.6 | aviso > 5 % / fallo > 15 % | 311 de 2686 |
| ✅ | index.html publicado = el de main | — |  |  |
| ✅ | sw.js publicado = el de main | — |  |  |
| ✅ | Datos de la agenda recientes | 4.6 | aviso > 26 h / fallo > 50 h |  |
| ✅ | Conciertos próximos publicados | 2686 |  | mínimo 500 |
| ✅ | Ids únicos | 0 |  |  |
| ✅ | Cada concierto con id, fecha y artista | 0 |  |  |
| ✅ | Conciertos sin sala ni municipio | 0 |  |  |
| ✅ | Imágenes solo por https | 0 |  |  |
| ✅ | Fichero de detalle de cada día | 0 |  |  |
| ✅ | El detalle trae todos los conciertos del día | 0 |  |  |
| ✅ | Detalle y agenda coinciden | 0 |  |  |
| ✅ | Miniaturas y fotos propias servidas | 0 |  |  |
| ✅ | Conciertos próximos sin origen del artista (ni confirmado ni estimado) | 16.6 | aviso > 30 % / fallo > 50 % | 445 de 2686; además 465 deducidos (nombre, grupo local, tributo…) |
| ✅ | Conciertos en 'Otros' (sin género propio) | 0.7 | aviso > 3 % / fallo > 10 % | 18 de 2686 |
| ✅ | Conciertos con etiqueta genérica ("Pop / Rock", "Músicas negras") | 4.1 | aviso > 8 % / fallo > 25 % | 110 de 2686 |
| ✅ | Conciertos sin ningún estilo | 25.4 | aviso > 30 % / fallo > 60 % | 682 de 2686 |

## Funcional

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ✅ | La cabecera dice cuántos conciertos hay y cuándo se actualizó | 2686 conciertos · actualizado 19 dic, 17:12 |  |  |
| ✅ | Semana: salen justo los conciertos de los datos (con los filtros puestos) | 223 de 223 |  | faltan [] sobran [] días sin pintar 0 |
| ✅ | Semana: todos de esa semana y en orden de fecha | 0 |  |  |
| ✅ | Ficha: artista y sala de los datos | Billboard Nº1 2026 |  | esperado 'Billboard Nº1 2026' en 'Pabellon 12 & 14, IFEMA Madrid' |
| ✅ | Ficha: enlaza a sus fuentes | 1 de 1 |  |  |
| ✅ | Filtro de un solo grupo (rock y metal): solo salen de ese grupo | 75 tarjetas |  | 0 de otros grupos |
| ✅ | 'Borrar filtros' deja la agenda sin filtros | — |  |  |
| ✅ | Subgéneros: buscando y marcando dos estilos de géneros distintos salen justo sus conciertos | ['Oi', 'Funk Metal']: 4 de 4 |  | {'n': 4, 'malos': 0, 'esperados': 4} |
| ✅ | Subgénero «(general)»: salen los del género sin estilo concreto, y solo esos | Rock y metal (general): 197 |  | {'n': 197, 'malos': 0} |
| ✅ | Tributos: su estilo como subgénero (todos tienen uno) | 255 tributos, 40 de rock |  | {'n': 255, 'sin': 0, 'rock': 40, 'ej': []} |
| ✅ | Buscar un artista lo encuentra | HIJOS DE OVERON |  |  |
| ✅ | Buscar encuentra también conciertos de géneros ocultos por el filtro | Concierto de versiones |  |  |
| ✅ | Filtros de origen: España, Latinoamérica, internacional y sin confirmar cuadran | 2686 de 2686 |  | {'total': 2686, 'es': 1112, 'lat': 81, 'ext': 323, 'nc': 445, 'na': 725, 'otra': 0} |
| ✅ | Mes: la lista del día son los conciertos de ese día | 9 de 9 |  |  |
| ✅ | Ficha: el enlace de compra de la página de entradas es el botón principal | Comprar entradas en Geeticket ↗ |  | {'ok': True, 'texto': 'Comprar entradas en Geeticket ↗', 'agotado': False, 'aviso': True} |
| ✅ | A media lista, el menú ☰ se abre a la vista | — |  |  |
| ✅ | A media lista, Filtros abre la hoja sin mover la lista | — |  |  |
| ✅ | A media lista, la lupa abre la búsqueda en la cabecera lista para escribir, sin mover la lista | — |  |  |
| ✅ | Buscar desde media lista y cancelar: vuelve a la misma tarjeta | 36 resultados |  |  |
| ✅ | Festivales: insignia y cartel en la ficha | 'FESTIVAL Masters Of Hardcore 2026 en Fabrik 2026': 23 de 23 |  |  |
| ✅ | Teloneros: el concierto sale al filtrar por el género del telonero (y la tarjeta lo dice) | electrónica el 2026-12-19 |  | {'sale': True, 'tag': True} |
| ✅ | Salas: lista, búsqueda, página de la sala con su programación y Volver | 254 salas · Sala El Sol: 176 conciertos · volver a #salas |  | {'nombre': 'Sala El Sol', 'cards': 176, 'esperadas': 176, 'ics': 'calendario/sala-sala-el-sol.ics', 'lateral': 0, 'filtro': ['La Riviera']} |
| ✅ | Calendario de la sala: suscripción (webcal, Google, Outlook) y .ics válido con sus conciertos | 183 eventos en calendario/sala-sala-el-sol.ics |  | ['webcal://estebancobo-dot.github.io/agenda-conciertos/calendario/sala-sala-el-sol.ics', 'https://calendar.google.com/calendar/render?cid=webcal%3A%2F%2Festebancobo-dot.github.io%2Fagenda-conciertos%2 |
| ✅ | Calendarios por género: uno por género y se descargan | 20 géneros · 543 eventos en calendario/genero-rock-y-metal.i |  | {'n': 20, 'ics': 'calendario/genero-rock-y-metal.ics', 'ok': True, 'ev': 543} |
| ✅ | Historial de cambios en la ficha (y aviso en la tarjeta) | 105 conciertos con cambios · 12 dicPrecio: Anticipada: 10€ T |  | ['12 dicPrecio: Anticipada: 10€ Taquilla: 12€ → 11 €', '26 novAparece en el cartel: ANA FRANCO', '25 novAparece en el cartel: La Joya', '21 novAparece en la agenda'] |
| ✅ | Fin de semana: viernes a domingo de la semana (también al cambiar de año), lo que dicen los datos | 2 de 2 bien |  |  |
| ✅ | Todos: todos los conciertos desde hoy en orden, con su total, pintado progresivo y saltos por meses | 1395 de 2686 conciertos desde hoy · 69 pintados al abrir · 1 |  | {'pintadas': 69, 'orden': True, 'desdeHoy': True, 'n': 1395, 'cab': '1395 de 2686 conciertos desde hoy', 'meses': 7, 'lateral': 0, 'salto': {'mes': '2027-01', 'dia': '2027-01-01', 'marcado': True}} |
| ✅ | Confirmación: nivel y motivos en la ficha; filtro 'Solo confirmados' | 939 confirmados · 1224 probables · 523 sin confirmar · ficha |  | {'con': 2686, 'n': 98, 'c': 939, 'p': 1224, 's': 523, 'bien': True} |
| ✅ | Estado de estilo y origen en la ficha (sin etiqueta si es un dato conocido) y recuento en Fuentes (N3/N4) | ficha: ['No aplica'] · ['Estilo', 'Dato conocido: 1971'] |  | Datos de cada concierto
Estilo
Dato conocido: 1971
Estimado: 175
No aplica: 255
No encontrado: 309
Origen
Dato conocido: 1006
Estimado: 527
No aplica: 726
No encontrado: 451
Hora
Dato conocido: 2288
E |
| ✅ | Conflicto de fecha en la tarjeta y la ficha | 2 fechas |  | ⚠ Las webs no coinciden
Fecha
martes, 22 de diciembre
5 webs: conciertos.club, Conciertos por Madrid, Songkick Madrid, JacksOnLive
lunes, 21 de diciembre
1 web: Movistar Arena
La web oficial de la sal |
| ✅ | Nivel del concierto: «gran formato» en la tarjeta y nivel con su porqué en la ficha | 127 de gran formato · 'Live Las Ventas: gran recinto' |  |  |
| ✅ | Fase B: guardar en Mis conciertos (★), Novedades y artistas similares | guardado y en la lista: True · ★: 1 · 83 conciertos nuevos · |  |  |
| ✅ | Informe se abre | — |  |  |
| ✅ | Paso de días, semanas, meses y años (con cambios de hora y febrero) con las flechas | 103 de 103 pasos bien |  |  |
| ✅ | Enlace directo a una ficha la abre | SEMILLA NEGRA |  |  |
| ✅ | Peor caso semana del 21/12 (289 conciertos): con 'Todos' salen todos | 289 de 289 |  |  |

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
| ✅ | Por defecto se dice cuántos conciertos de otros géneros quedan ocultos, con un botón para verlos | 1291 conciertos más de otros géneros (jazz, flamenco, soul,  |  |  |
| ✅ | Búsqueda sin resultados lo dice | — |  |  |
| ✅ | La barra dice que se está buscando | Filtrando: búsqueda «Leiva» · Quitar filtros · Compartir |  |  |
| ✅ | La búsqueda se ve dentro de la hoja de filtros | — |  |  |
| ✅ | 'Todos' (grupos) no borra la búsqueda a escondidas | — |  |  |
| ✅ | 'Borrar filtros' en la hoja quita también la búsqueda | — |  |  |
| ✅ | El cuadro de búsqueda queda vacío al borrar | — |  |  |
| ✅ | Mes: al tocar un día, su lista queda a la vista | — |  |  |
| ✅ | Semana: al bajar, la fecha completa del día se queda fija arriba | Viernes, 18 de diciembre43 conciertos |  | {'pegada': True, 'fecha': '2026-12-18', 'texto': 'Viernes, 18 de diciembre43 conciertos', 'marcado': '2026-12-18', 'alto': 170} |
| ✅ | Semana: la tira de días marca el día por el que vas | 2026-12-18 / 2026-12-18 |  |  |
| ✅ | Semana: lo fijo arriba (cabecera, tira y fecha) no ocupa más de un tercio de la pantalla | 210 | aviso > 281 px / fallo > 422 px |  |
| ✅ | Semana: tocar un día de la tira lleva justo a ese día | 2026-12-20 (pedido 2026-12-20) |  | {'pegada': True, 'fecha': '2026-12-20', 'texto': 'Mañana, domingo, 20 de diciembre35 conciertos', 'marcado': '2026-12-20', 'alto': 170} |
| ✅ | Día: al bajar, la fecha completa se queda fija arriba con la tira de días | Hoy, sábado, 19 de diciembre69 conciertos |  | {'pegada': True, 'fecha': '2026-12-19', 'texto': 'Hoy, sábado, 19 de diciembre69 conciertos', 'marcado': '2026-12-19', 'alto': 170} |
| ✅ | Mes: al bajar por la lista del día, su fecha completa se queda fija arriba | Hoy, sábado, 19 de diciembre69 conciertos |  | {'pegada': True, 'fecha': '2026-12-19', 'texto': 'Hoy, sábado, 19 de diciembre69 conciertos', 'marcado': None, 'alto': 109} |
| ✅ | Al bajar por la lista, Buscar y Filtros siguen a mano en la cabecera (y arriba no se duplican) | — |  |  |
| ✅ | A media lista, ‹ semana › en la cabecera: pasa a la siguiente y deja su primer día a la vista | 2026-12-21 · '21–27 dic\n105 conciertos' |  | {'fecha': '2026-12-21', 'fija': True, 'titulo': '21–27 dic\n105 conciertos', 'cabecera': True} |
| ✅ | Cambiar de día, semana o mes desde media lista deja la vista nueva desde su principio; Hoy siempre a mano | 10 de 10 casos bien |  |  |
| ✅ | Fuentes: una tarjeta por web con estado, 14 días y datos; filtros y búsqueda; sin scroll lateral | 89 de 89 webs · 34 salas · 61 salas sin web leída |  | {'n': 34, 'total': 89, 'tiras': 89, 'metricas': 89, 'lateral': 0, 'salas': 61, 'bien': True, 'esperadas': 34, 'busca': True} |
| ✅ | Saltos de diseño (CLS) | 0 | aviso > 0.1  / fallo > 0.25  |  |
| ✅ | Semana sin conciertos: lo dice | — |  |  |
| ✅ | Peor caso semana del 21/12 (289 conciertos): volver deja la lista en el concierto | — |  |  |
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
| ✅ | Ordenador: la ficha se abre al lado de la lista (la lista sigue a la vista) y Escape la cierra | al lado · cerrada |  | {'hash': '#semana/2026-12-14', 'lado': True, 'marcado': True, 'lateral': 0} |

## Rendimiento

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ✅ | Conciertos con miniatura propia (servida desde la web) | 100.0 |  | de 2127 con imagen; mínimo 97 % |
| ✅ | Conciertos con foto de ficha propia (servida desde la web) | 100.0 |  | de 2127 con imagen; mínimo 97 % |
| ✅ | Primera visita: datos y lista pintados | 3515 | aviso > 5000 ms / fallo > 8000 ms |  |
| ✅ | Primera visita: LCP | 3608 | aviso > 4000 ms / fallo > 6000 ms |  |
| ✅ | Primera visita: KB descargados | 484 | aviso > 1500 KB / fallo > 3000 KB |  |
| ✅ | Bajar despacio: miniaturas sin cargar a los 0,4 s (peor pantalla) | 0 | aviso > 1 miniaturas / fallo > 3 miniaturas |  |
| ✅ | Bajar deprisa: al parar, miniaturas visibles cargadas en | 43 | aviso > 1500 ms / fallo > 3000 ms |  |
| ✅ | Cambiar de semana (mediana de 3) | 224 | aviso > 700 ms / fallo > 1500 ms |  |
| ✅ | Abrir ficha desde la lista (datos) | 136 | aviso > 500 ms / fallo > 1500 ms |  |
| ✅ | Ficha completa (fuentes y precio) | 140 | aviso > 1500 ms / fallo > 4000 ms |  |
| ✅ | Foto de la ficha tras ver la lista 2 s (mediana) | 147 | aviso > 600 ms / fallo > 1500 ms |  |
| ✅ | Fichas cuya foto ya estaba descargada al abrir | 5 |  | 5 de 5 |
| ✅ | Ficha lejana (sin foto): datos | 58 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (discogs): datos | 108 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (discogs): foto | 118 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Ficha lejana (conciertos.club): datos | 35 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (conciertos.club): foto | 59 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Ficha lejana (wikimedia): datos | 92 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (wikimedia): foto | 96 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Ficha lejana (otros): datos | 80 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (otros): foto | 83 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Ficha lejana (madridenvivo): datos | 129 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (madridenvivo): foto | 136 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Filtros: abrir la hoja | 233 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: 'Ninguno' | 95 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: aplicar | 152 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: borrar filtros | 183 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: 'Los de siempre' | 94 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: chip de grupo | 159 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Vista mes | 184 | aviso > 700 ms / fallo > 1500 ms |  |
| ✅ | Todos: pintar la lista | 157 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Segunda visita: lista pintada | 739 | aviso > 1500 ms / fallo > 3000 ms |  |
| ✅ | Segunda visita: miniaturas visibles cargadas | 100 | aviso > 800 ms / fallo > 2500 ms |  |
| ✅ | Bloqueo de JavaScript más largo (CPU 6x) | 232 | aviso > 300 ms / fallo > 1000 ms |  |
| ✅ | Imágenes que no cargan | 0.0 | aviso > 1 % / fallo > 5 % |  |
| ✅ | Enlace directo a una ficha (visita nueva) | 3620 | aviso > 5000 ms / fallo > 9000 ms |  |
| ✅ | Vista día sin caché: miniaturas visibles cargadas (peor de 3 fechas al azar) | 3 | aviso > 1000 ms / fallo > 2500 ms | [3, 2, 3] |
| ✅ | Vista mes sin caché: miniaturas visibles cargadas (peor de 3 fechas al azar) | 6 | aviso > 1000 ms / fallo > 2500 ms | [5, 4, 6] |
| ✅ | Ficha sin caché: foto desde que se ve la ficha (peor de 4 al azar) | 89 | aviso > 1200 ms / fallo > 2500 ms | [79, 52, 89, 79] ['estebancobo-dot.github.io', 'estebancobo-dot.github.io', 'estebancobo-dot.github.io', 'estebancobo-dot.github.io'] |
| ✅ | Imágenes de las listas pedidas fuera de la web (wsrv.nl, agendas) | 0 |  |  |
| ✅ | Peor caso semana del 21/12 (289 conciertos): pintar con 'Todos' | 232 | aviso > 700 ms / fallo > 1500 ms |  |
| ✅ | Peor caso semana del 21/12 (289 conciertos): miniaturas de la primera pantalla | 41 | aviso > 1000 ms / fallo > 2500 ms |  |
| ✅ | Peor caso semana del 21/12 (289 conciertos): bajando despacio, miniaturas sin cargar a los 0,4 s (peor pantalla) | 0 | aviso > 1 miniaturas / fallo > 3 miniaturas | 47 pantallas; peores [0, 0, 0]; pantallas con alguna sin cargar: 0 |
| ✅ | Peor caso semana del 21/12 (289 conciertos): bloqueo de JavaScript más largo al bajar | 0 | aviso > 300 ms / fallo > 1000 ms |  |
| ✅ | Peor caso semana del 21/12 (289 conciertos): bajando seguido, miniaturas a la vista sin cargar | 0.0 | aviso > 5 % / fallo > 15 % | 0 de 268 vistas en 12 s |
| ✅ | Peor caso semana del 21/12 (289 conciertos): bajando deprisa, al parar miniaturas visibles cargadas en | 68 | aviso > 1000 ms / fallo > 2500 ms |  |
| ✅ | Peor caso semana del 21/12 (289 conciertos): foto de una ficha del final de la lista | 294 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Peor caso semana del 21/12 (289 conciertos): imágenes pedidas fuera de la web | 0 |  |  |
| ✅ | Peor caso día 19/12 (126 conciertos): miniaturas de la primera pantalla | 99 | aviso > 1000 ms / fallo > 2500 ms |  |
| ✅ | Peor caso día 19/12 (126 conciertos): bajando despacio, miniaturas sin cargar a los 0,4 s (peor pantalla) | 0 | aviso > 1 miniaturas / fallo > 3 miniaturas | 21 pantallas |
| ✅ | Peor caso mes 01/2027 (823 conciertos), día 30/01: al tocar el día, miniaturas visibles cargadas | 56 | aviso > 1000 ms / fallo > 2500 ms | desde el toque: 947 ms |

## Fallos

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ✅ | Enlace a un concierto que ya no existe: lo dice y deja volver | — |  |  |
| ✅ | Detalle que no llega: se ve la ficha básica y avisa | — |  | ‹ Volver CD Foto: (imagen del anuncio) Concierto de versiones No se pudieron cargar las fuentes y el precio: comprueba la conexión. 📅 sábado, 19 de diciembreEmp |
| ✅ | Fotos que no cargan: sin iconos de imagen rota | 0 |  |  |
| ✅ | Agenda que no llega: mensaje claro para recargar | — |  | No se pudieron cargar los datos (data/concerts.json). Comprueba la conexión y recarga la página. |
| ✅ | Agenda lenta: indica 'Cargando…' y luego se pinta | — |  |  |
| ✅ | Sin taxonomía de estilos: la agenda sigue funcionando | — |  |  |
| ✅ | Sin conexión: la agenda se abre con la copia guardada | 98 | aviso > 4500 ms / fallo > 8000 ms |  |
| ✅ | Sin conexión: se ven los conciertos | — |  |  |
| ✅ | Sin conexión: una ficha no guardada avisa en vez de quedarse cargando | — |  | ‹ Volver WARPIGS No se pudieron cargar las fuentes y el precio: comprueba la conexión. 📅 sábado, 12 de junio Hora sin indicar 📍 Let’s Go Madrid · Cómo llegar 🎟️ |
| ✅ | Errores de JavaScript en todo el recorrido | 0 |  |  |

## Seguridad

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ✅ | La web declara su política de seguridad del contenido | — |  |  |
| ✅ | La política no bloquea nada de la propia web | 0 |  |  |

## Otros

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ✅ | Enlaces a las fuentes responden | 1 |  | https://madridenvivo.com/evento/jazville-concierto-2/ (404) |
| ✅ | Próximos 10 días: conciertos con enlace de compra directo | 90 de 512 |  | con cartel de gira 114, con hora 421 |
| ✅ | Todo por https (sin contenido mixto) | 0 |  |  |
| ✅ | Miniaturas de las agendas a través del proxy | 0 de 0 |  |  |
| ✅ | Errores en la consola | 0 |  |  |
