# Fuentes y cobertura

## Copa Argentina

Las seis filas de `data/processed/copa_argentina_2026.csv` enlazan a la ficha oficial de cada partido. El ID `ca-2026-` incorpora el identificador de esa ficha. Los marcadores y las tandas se registran desde la perspectiva de Boca.

La fecha corresponde al día del partido en la sede. `inicio_local` expresa la hora programada con su desplazamiento UTC. Por ejemplo, las 23:00 UTC de la final corresponden a las 20:00 en Santiago del Estero. La condición real se determina por la sede y los equipos que jugaron. Los seis cruces fueron en cancha neutral. [Reglamento de Copa Argentina](https://assets1.afa.com.ar/2025/Boletin-Especial-6811---Reglamento-de-la-Copa-Argentina-2026.pdf#page=3) · [Programación de la final](https://www.copaargentina.org/es/pwa/news/12008_Todo-confirmado-para-la-Final-entre-Boca-y-Platense)

Gimnasia y Esgrima de Chivilcoy disputó el Federal A. Los otros cinco rivales disputaron la Primera División. Arruabarrena debutó oficialmente ante Sarmiento, tras el primer cruce dirigido por Claudio Úbeda. [Reglamento del Federal A 2026](https://assets1.afa.com.ar/2025/LEA-2026/FEBRERO/14-REGLAMENTO-FEDERAL-A-2026-%281%29.pdf#page=3) · [Tabla de Primera División 2026](https://www.ligaprofesional.ar/home-2026/) · [Debut de Arruabarrena](https://tn.com.ar/deportes/futbol/2026/07/16/boca-vs-sarmiento-en-el-debut-oficial-del-vasco-arruabarrena-por-la-copa-argentina-formaciones-hora-y-tv/)

## Cotejos y discrepancias

| Rival | Cotejo realizado |
| --- | --- |
| Gimnasia de Chivilcoy | ESPN confirma el 2–0 y el doblete de Bareiro. La ficha oficial marca 40′ y 57′, mientras ESPN y Sofascore registran 41′ y 58′. El CSV conserva los minutos oficiales. [ESPN](https://www.espn.com.ar/futbol/partido/_/juegoId/401846944) · [Sofascore](https://www.sofascore.com/es/football/match/gimnasia-de-chivilcoy-boca-juniors/cobsKAGi) |
| Sarmiento | Sofascore confirma el 2–0 y los goleadores. Registra 51′ y 71′, frente a 50′ y 70′ en la ficha oficial. El fixture editorial de ESPN confirma el marcador. La ficha individual de ESPN queda pendiente. [Sofascore](https://www.sofascore.com/football/match/sarmiento-boca-juniors/cobsNWq) · [ESPN](https://www.espn.com.ve/futbol/argentina/nota/_/id/16141606/copa-argentina-2026-fixture-dia-hora-resultados-partidos) |
| Vélez | ESPN y Sofascore confirman el 0–0 y el 4–3 por penales. El pedido posterior de Vélez no alteró el resultado. [ESPN](https://www.espn.com.co/futbol/partido/_/juegoId/401892190) · [Sofascore](https://www.sofascore.com/es-la/football/match/velez-sarsfield-boca-juniors/cobsiob) · [AS](https://as.com/futbol/internacional/velez-clama-contra-la-afa-nos-volvieron-a-defraudar-f202609-n/) |
| Racing | FotMob coincide en el 3–2 y los goleadores. Marca 19′ y 47′ para los goles de Racing, frente a 18′ y 46′ en la ficha oficial. Una previa de ESPN anticipó el Kempes. El partido se jugó en el Gigante de Arroyito. La ficha individual de ESPN queda pendiente. [FotMob](https://www.fotmob.com/matches/boca-juniors-vs-racing-club/3cyow3) · [ESPN](https://www.espn.com.co/futbol/argentina/nota/_/id/17204523/racing-vs-boca-cuartos-de-final-copa-argentina-equipo-fecha-hora-y-tv-en-vivo) |
| Banfield | FotMob coincide en el 3–0 y los goleadores. Marca 74′ para Lozano, frente a 73′ en la ficha oficial. La ficha individual de ESPN queda pendiente. [FotMob](https://www.fotmob.com/matches/boca-juniors-vs-banfield/3d1psh) |
| Platense | AFA y FotMob confirman el 3–0. FotMob marca 19′ y 81′ para Villa y Velasco, frente a 18′ y 80′ en la ficha oficial. La ficha individual de ESPN queda pendiente. [AFA](https://www.afa.com.ar/es/posts/boca-vencio-3-0-a-platense-en-la-final-de-la-copa-argentina) · [FotMob](https://www.fotmob.com/matches/boca-juniors-vs-club-atletico-platense/3d2kwu) |

## Cobertura pendiente

- El marcador, los goleadores cuando hubo goles, el DT, la sede y el inicio programado tienen cobertura de 6 de 6 partidos de Copa Argentina.
- Hay remates y posesión en 6 de 6 partidos de Copa Argentina.
- Hay xG de OrcaScore en 3 de 6 partidos. Falta verificar el xG ante Gimnasia y Esgrima de Chivilcoy, Sarmiento de Junín y Platense.
- Los campos de tanda quedan vacíos en partidos resueltos en juego. Un equipo con cero goles tiene el campo de goleadores vacío.

## Calendario común

El calendario registra 34 partidos de las tres competencias y dos antecedentes con `solo_contexto=1`. Boca-Racing del Apertura antecede al debut en Copa Argentina. Boca-Universidad Católica de la Libertadores antecede al debut oficial de Arruabarrena. El amistoso del 8 de julio queda fuera de la secuencia oficial. La ventana común del 16/07 al 02/12 contiene 32 partidos. La semifinal del Clausura del 06/12 queda en el calendario completo. [AFA](https://www.afa.com.ar/n/posts/boca-y-racing-igualaron-0-a-0-en-la-bombonera) · [CONMEBOL Libertadores](https://gol.conmebol.com/libertadores/es/news/universidad-catolica-hace-historia-y-elimina-a-boca-juniors-en-la-bombonera) · [CONMEBOL Sudamericana](https://gol.conmebol.com/sudamericana/es/news/boca-juniors-vs-ohiggins-por-los-playoffs-de-los-octavos-de-final-de-la-conmebol-sudamericana)

`horas_desde_anterior` mide tiempo transcurrido entre inicios programados. Se vacía cuando falta cualquiera de los dos horarios. Las filas de contexto sirven como antecedente de un partido analizado y tienen su propio intervalo vacío. `duracion_min` registra 90 o 120 minutos reglamentarios con el alargue. El 1–0 ante Gimnasia de La Plata se definió en tiempo suplementario. [Cuartos de final de la LPF](https://www.lpf.org.ar/notas/primera/2026/11/25/agenda-para-cuartos/)

- Las fechas se expresan en la hora de la sede. Contra Central Córdoba se registra el viernes 11/09 a las 21:30 de Argentina, que corresponde al sábado 12/09 a las 00:30 UTC. Rancagua se registra a las 20:30 UTC−4 y Barranquilla a las 17:30 UTC−5. [Agenda LPF](https://www.ligaprofesional.ar/?p=86406) · [FotMob](https://www.fotmob.com/matches/boca-juniors-vs-central-cordoba-de-santiago/bhpd2j5) · [Playoffs de CONMEBOL](https://gol.conmebol.com/sudamericana/es/news/para-tomar-nota-asi-se-jugaran-los-playoffs-de-octavos-de-final-de-la-conmebol-sudamericana) · [Horario de la final](https://elpais.com/argentina/2026-11-21/boca-juniors-atletico-mineiro-horario-y-donde-ver-la-final-de-la-copa-sudamericana-2026.html)
- Boca ejerció la localía en el Ducó ante Estudiantes, Vélez y Recoleta. La final de la Sudamericana y los seis partidos de Copa Argentina se clasifican como neutrales. [ESPN](https://www.espn.com.ve/futbol/partido?juegoId=401841460) · [Resumen oficial ante Vélez](https://www.youtube.com/watch?v=qdGJZwLTkWU) · [Ficha de CONMEBOL ante Recoleta](https://gol.conmebol.com/sudamericana/es/fixture/view/1563)
- Para la Sudamericana, las fichas de CONMEBOL sustentan los marcadores y la reseña de la campaña coteja los goleadores de los cruces. Los resúmenes de ESPN también cubren la vuelta ante Vasco y la final. [Campaña de CONMEBOL](https://gol.conmebol.com/sudamericana/es/news/boca-juniors-en-la-conmebol-sudamericana-2026-resultados-plantel-y-calendario) · [ESPN ante Vasco](https://www.youtube.com/watch?v=EaTv1fsfWsg) · [ESPN de la final](https://www.youtube.com/watch?v=1azwV9RZ0gs)
- Para el Clausura se registran los enlaces a los centros de partido de AFA. Algunos centros requieren JavaScript y sus eventos quedan pendientes de cotejo oficial individual. El calendario se cotejó con las agendas de LPF, la campaña de Historia de Boca y las fichas o resúmenes enlazados donde hubo acceso. Una celda vacía en `fuente_espn` indica cotejo individual pendiente. [Fixture LPF](https://www.ligaprofesional.ar/torneo-clausura-mercado-libre-2026/) · [Campaña de Historia de Boca](https://historiadeboca.com.ar/torneo-clausura-2026/2026/1031.html)
- Cobertura de esta versión entre los 34 partidos de las tres competencias. Hay remates y posesión en 34 y xG en 30 (27 de OrcaScore y 3 de FotMob). En la ventana común hay remates y posesión en 32 de 32 partidos y xG en 29, con 27 fichas de OrcaScore. Las comparaciones de xG entre sedes y competencias usan OrcaScore. Las celdas vacías corresponden a métricas pendientes de verificación. [Cobertura de xG de FotMob en el Clausura](https://www.fotmob.com/en-GB/leagues/112/stats/season/1000000477-Clausura/teams/expected_goals_team/team/10077/boca-juniors)

## Minutos y formaciones de las finales

`minutos_2026.csv` comienza con 46 filas, 23 convocados por final. Cada jugador tiene un ID del proyecto que se conserva entre partidos. `titular` e `ingreso_confirmado` usan 1 para sí y 0 para no. Se registra 0 en `minutos` cuando la ficha confirma que el suplente quedó en el banco. Las filas corresponden a jugadores incluidos en la ficha del partido.

En las dos finales los minutos se reconstruyen con el tramo de juego informado por FotMob. La salida al final se registra en 90 y el descuento queda fuera del cálculo. El minuto 0 en `minuto_entrada` identifica a quien empezó el partido. Cada ficha suma 990 minutos y contiene 11 titulares. [FotMob Sudamericana](https://www.fotmob.com/matches/boca-juniors-vs-atletico-mg/3fa1k3) · [FotMob Copa Argentina](https://www.fotmob.com/matches/boca-juniors-vs-club-atletico-platense/3d2kwu)

El cambio de Villa por Flores ante Platense figura al 81′ en la ficha oficial y al 83′ en FotMob y Sofascore. Para la duración se usa el 83′, consistente con la fuente del resto de los cambios. La ficha oficial da a Ascacíbar el dorsal 23 y FotMob el 25. El cruce se hace por jugador. [Copa Argentina](https://www.copaargentina.org/es/partido/3716_Boca-vs-Platense.html) · [Sofascore](https://www.sofascore.com/football/match/club-atletico-platense-boca-juniors/cobsMLo)

Ante Platense, Velasco marcó el 2–0 y asistió a Bareiro para el 3–0. Los dos habían ingresado a los 67′. [FotMob](https://www.fotmob.com/matches/boca-juniors-vs-club-atletico-platense/3d2kwu) · [Copa Argentina](https://www.copaargentina.org/es/partido/3716_Boca-vs-Platense.html)

## Minutos de la Copa Argentina y sub-21

La cobertura de convocatorias, titulares y cambios abarca los seis partidos. Las formaciones y los bancos se tomaron de las fichas oficiales. Ante Sarmiento la ficha publica 11 suplentes de Boca. Sofascore aporta los cambios hasta octavos y FotMob los de cuartos, semifinal y final. Las URLs de cada ficha figuran por fila en `minutos_2026.csv`.

- Ante Gimnasia de Chivilcoy, el ingreso de Merentiel por Romero fue en el descanso. Se registra al 45′. Los cambios de Gorosito y Aranda figuran al 74′ en la ficha oficial y al 75′ en Sofascore. [Copa Argentina](https://www.copaargentina.org/es/partido/3666_Boca-vs-Gimnasia-de-Chivilcoy.html) · [Sofascore](https://www.sofascore.com/pt/football/match/gimnasia-de-chivilcoy-boca-juniors/cobsKAGi)
- Ante Sarmiento, la ficha oficial marca los cambios de Boca a los 72′ y 83′. Sofascore registra dos a los 73′ y uno a los 84′ y 85′ respectivamente. Ante Vélez, Sofascore marca los ingresos de Valencia y Flores a los 61′ y 75′, un minuto después que la ficha oficial. [Sarmiento](https://www.sofascore.com/football/match/sarmiento-boca-juniors/cobsNWq) · [Vélez](https://www.sofascore.com/es-la/football/match/velez-sarsfield-boca-juniors/cobsiob)
- Ante Racing, FotMob registra a Palacios al 70′ y a Pellegrino al 90+1′ en el relato. La ficha oficial indica 69′ y 90′. El ingreso de Pellegrino está confirmado. Su celda de minutos queda vacía porque su tramo fue en tiempo añadido. Herrera suma los 90 reglamentarios. [Copa Argentina](https://www.copaargentina.org/es/partido/3713_Racing-vs-Boca.html) · [FotMob](https://www.fotmob.com/matches/boca-juniors-vs-racing-club/3cyow3)
- Ante Banfield, FotMob sitúa los cambios de Costa y Flores al 65′ y 76′. La ficha oficial indica 68′ y 75′. Se conserva el reloj de FotMob para los minutos. [Copa Argentina](https://www.copaargentina.org/es/partido/3714_Banfield-vs-Boca.html) · [FotMob](https://www.fotmob.com/matches/boca-juniors-vs-banfield/3d1psh)

`jugadores_2026.csv` enlaza las fechas de nacimiento por `jugador_id`. Se clasifica como sub-21 a quien todavía no cumplió 21 años en la fecha local del partido. El subtotal del Vasco se agrupa por el DT de cada partido. [Plantel oficial de Boca](https://www.bocajuniors.com.ar/futbol-masculino)

## Minutos de Sudamericana y antecedentes

La Sudamericana tiene nueve fichas completas. Los dos antecedentes de Apertura y Libertadores tienen ficha de jugadores para medir la rotación frente al encuentro oficial anterior. La ventana común los excluye por fecha. Historia de Boca aporta las convocatorias. La columna `fuente_minutos` identifica el relato utilizado para reconstruir los cambios. El 0 requiere presencia confirmada en el banco y ausencia de ingreso. [Campaña de la Sudamericana](https://historiadeboca.com.ar/copa-sudamericana-2026/2026/456.html) · [Racing por el Apertura en ESPN](https://www.espn.com.co/futbol/partido/_/juegoId/762851/racing-club-boca-juniors) · [Universidad Católica en Sofascore](https://www.sofascore.com/football/match/boca-juniors-universidad-catolica/bnbscob)

- En la ida ante O’Higgins se conserva el 88′ de Historia de Boca para la salida de Villa. La ficha alternativa de Ruzeta muestra 90′ para el ingreso de Zenón. Los cambios al descanso de Velasco ante Universidad Católica y Recoleta se registran al 45′. [Historia de Boca](https://historiadeboca.com.ar/partido/boca-1-o_higgins-chile-0-copa-sudamericana-2026/6617.html) · [Ruzeta](https://ruzeta.com/partido/boca-juniors-vs-ohiggins-2026-07-23) · [Recoleta en Sofascore](https://www.sofascore.com/football/match/recoleta-fc-boca-juniors/cobsVbrc)
- En la ida frente a Recoleta, Historia de Boca marca el cambio de Costa al 72′ y el relato de AS al 71′. En la vuelta frente a São Paulo, FotMob registra la salida de Merentiel al 85′ y el archivo histórico al 84′. [Historia de Boca ante Recoleta](https://historiadeboca.com.ar/partido/boca-3-recoleta-paraguay-1-copa-sudamericana-2026/6623/2026/456/3.html) · [AS](https://as.com/futbol/internacional/boca-recoleta-en-vivo-copa-sudamericana-en-directo-hoy-f202608-n/) · [FotMob ante São Paulo](https://www.fotmob.com/matches/boca-juniors-vs-sao-paulo/3fc82w)
- Ante Vasco en Río, el relato de FotMob marca el ingreso de Ayrton Costa al 90+2′. Se conserva el evento y se deja vacía su celda de minutos reglamentarios. Villa suma los 90. [FotMob](https://www.fotmob.com/matches/boca-juniors-vs-vasco-da-gama/3fbsdh) · [Sofascore](https://www.sofascore.com/es-la/football/match/boca-juniors-vasco-da-gama/zOscob)

## Minutos del Clausura

Las 19 convocatorias tienen 11 titulares y 12 suplentes. Historia de Boca aporta las listas. FotMob aporta el relato de 16 encuentros y las fichas enlazadas de ESPN y BocaStats cubren los tres restantes. Los cambios al descanso se computan en el minuto 45. [Campaña del Clausura](https://historiadeboca.com.ar/torneo-clausura-2026/2026/1031.html) · [Vélez en ESPN](https://www.espn.co.cr/futbol/partido/_/juegoId/401841482/velez-sarsfield-boca-juniors) · [Platense en ESPN](https://www.espn.com.ec/futbol/estadisticas-jugadores/_/juegoId/401841505) · [Racing en BocaStats](https://bocastats.com/partido/racing-club-vs-boca-2026-08-23/)

- Ante Instituto e Independiente Rivadavia se conserva el tramo de los suplentes sustituidos. Paredes jugó del 55′ al 71′ en Córdoba y Alarcón del 37′ al 49′ en octavos. [FotMob ante Instituto](https://www.fotmob.com/matches/boca-juniors-vs-instituto/3d30h2) · [FotMob ante Independiente Rivadavia](https://www.fotmob.com/matches/boca-juniors-vs-independiente-rivadavia/6s32exe)
- Ante Defensa y Justicia, el archivo histórico marca 89′ para la salida de Merentiel. Se usa el 90+6′ del relato de FotMob. El minutaje reglamentario de Belmonte queda vacío con ingreso confirmado. Ante Gimnasia de La Plata se incluyen los 120 minutos y el sexto cambio al 105′. [FotMob ante Defensa](https://www.fotmob.com/matches/boca-juniors-vs-defensa-y-justicia/6s363hu) · [FotMob ante Gimnasia](https://www.fotmob.com/matches/boca-juniors-vs-gimnasia-lp/3d8muh)
- Para Instituto–Boca se usa la sede Mario Alberto Kempes del boletín de AFA y de la crónica de Boca. Instituto ejerció la localía en Córdoba. [Boletín de AFA](https://assets1.afa.com.ar/2025/LEA-2026/OCTUBRE/Boletin-Resoluciones-6959-%2809-10-2026%29.pdf#page=1) · [Boca Juniors](https://www.bocajuniors.com.ar/noticias/empate-en-cordoba)

## Cobertura actual de remates, posesión y xG

Este apartado actualiza los conteos de los relevamientos anteriores. Cada fila apunta a la fuente de remates y posesión en `fuente_metricas` y a la ficha de xG en `fuente_xg`. Se usa OrcaScore para toda comparación de xG entre sedes y competencias. Las fichas con xG de FotMob se conservan cuando no se verificó el dato de OrcaScore y quedan fuera de esas comparaciones.

La ventana común cubre del 16 de julio al 2 de diciembre de 2026 inclusive.

| Sede | Partidos | Con remates y posesión | Con xG de OrcaScore |
| --- | ---: | ---: | ---: |
| Neutral | 6 | 6 | 4 |
| Local | 14 | 14 | 14 |
| Visitante | 12 | 12 | 9 |

- Partidos sin remates o posesión en el calendario de los tres torneos — ninguno.
- Partidos sin xG verificado — ca-2026-3666 (Gimnasia y Esgrima de Chivilcoy), ca-2026-3698 (Sarmiento de Junín), cl-2026-f05 (Platense), ca-2026-3716 (Platense).
- Partidos sin xG comparable de OrcaScore — ca-2026-3666 (Gimnasia y Esgrima de Chivilcoy), ca-2026-3698 (Sarmiento de Junín), cl-2026-f01 (Deportivo Riestra), cl-2026-f03 (Newell's Old Boys), cl-2026-f05 (Platense), ca-2026-3716 (Platense), cl-2026-sem (Rosario Central).
- Para Chivilcoy y Sarmiento se usaron las fichas archivadas de ESPN en [Data Bokita](https://data-bokita.vercel.app/partido/401846944) ([Sarmiento](https://data-bokita.vercel.app/partido/401867737)). La posesión conserva un decimal cuando la ficha lo informa.
- En la vuelta ante O’Higgins, OrcaScore publica 51 % de posesión para Boca y 0,94–1,12 xG en orden Boca–rival. Sofascore informa 52 % y 0,83–1,01 xG. La fila usa OrcaScore para esas métricas. [OrcaScore](https://orcascore.com/en/match/ohiggins-boca-juniors-2026-07-31) · [Sofascore](https://www.sofascore.com/es/news/boca-juniors-avanza-por-penales-tras-el-1-0-de-ohiggins-en-rancagua).
- Contra Instituto, OrcaScore aporta el xG. La sede del calendario sigue la crónica oficial de Boca y la programación de AFA, que ubican el partido en el Mario Alberto Kempes. La ficha de OrcaScore muestra el Estadio Presidente Perón. [OrcaScore](https://orcascore.com/es/partido/instituto-de-cordoba-boca-juniors-2026-10-10).
- Algunas fichas de OrcaScore muestran el encuentro al día siguiente. El calendario conserva las fechas locales y los husos de las fichas de programación. [Final de Copa Argentina](https://orcascore.com/de/spiel/boca-juniors-club-atletico-platense-2026-12-03).

## Goles del banco en la final

Alan Velasco y Adam Bareiro entraron a los 67′. Velasco hizo el 2–0 a los 80′ y asistió a Bareiro en el 3–0 a los 90+4′. [Crónica oficial](https://apppwa.copaargentina.org/es/pwa/news/12012_Boca-campeon-de-la-Copa-Argentina-despues-de-cinco-anos) · [Eventos en Sofascore](https://www.sofascore.com/football/match/club-atletico-platense-boca-juniors/cobsMLo). El minuto 80′ sigue la ficha oficial de Copa Argentina. Sofascore registra 81′. [Ficha oficial](https://www.copaargentina.org/es/partido/3716_Boca-vs-Platense.html).

<!-- enner-boca-2026:inicio -->
## Enner Valencia en Boca, 2026

El CSV abarca las 21 apariciones oficiales con Boca al 9/12/2026. Conserva la fecha local del calendario, excluye los partidos como suplente sin ingreso y excluye los goles en tandas. FotMob registra 458 minutos de Liga, 97 de Copa Argentina y 172 de Sudamericana. [Perfil de FotMob](https://www.fotmob.com/es/players/195927/enner-valencia) · [Copa Argentina](https://www.fotmob.com/en-GB/leagues/9305/stats/season/1000000384/players/mins_played/copa-argentina) · [Sudamericana](https://www.fotmob.com/cs/leagues/299/stats/season/1000000460/players/mins_played/copa-sudamericana).

Racing en Copa Argentina, 27/09. Valencia ingresó a los 56′ y Sofascore computa 34 minutos reglamentarios, tres goles y tres remates. [Crónica y estadísticas](https://www.sofascore.com/news/enner-valencia-hits-34-minute-hat-trick-as-boca-beat-racing).

El CSV apunta a la fuente de cada métrica individual. Se cotejó la fecha antes de usar las fichas de FotMob, dado que un enlace entre dos equipos puede abrir otro cruce. El xG se resume por proveedor y el xG por 90 usa los minutos de esas mismas filas.

- Remates con cobertura en 2/21 apariciones. Faltantes — 2026-08-18 Deportivo Recoleta, 2026-08-23 Racing Club, 2026-08-28 Lanús, 2026-09-02 Vélez Sarsfield, 2026-09-05 Gimnasia y Esgrima de Mendoza, 2026-09-08 São Paulo, 2026-09-11 Central Córdoba de Santiago del Estero, 2026-09-15 São Paulo, 2026-10-02 Unión de Santa Fe, 2026-10-09 Instituto, 2026-10-16 Talleres de Córdoba, 2026-10-20 Vasco da Gama, 2026-10-25 Independiente, 2026-11-01 River Plate, 2026-11-07 Defensa y Justicia, 2026-11-14 Banfield, 2026-11-21 Atlético Mineiro, 2026-11-29 Gimnasia y Esgrima La Plata, 2026-12-06 Rosario Central.
- xG con cobertura en 1/21 apariciones. Faltantes — 2026-08-18 Deportivo Recoleta, 2026-08-23 Racing Club, 2026-08-28 Lanús, 2026-09-02 Vélez Sarsfield, 2026-09-05 Gimnasia y Esgrima de Mendoza, 2026-09-08 São Paulo, 2026-09-11 Central Córdoba de Santiago del Estero, 2026-09-15 São Paulo, 2026-09-27 Racing Club, 2026-10-02 Unión de Santa Fe, 2026-10-09 Instituto, 2026-10-16 Talleres de Córdoba, 2026-10-20 Vasco da Gama, 2026-10-25 Independiente, 2026-11-01 River Plate, 2026-11-07 Defensa y Justicia, 2026-11-14 Banfield, 2026-11-21 Atlético Mineiro, 2026-11-29 Gimnasia y Esgrima La Plata, 2026-12-06 Rosario Central.
- Resumen de Liga publicado por FotMob, por separado — 12 partidos, 458 minutos, 4 goles, 18 remates y 3,80 xG. Es un agregado del torneo, sin imputación a filas individuales. [Perfil y mapa de tiros](https://www.fotmob.com/es/players/195927/enner-valencia) · [Remates de Liga](https://www.fotmob.com/en-GB/leagues/112/stats/season/1000000477-Clausura/players/total_scoring_att/team/10077/boca-juniors).
<!-- enner-boca-2026:fin -->
