# Validación de la web publicada — 2026-12-12 18:32 UTC

https://estebancobo-dot.github.io/agenda-conciertos/ · código de main 2.55.0 · móvil con 4G lenta y CPU 6x

**160 bien · 6 avisos · 0 fallos**

## Publicación

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ⚠️ | Conciertos sin sala (la agenda no la dice) | 34 |  | Matritum Cantat en Mercado Pro (Madrid), Concierto de Navidad. 45º aniv (Las Rozas de Madrid), CONCIERTO NAVIDEÑO. MINISTERIO (Aranjuez), VII TROFEO MASTER CLUB NATACIO (Leganés) |
| ⚠️ | Conciertos sin clasificar | 11.8 | aviso > 5 % / fallo > 15 % | 325 de 2753 |
| ⚠️ | Fuentes sin alertas | 3 |  | Total Stage (agenda de la comunidad): da muchos menos conciertos de lo habitual (51 frente a 177): posible cambio en la web; Madness Live (promotora): lleva 16 días sin leerse bien (último éxito 2026- |
| ✅ | index.html publicado = el de main | — |  |  |
| ✅ | sw.js publicado = el de main | — |  |  |
| ✅ | Datos de la agenda recientes | 0.1 | aviso > 26 h / fallo > 50 h |  |
| ✅ | Conciertos próximos publicados | 2753 |  | mínimo 500 |
| ✅ | Ids únicos | 0 |  |  |
| ✅ | Cada concierto con id, fecha y artista | 0 |  |  |
| ✅ | Conciertos sin sala ni municipio | 0 |  |  |
| ✅ | Imágenes solo por https | 0 |  |  |
| ✅ | Fichero de detalle de cada día | 0 |  |  |
| ✅ | El detalle trae todos los conciertos del día | 0 |  |  |
| ✅ | Detalle y agenda coinciden | 0 |  |  |
| ✅ | Miniaturas y fotos propias servidas | 0 |  |  |
| ✅ | Conciertos próximos sin origen del artista (ni confirmado ni estimado) | 15.4 | aviso > 30 % / fallo > 50 % | 424 de 2753; además 495 deducidos (nombre, grupo local, tributo…) |
| ✅ | Conciertos en 'Otros' (sin género propio) | 0.6 | aviso > 3 % / fallo > 10 % | 17 de 2753 |
| ✅ | Conciertos con etiqueta genérica ("Pop / Rock", "Músicas negras") | 4.2 | aviso > 8 % / fallo > 25 % | 117 de 2753 |
| ✅ | Conciertos sin ningún estilo | 23.9 | aviso > 30 % / fallo > 60 % | 658 de 2753 |
| ✅ | Última lectura completa de las agendas | 0.1 | aviso > 27 h / fallo > 50 h |  |

## Funcional

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ⚠️ | Fuente que ya no se puede leer: «sin reconfirmar» en la tarjeta y la ficha | 1 conciertos |  |  |
| ✅ | La cabecera dice cuántos conciertos hay y cuándo se actualizó | 2753 conciertos · actualizado 12 dic, 19:28 |  |  |
| ✅ | Semana: salen justo los conciertos de los datos (con los filtros puestos) | 232 de 232 |  | faltan [] sobran [] días sin pintar 0 |
| ✅ | Semana: todos de esa semana y en orden de fecha | 0 |  |  |
| ✅ | Ficha: artista y sala de los datos | Blues & Roots |  | esperado 'Blues & Roots' en 'Intruso Bar' |
| ✅ | Ficha: enlaza a sus fuentes | 5 de 5 |  |  |
| ✅ | Filtro de un solo grupo (rock y metal): solo salen de ese grupo | 84 tarjetas |  | 0 de otros grupos |
| ✅ | 'Borrar filtros' deja la agenda sin filtros | — |  |  |
| ✅ | Subgéneros: buscando y marcando dos estilos de géneros distintos salen justo sus conciertos | ['Brit Pop', 'Pub Rock']: 4 de 4 |  | {'n': 4, 'malos': 0, 'esperados': 4} |
| ✅ | Subgénero «(general)»: salen los del género sin estilo concreto, y solo esos | Rock y metal (general): 183 |  | {'n': 183, 'malos': 0} |
| ✅ | Tributos: su estilo como subgénero (todos tienen uno) | 258 tributos, 39 de rock |  | {'n': 258, 'sin': 0, 'rock': 39, 'ej': []} |
| ✅ | Buscar un artista lo encuentra | ESCUELA DE MUSICA CARAVAN |  |  |
| ✅ | Buscar encuentra también conciertos de géneros ocultos por el filtro | Concierto de versiones |  |  |
| ✅ | Filtros de origen: España, Latinoamérica, internacional y sin confirmar cuadran | 2753 de 2753 |  | {'total': 2753, 'es': 1132, 'lat': 79, 'ext': 317, 'nc': 424, 'na': 801, 'otra': 0} |
| ✅ | Mes: la lista del día son los conciertos de ese día | 9 de 9 |  |  |
| ✅ | Ficha: el enlace de compra de la página de entradas es el botón principal | Comprar entradas en Mutick ↗ |  | {'ok': True, 'texto': 'Comprar entradas en Mutick ↗', 'agotado': False, 'aviso': True} |
| ✅ | A media lista, el menú ☰ se abre a la vista | — |  |  |
| ✅ | A media lista, Filtros abre la hoja sin mover la lista | — |  |  |
| ✅ | A media lista, la lupa abre la búsqueda en la cabecera lista para escribir, sin mover la lista | — |  |  |
| ✅ | Buscar desde media lista y cancelar: vuelve a la misma tarjeta | 35 resultados |  |  |
| ✅ | Festivales: insignia y cartel en la ficha | 'FESTIVAL SAUROM JUGLAR FEST MADRID': 3 de 3 |  |  |
| ✅ | Teloneros: el concierto sale al filtrar por el género del telonero (y la tarjeta lo dice) | latina el 2026-12-12 |  | {'sale': True, 'tag': True} |
| ✅ | Salas: lista, búsqueda, página de la sala con su programación y Volver | 282 salas · Sala El Sol: 177 conciertos · volver a #salas |  | {'nombre': 'Sala El Sol', 'cards': 177, 'esperadas': 177, 'ics': 'calendario/sala-sala-el-sol.ics', 'lateral': 0, 'filtro': ['La Riviera']} |
| ✅ | Calendario de la sala: suscripción (webcal, Google, Outlook) y .ics válido con sus conciertos | 184 eventos en calendario/sala-sala-el-sol.ics |  | ['webcal://estebancobo-dot.github.io/agenda-conciertos/calendario/sala-sala-el-sol.ics', 'https://calendar.google.com/calendar/render?cid=webcal%3A%2F%2Festebancobo-dot.github.io%2Fagenda-conciertos%2 |
| ✅ | Calendarios por género: uno por género y se descargan | 20 géneros · 536 eventos en calendario/genero-rock-y-metal.i |  | {'n': 20, 'ics': 'calendario/genero-rock-y-metal.ics', 'ok': True, 'ev': 536} |
| ✅ | Historial de cambios en la ficha (y aviso en la tarjeta) | 138 conciertos con cambios · 5 dicAparece en el cartel: NOCH |  | ['5 dicAparece en el cartel: NOCHE DE VERSIONES', '5 dicAparece en la agenda'] |
| ✅ | Fin de semana: viernes a domingo de la semana (también al cambiar de año), lo que dicen los datos | 2 de 2 bien |  |  |
| ✅ | Todos: todos los conciertos desde hoy en orden, con su total, pintado progresivo y saltos por meses | 1355 de 2753 conciertos desde hoy · 61 pintados al abrir · 1 |  | {'pintadas': 61, 'orden': True, 'desdeHoy': True, 'n': 1355, 'cab': '1355 de 2753 conciertos desde hoy', 'meses': 7, 'lateral': 0, 'salto': {'mes': '2027-01', 'dia': '2027-01-01', 'marcado': True}} |
| ✅ | Confirmación: nivel y motivos en la ficha; filtro 'Solo confirmados' | 887 confirmados · 1318 probables · 548 sin confirmar · ficha |  | {'con': 2753, 'n': 84, 'c': 887, 'p': 1318, 's': 548, 'bien': True} |
| ✅ | Estado de estilo y origen en la ficha (sin etiqueta si es un dato conocido) y recuento en Fuentes (N3/N4) | ficha: ['No aplica'] · ['Estilo', 'Dato conocido: 1989'] |  | Datos de cada concierto
Estilo
Dato conocido: 1989
Estimado: 187
No aplica: 295
No encontrado: 316
Origen
Dato conocido: 989
Estimado: 558
No aplica: 803
No encontrado: 437
Hora
Dato conocido: 2337
Es |
| ✅ | Conflicto de fecha en la tarjeta y la ficha | 2 fechas |  | ⚠ Las webs no coinciden
Fecha
domingo, 27 de diciembre
1 web: La Riviera
viernes, 18 de diciembre
1 web: Madrid en Vivo
La web oficial de la sala lo anuncia otro día. Confírmalo allí antes de ir. |
| ✅ | Nivel del concierto: «gran formato» en la tarjeta y nivel con su porqué en la ficha | 131 de gran formato · 'La Nueva Cubierta: gran recinto' |  |  |
| ✅ | Fase B: guardar en Mis conciertos (★), Novedades y artistas similares | guardado y en la lista: True · ★: 1 · 26 conciertos nuevos · |  |  |
| ✅ | Informe se abre | — |  |  |
| ✅ | Paso de días, semanas, meses y años (con cambios de hora y febrero) con las flechas | 103 de 103 pasos bien |  |  |
| ✅ | Enlace directo a una ficha la abre | Ensemble de Voces Stell en Mercado Prosperidad |  |  |
| ✅ | Peor caso semana del 14/12 (434 conciertos): con 'Todos' salen todos | 434 de 434 |  |  |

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
| ✅ | Por defecto se dice cuántos conciertos de otros géneros quedan ocultos, con un botón para verlos | 1398 conciertos más de otros géneros (jazz, flamenco, soul,  |  |  |
| ✅ | Búsqueda sin resultados lo dice | — |  |  |
| ✅ | La barra dice que se está buscando | Filtrando: búsqueda «Leiva» · Quitar filtros · Compartir |  |  |
| ✅ | La búsqueda se ve dentro de la hoja de filtros | — |  |  |
| ✅ | 'Todos' (grupos) no borra la búsqueda a escondidas | — |  |  |
| ✅ | 'Borrar filtros' en la hoja quita también la búsqueda | — |  |  |
| ✅ | El cuadro de búsqueda queda vacío al borrar | — |  |  |
| ✅ | Mes: al tocar un día, su lista queda a la vista | — |  |  |
| ✅ | Semana: al bajar, la fecha completa del día se queda fija arriba | Viernes, 11 de diciembre56 conciertos |  | {'pegada': True, 'fecha': '2026-12-11', 'texto': 'Viernes, 11 de diciembre56 conciertos', 'marcado': '2026-12-11', 'alto': 170} |
| ✅ | Semana: la tira de días marca el día por el que vas | 2026-12-11 / 2026-12-11 |  |  |
| ✅ | Semana: lo fijo arriba (cabecera, tira y fecha) no ocupa más de un tercio de la pantalla | 210 | aviso > 281 px / fallo > 422 px |  |
| ✅ | Semana: tocar un día de la tira lleva justo a ese día | 2026-12-13 (pedido 2026-12-13) |  | {'pegada': True, 'fecha': '2026-12-13', 'texto': 'Mañana, domingo, 13 de diciembre34 conciertos', 'marcado': '2026-12-13', 'alto': 170} |
| ✅ | Día: al bajar, la fecha completa se queda fija arriba con la tira de días | Hoy, sábado, 12 de diciembre61 conciertos |  | {'pegada': True, 'fecha': '2026-12-12', 'texto': 'Hoy, sábado, 12 de diciembre61 conciertos', 'marcado': '2026-12-12', 'alto': 170} |
| ✅ | Mes: al bajar por la lista del día, su fecha completa se queda fija arriba | Hoy, sábado, 12 de diciembre61 conciertos |  | {'pegada': True, 'fecha': '2026-12-12', 'texto': 'Hoy, sábado, 12 de diciembre61 conciertos', 'marcado': None, 'alto': 109} |
| ✅ | Al bajar por la lista, Buscar y Filtros siguen a mano en la cabecera (y arriba no se duplican) | — |  |  |
| ✅ | A media lista, ‹ semana › en la cabecera: pasa a la siguiente y deja su primer día a la vista | 2026-12-14 · '14–20 dic\n190 conciertos' |  | {'fecha': '2026-12-14', 'fija': True, 'titulo': '14–20 dic\n190 conciertos', 'cabecera': True} |
| ✅ | Cambiar de día, semana o mes desde media lista deja la vista nueva desde su principio; Hoy siempre a mano | 10 de 10 casos bien |  |  |
| ✅ | Fuentes: una tarjeta por web con estado, 14 días y datos; filtros y búsqueda; sin scroll lateral | 87 de 87 webs · 33 salas · 64 salas sin web leída |  | {'n': 33, 'total': 87, 'tiras': 87, 'metricas': 87, 'lateral': 0, 'salas': 64, 'bien': True, 'esperadas': 33, 'busca': True} |
| ✅ | Saltos de diseño (CLS) | 0 | aviso > 0.1  / fallo > 0.25  |  |
| ✅ | Semana sin conciertos: lo dice | — |  |  |
| ✅ | Peor caso semana del 14/12 (434 conciertos): volver deja la lista en el concierto | — |  |  |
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
| ✅ | Ordenador: la ficha se abre al lado de la lista (la lista sigue a la vista) y Escape la cierra | al lado · cerrada |  | {'hash': '#semana/2026-12-07', 'lado': True, 'marcado': True, 'lateral': 0} |

## Rendimiento

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ⚠️ | Filtros: abrir la hoja | 340 | aviso > 300 ms / fallo > 800 ms |  |
| ⚠️ | Bloqueo de JavaScript más largo (CPU 6x) | 313 | aviso > 300 ms / fallo > 1000 ms |  |
| ✅ | Conciertos con miniatura propia (servida desde la web) | 100.0 |  | de 2137 con imagen; mínimo 97 % |
| ✅ | Conciertos con foto de ficha propia (servida desde la web) | 100.0 |  | de 2137 con imagen; mínimo 97 % |
| ✅ | Primera visita: datos y lista pintados | 3739 | aviso > 5000 ms / fallo > 8000 ms |  |
| ✅ | Primera visita: LCP | 3844 | aviso > 4000 ms / fallo > 6000 ms |  |
| ✅ | Primera visita: KB descargados | 479 | aviso > 1500 KB / fallo > 3000 KB |  |
| ✅ | Bajar despacio: miniaturas sin cargar a los 0,4 s (peor pantalla) | 0 | aviso > 1 miniaturas / fallo > 3 miniaturas |  |
| ✅ | Bajar deprisa: al parar, miniaturas visibles cargadas en | 66 | aviso > 1500 ms / fallo > 3000 ms |  |
| ✅ | Cambiar de semana (mediana de 3) | 222 | aviso > 700 ms / fallo > 1500 ms |  |
| ✅ | Abrir ficha desde la lista (datos) | 197 | aviso > 500 ms / fallo > 1500 ms |  |
| ✅ | Ficha completa (fuentes y precio) | 201 | aviso > 1500 ms / fallo > 4000 ms |  |
| ✅ | Foto de la ficha tras ver la lista 2 s (mediana) | 162 | aviso > 600 ms / fallo > 1500 ms |  |
| ✅ | Fichas cuya foto ya estaba descargada al abrir | 5 |  | 5 de 5 |
| ✅ | Ficha lejana (discogs): datos | 109 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (discogs): foto | 217 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Ficha lejana (otros): datos | 46 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (otros): foto | 113 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Ficha lejana (wikimedia): datos | 89 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (wikimedia): foto | 160 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Ficha lejana (conciertos.club): datos | 86 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (conciertos.club): foto | 166 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Ficha lejana (sin foto): datos | 41 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (madridenvivo): datos | 90 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Ficha lejana (madridenvivo): foto | 176 | aviso > 3000 ms / fallo > 8000 ms |  |
| ✅ | Filtros: 'Ninguno' | 99 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: aplicar | 181 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: borrar filtros | 225 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: 'Los de siempre' | 84 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Filtros: chip de grupo | 175 | aviso > 300 ms / fallo > 800 ms |  |
| ✅ | Vista mes | 182 | aviso > 700 ms / fallo > 1500 ms |  |
| ✅ | Todos: pintar la lista | 191 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Segunda visita: lista pintada | 1233 | aviso > 1500 ms / fallo > 3000 ms |  |
| ✅ | Segunda visita: miniaturas visibles cargadas | 104 | aviso > 800 ms / fallo > 2500 ms |  |
| ✅ | Imágenes que no cargan | 0.0 | aviso > 1 % / fallo > 5 % |  |
| ✅ | Enlace directo a una ficha (visita nueva) | 3646 | aviso > 5000 ms / fallo > 9000 ms |  |
| ✅ | Vista día sin caché: miniaturas visibles cargadas (peor de 3 fechas al azar) | 56 | aviso > 1000 ms / fallo > 2500 ms | [3, 56, 3] |
| ✅ | Vista mes sin caché: miniaturas visibles cargadas (peor de 3 fechas al azar) | 9 | aviso > 1000 ms / fallo > 2500 ms | [5, 9, 5] |
| ✅ | Ficha sin caché: foto desde que se ve la ficha (peor de 4 al azar) | 120 | aviso > 1200 ms / fallo > 2500 ms | [116, 120, 102, 115] ['estebancobo-dot.github.io', 'estebancobo-dot.github.io', 'estebancobo-dot.github.io', 'estebancobo-dot.github.io'] |
| ✅ | Imágenes de las listas pedidas fuera de la web (wsrv.nl, agendas) | 0 |  |  |
| ✅ | Peor caso semana del 14/12 (434 conciertos): pintar con 'Todos' | 268 | aviso > 700 ms / fallo > 1500 ms |  |
| ✅ | Peor caso semana del 14/12 (434 conciertos): miniaturas de la primera pantalla | 58 | aviso > 1000 ms / fallo > 2500 ms |  |
| ✅ | Peor caso semana del 14/12 (434 conciertos): bajando despacio, miniaturas sin cargar a los 0,4 s (peor pantalla) | 0 | aviso > 1 miniaturas / fallo > 3 miniaturas | 70 pantallas; peores [0, 0, 0]; pantallas con alguna sin cargar: 0 |
| ✅ | Peor caso semana del 14/12 (434 conciertos): bloqueo de JavaScript más largo al bajar | 0 | aviso > 300 ms / fallo > 1000 ms |  |
| ✅ | Peor caso semana del 14/12 (434 conciertos): bajando seguido, miniaturas a la vista sin cargar | 0.0 | aviso > 5 % / fallo > 15 % | 0 de 291 vistas en 12 s |
| ✅ | Peor caso semana del 14/12 (434 conciertos): bajando deprisa, al parar miniaturas visibles cargadas en | 165 | aviso > 1000 ms / fallo > 2500 ms |  |
| ✅ | Peor caso semana del 14/12 (434 conciertos): foto de una ficha del final de la lista | 354 | aviso > 800 ms / fallo > 2000 ms |  |
| ✅ | Peor caso semana del 14/12 (434 conciertos): imágenes pedidas fuera de la web | 0 |  |  |
| ✅ | Peor caso día 12/12 (125 conciertos): miniaturas de la primera pantalla | 153 | aviso > 1000 ms / fallo > 2500 ms |  |
| ✅ | Peor caso día 12/12 (125 conciertos): bajando despacio, miniaturas sin cargar a los 0,4 s (peor pantalla) | 0 | aviso > 1 miniaturas / fallo > 3 miniaturas | 21 pantallas |
| ✅ | Peor caso mes 12/2026 (999 conciertos), día 19/12: al tocar el día, miniaturas visibles cargadas | 114 | aviso > 1000 ms / fallo > 2500 ms | desde el toque: 1057 ms |

## Fallos

| | Comprobación | Valor | Umbral | Detalle |
|---|---|---|---|---|
| ✅ | Enlace a un concierto que ya no existe: lo dice y deja volver | — |  |  |
| ✅ | Detalle que no llega: se ve la ficha básica y avisa | — |  | ‹ Volver CD Foto: (imagen del anuncio) Concierto de versiones No se pudieron cargar las fuentes y el precio: comprueba la conexión. 📅 sábado, 12 de diciembreEmp |
| ✅ | Fotos que no cargan: sin iconos de imagen rota | 0 |  |  |
| ✅ | Agenda que no llega: mensaje claro para recargar | — |  | No se pudieron cargar los datos (data/concerts.json). Comprueba la conexión y recarga la página. |
| ✅ | Agenda lenta: indica 'Cargando…' y luego se pinta | — |  |  |
| ✅ | Sin taxonomía de estilos: la agenda sigue funcionando | — |  |  |
| ✅ | Sin conexión: la agenda se abre con la copia guardada | 132 | aviso > 4500 ms / fallo > 8000 ms |  |
| ✅ | Sin conexión: se ven los conciertos | — |  |  |
| ✅ | Sin conexión: una ficha no guardada avisa en vez de quedarse cargando | — |  | ‹ Volver Foto: (imagen del anuncio) Chicha Libre No se pudieron cargar las fuentes y el precio: comprueba la conexión. 📅 jueves, 10 de junio 21:00 h 📍 Sala Vill |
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
| ✅ | Próximos 10 días: conciertos con enlace de compra directo | 142 de 667 |  | con cartel de gira 150, con hora 546 |
| ✅ | Todo por https (sin contenido mixto) | 0 |  |  |
| ✅ | Miniaturas de las agendas a través del proxy | 0 de 0 |  |  |
| ✅ | Errores en la consola | 0 |  |  |
