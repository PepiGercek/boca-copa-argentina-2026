# Boca Juniors | Copa Argentina 2026

**Boca ganó la Sudamericana y la Copa Argentina con los mismos 11 titulares.** En total, 15 jugadores sumaron minutos en ambas finales. En el debut de Rodolfo Arruabarrena contra Sarmiento empezaron seis integrantes de ese once. Los once coincidieron por primera vez el 21 de noviembre contra Atlético Mineiro.

<p>
  <img src="reports/carrusel_01_portada.png" width="45%" alt="Portada con los once titulares de las dos finales en cuatro filas.">
  <img src="reports/carrusel_03_heatmap.png" width="45%" alt="Porcentaje de minutos posibles del once de las finales en tres torneos. Lozano completó 450 minutos en Copa Argentina y Montero completó 810 en Sudamericana.">
</p>

## Qué hice

- Reconstruí los seis partidos del [camino al título](data/processed/copa_argentina_2026.csv) y unifiqué Copa Argentina, Sudamericana y Clausura en el [calendario](data/processed/calendario_2026.csv). Los intervalos van de inicio a inicio, con el torneo previo y el huso de cada sede.
- Armé [827 filas de jugador y partido](data/processed/minutos_2026.csv) para 36 fichas, incluidas dos de contexto, y un [catálogo de 44 jugadores](data/processed/jugadores_2026.csv). Los ingresos confirmados sin cifra de minutos y las métricas sin verificar quedan vacíos.
- Comparé en el [notebook](notebooks/analisis_copa_argentina.ipynb) los 32 partidos del 16/07 al 02/12 inclusive. Medí continuidad del once, minutos, descansos y rendimiento por sede. El análisis sub-21 abarca la Copa Argentina completa y suma 845 minutos, 725 bajo Arruabarrena.
- Estimé el triplete de Enner Valencia ante Racing. Las estimaciones quedaron entre 1 en 91 (binomial) y 1 en 3.519 (su ritmo previo). La primera fija tres remates y la segunda, 34 minutos. [Datos de Enner](data/processed/enner_boca_2026.csv) · [Lámina](reports/carrusel_08_enner.png).
- Diseñé un [carrusel de nueve láminas para LinkedIn](reports/carrusel_boca_copa_argentina_2026.pdf). Las pruebas controlan IDs, cruces con el calendario y los 11 titulares en cada ficha.

## Camino al título

| Fase | Rival | Resultado para Boca |
| --- | --- | --- |
| 32avos | Gimnasia y Esgrima de Chivilcoy | 2–0 |
| 16avos | Sarmiento de Junín | 2–0 |
| Octavos | Vélez Sarsfield | 0–0, 4–3 por penales |
| Cuartos | Racing Club | 3–2 |
| Semifinal | Banfield | 3–0 |
| Final | Platense | 3–0 |
| **Total** | **6 partidos** | **13 goles a favor y 2 en contra** |

## Reproducir

Corré estos comandos en PowerShell desde la raíz del repo. Para abrir y volver a correr el notebook, elegí el kernel **Python (Boca Copa Argentina)**.

```powershell
python -m venv .venv
$py = '.\.venv\Scripts\python.exe'
& $py -m pip install -e '.[test,pdf]'
& $py -m ipykernel install --prefix .venv --name boca-copa-argentina-2026 --display-name 'Python (Boca Copa Argentina)'
& $py -m pytest -q
& $py src/carrusel.py
& $py src/exportar_pdf.py
```

## Fuentes

Contrasté los marcadores y goleadores con las fichas oficiales de Copa Argentina, AFA y CONMEBOL y con ESPN donde hubo ficha disponible. Las formaciones y los minutos se reconstruyeron a partir de las fichas de partido y sus eventos. [URLs, discrepancias y cobertura por proveedor](docs/fuentes.md).

La comparación de xG usa OrcaScore en 27 de los 32 partidos de la ventana común. Las comparaciones por sede y descanso describen los grupos observados. [Criterios y resultados en el notebook](notebooks/analisis_copa_argentina.ipynb).
