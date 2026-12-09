"""Genera las láminas del carrusel como PNG."""

from functools import lru_cache
from pathlib import Path

import pandas as pd
from fontTools.ttLib import TTFont
from PIL import Image, ImageColor, ImageDraw, ImageFont

from analisis import (
    FINALES, TORNEOS, cargar, comparar_finales, rendimiento, reparto, rotacion, sub21, ventana_comun,
)

RAIZ = Path(__file__).resolve().parents[1]
REPORTES = RAIZ / "reports"
FUENTE = REPORTES / "fonts" / "Inter.ttf"
TAMANO = (1080, 1350)
MARGEN = 76
FONDO = "#0e1726"
ORO = "#e0b84c"
AZUL = "#7f93b8"
BLANCO = "#f2f5fc"
LINEA = "#293750"
FORMACION_PORTADA = (
    ("Montero",),
    ("Lozano", "Di Lollo", "Herrera", "Blanco"),
    ("Ascacíbar", "Paredes", "Delgado"),
    ("Aranda", "Merentiel", "Villa"),
)
COLORES_MAPA = tuple(ImageColor.getrgb(hexadecimal) for hexadecimal in ("#23324e", AZUL, ORO))

with TTFont(FUENTE, lazy=True) as inter:
    EJES = tuple((eje.axisTag, eje.minValue, eje.maxValue) for eje in inter["fvar"].axes)


@lru_cache(maxsize=64)
def fuente(tamano, peso):
    letra = ImageFont.truetype(str(FUENTE), tamano)
    valores = {"opsz": tamano * 0.72, "wght": peso}
    letra.set_variation_by_axes([
        max(minimo, min(maximo, valores[eje])) for eje, minimo, maximo in EJES
    ])
    return letra


class Lamina:
    def __init__(self):
        self.imagen = Image.new("RGB", TAMANO, FONDO)
        self.dibujo = ImageDraw.Draw(self.imagen)
        self.textos = []

    def texto(self, x, y, frase, tamano, peso=400, color=BLANCO, ancla="lt", ancho=None):
        letra = fuente(tamano, peso)
        if ancho is not None:
            while self.dibujo.textlength(frase, font=letra) > ancho:
                tamano -= 1
                letra = fuente(tamano, peso)
        limites = self.dibujo.textbbox((x, y), frase, font=letra, anchor=ancla)
        if limites[0] < 0 or limites[1] < 0 or limites[2] > TAMANO[0] or limites[3] > TAMANO[1]:
            raise ValueError(f"Texto fuera de la lámina: {frase}")
        self.dibujo.text((x, y), frase, font=letra, fill=color, anchor=ancla)
        self.textos.append(frase)

    def pie(self, frase):
        self.dibujo.line((MARGEN, 1237, TAMANO[0] - MARGEN, 1237), fill=LINEA, width=2)
        self.texto(MARGEN, 1272, frase, 24, color=AZUL)

    def guardar(self, archivo, limite_palabras=25):
        palabras = sum(
            any(letra.isalnum() for letra in palabra)
            for texto in self.textos for palabra in texto.split()
        )
        if limite_palabras is not None and palabras > limite_palabras:
            raise ValueError(f"{archivo}: {palabras} palabras")
        ruta = REPORTES / archivo
        self.imagen.save(ruta, optimize=True)
        with Image.open(ruta) as resultado:
            if resultado.size != TAMANO or resultado.format != "PNG":
                raise ValueError(f"PNG inesperado: {ruta}")
        print(f"reports/{archivo} | 1080 x 1350 | {palabras} palabras")


def apellido(nombre):
    return "Di Lollo" if nombre.endswith("Di Lollo") else nombre.split()[-1]


def portada(once):
    apellidos = {jugador for fila in FORMACION_PORTADA for jugador in fila}
    if apellidos != set(once):
        raise ValueError("La formación de la portada difiere del cruce de las dos finales.")
    lamina = Lamina()
    centro = TAMANO[0] // 2
    for y, frase, color in (
        (118, "Boca ganó", BLANCO),
        (239, "dos copas", BLANCO),
        (360, "con el mismo once", ORO),
    ):
        lamina.texto(centro, y, frase, 111, 780, color, ancla="mt", ancho=928)

    lamina.texto(centro, 548, "Titulares en las dos finales", 37, 690, ORO, ancla="mt")
    for indice, fila in enumerate(FORMACION_PORTADA):
        lamina.texto(
            centro, 650 + indice * 114, " · ".join(fila), 55, 620,
            ancla="mt", ancho=TAMANO[0] - 2 * MARGEN,
        )

    lamina.pie("Sudamericana · Copa Argentina 2026")
    lamina.guardar("carrusel_01_portada.png", limite_palabras=None)


def color_minutos(valor):
    if pd.isna(valor):
        return FONDO
    progreso = max(0, min(100, float(valor))) / 50
    tramo = min(1, int(progreso))
    proporcion = progreso - tramo
    inicio, final = COLORES_MAPA[tramo:tramo + 2]
    return tuple(round(a + (b - a) * proporcion) for a, b in zip(inicio, final))


def evolucion(periodo, mins, ids):
    serie = rotacion(periodo, mins, ids)
    debut = serie.loc[serie["dt"].str.contains("Arruabarrena", case=False)].iloc[0]
    serie = serie.loc[serie["fecha"].ge(debut["fecha"])]
    primera_vez = serie.loc[serie["del_once_final"].eq(11)].iloc[0]
    if debut["del_once_final"] != 6 or primera_vez["partido_id"] != FINALES["Sudamericana"]:
        raise ValueError("La serie de titulares no sostiene el título.")

    lamina = Lamina()
    lamina.texto(MARGEN, 103, "De 6 en el debut", 85, 770, ancho=928)
    lamina.texto(MARGEN, 208, "a 11 ante Mineiro", 85, 770, ORO, ancho=928)
    izquierda, derecha, arriba, abajo = 135, 987, 450, 1015
    duracion = (serie["fecha"].max() - debut["fecha"]).days

    for valor in (0, 6, 11):
        y = round(abajo - (abajo - arriba) * valor / 11)
        lamina.dibujo.line((izquierda, y, derecha, y), fill=LINEA, width=2)
        lamina.texto(104, y, str(valor), 24, 540, AZUL, ancla="rm")

    puntos = {}
    for partido in serie.itertuples():
        dias = (partido.fecha - debut["fecha"]).days
        x = round(izquierda + (derecha - izquierda) * dias / duracion)
        y = round(abajo - (abajo - arriba) * partido.del_once_final / 11)
        puntos[partido.partido_id] = (x, y)
    lamina.dibujo.line(list(puntos.values()), fill=ORO, width=5, joint="curve")
    destacados = {debut["partido_id"], *FINALES.values()}
    for pid, (x, y) in puntos.items():
        radio = 10 if pid in destacados else 5
        lamina.dibujo.ellipse((x - radio, y - radio, x + radio, y + radio), fill=ORO)
    for pid in FINALES.values():
        x, y = puntos[pid]
        fecha = serie.loc[serie["partido_id"].eq(pid), "fecha"].iloc[0]
        lamina.texto(x, y - 48, fecha.strftime("%d/%m"), 24, 600, BLANCO, ancla="mt")

    gim_x, gim_y = puntos["cl-2026-f08"]
    cc_x, cc_y = puntos["cl-2026-f09"]
    for x, y in ((gim_x, gim_y), (cc_x, cc_y)):
        lamina.dibujo.ellipse((x - 10, y - 10, x + 10, y + 10), outline=ORO, width=2)
    guia = abajo - 20
    lamina.dibujo.line(
        [(gim_x, gim_y + 12), (gim_x, guia), (cc_x, guia), (cc_x, cc_y + 12)],
        fill=AZUL, width=2,
    )
    lamina.dibujo.line([(cc_x, guia), (520, guia), (520, 919), (535, 919)], fill=AZUL, width=2)
    lamina.texto(548, 864, "Rotación alrededor de São Paulo", 26, 680, AZUL, ancho=456)
    lamina.texto(548, 903, "Gimnasia (5/9) · antes de la ida", 25, 500, BLANCO, ancho=456)
    lamina.texto(548, 941, "Central Córdoba (11/9) · entre cruces", 25, 500, BLANCO, ancho=456)

    lamina.texto(izquierda, 1050, debut["fecha"].strftime("%d/%m"), 24, 540, AZUL, ancla="mt")
    lamina.pie("Titulares del once de las finales")
    lamina.guardar("carrusel_02_evolucion.png", limite_palabras=None)


def heatmap(uso, ids):
    filas = uso.loc[uso["jugador_id"].isin(ids)].copy()
    filas["apellido"] = filas["jugador"].map(apellido)
    datos = filas.set_index(["apellido", "competencia"])
    orden = filas.groupby("apellido")["minutos"].sum().sort_values(ascending=False, kind="stable").index
    matriz = filas.pivot(index="apellido", columns="competencia", values="porcentaje")
    matriz = matriz.reindex(index=orden, columns=TORNEOS)
    completas = {(jugador, torneo) for jugador in matriz.index for torneo in TORNEOS
                 if matriz.at[jugador, torneo] == 100}
    if completas != {("Lozano", "Copa Argentina"), ("Montero", "Copa Sudamericana")}:
        raise ValueError("Las celdas completas no sostienen el título.")

    lamina = Lamina()
    lamina.texto(MARGEN, 103, "Dos titulares", 87, 770, ancho=928)
    lamina.texto(MARGEN, 208, "al 100%", 87, 770, ORO)

    x0, y0, ancho, paso_x, paso_y = 300, 408, 222, 238, 60
    encabezados = ("Copa Argentina", "Sudamericana", "Clausura")
    for columna, titulo in enumerate(encabezados):
        lamina.texto(
            x0 + columna * paso_x + ancho // 2, 359, titulo, 26, 600, AZUL,
            ancla="mt", ancho=ancho,
        )

    for fila, (jugador, porcentajes) in enumerate(matriz.iterrows()):
        y = y0 + fila * paso_y
        lamina.texto(MARGEN, y + 11, jugador, 31, 540, ancho=202)
        for columna, (torneo, valor) in enumerate(porcentajes.items()):
            x = x0 + columna * paso_x
            destacado = (jugador, torneo) in completas
            lamina.dibujo.rounded_rectangle(
                (x, y, x + ancho, y + 47),
                radius=9, fill=color_minutos(valor),
                outline=BLANCO if destacado else LINEA, width=2 if destacado else 1,
            )
            if destacado:
                minutos = datos.loc[(jugador, torneo), "minutos"]
                posibles = datos.loc[(jugador, torneo), "minutos_posibles"]
                lamina.texto(
                    x + ancho // 2, y + 23, f"{minutos:.0f}/{posibles:.0f}′",
                    27, 740, FONDO, ancla="mm",
                )
                print(f"{jugador} | {torneo} | {minutos:.0f}/{posibles:.0f} minutos")

    x_final = x0 + 2 * paso_x + ancho
    for x in range(x0, x_final + 1):
        valor = 100 * (x - x0) / (x_final - x0)
        lamina.dibujo.line((x, 1103, x, 1123), fill=color_minutos(valor))
    lamina.texto(x0, 1140, "0%", 23, 550, AZUL)
    lamina.texto(x_final, 1140, "100%", 23, 550, AZUL, ancla="rt")
    lamina.pie("16/7–2/12")
    lamina.guardar("carrusel_03_heatmap.png")


def juveniles(cal, mins, perfiles):
    tabla = sub21(cal, mins, perfiles)
    del_vasco = tabla["dt"].str.contains("Arruabarrena", case=False)
    total = int(tabla["minutos_sub21"].sum())
    minutos = int(tabla.loc[del_vasco, "minutos_sub21"].sum())

    lamina = Lamina()
    lamina.texto(MARGEN, 113, "Arruabarrena dio", 89, 770, ancho=928)
    lamina.texto(64, 350, str(minutos), 302, 790, ORO, ancho=942)
    lamina.texto(MARGEN, 660, "minutos a los sub-21", 64, 680, ancho=928)
    lamina.dibujo.rounded_rectangle((76, 899, 1004, 929), radius=15, outline=ORO, width=2)
    lamina.dibujo.rounded_rectangle(
        (76, 899, 76 + round(928 * minutos / total), 929), radius=15, fill=ORO,
    )
    lamina.texto(MARGEN, 962, f"{total} en toda la Copa Argentina", 37, 500, AZUL)
    lamina.guardar("carrusel_04_juveniles.png")


def calendario(periodo):
    tramo = periodo.loc[periodo["fecha"].ge("2026-11-01")]
    etiquetas = {
        "cl-2026-f15": "River",
        "cl-2026-f16": "Defensa",
        "ca-2026-3714": "Banfield",
        FINALES["Sudamericana"]: "Atlético Mineiro",
        "cl-2026-oct": "Ind. Rivadavia",
        "cl-2026-cua": "Gimnasia LP",
        FINALES["Copa Argentina"]: "Platense",
    }
    fechas_finales = tramo.set_index("partido_id")["fecha"].loc[list(FINALES.values())]
    dias = (fechas_finales.max() - fechas_finales.min()).days

    lamina = Lamina()
    lamina.texto(MARGEN, 103, "Dos títulos", 88, 770)
    lamina.texto(MARGEN, 208, f"en {dias} días", 88, 770, ORO)
    lamina.dibujo.line((97, 379, 97, 379 + 118 * (len(tramo) - 1)), fill=LINEA, width=3)
    entre = []
    for indice, partido in enumerate(tramo.itertuples()):
        y = 379 + 118 * indice
        final = partido.partido_id in FINALES.values()
        intermedio = fechas_finales.min() < partido.fecha < fechas_finales.max()
        if intermedio:
            entre.append(y)
            print(f"Entre las finales | {partido.fecha:%d/%m} | {etiquetas[partido.partido_id]}")
        color = ORO if final else AZUL
        radio = 12 if final else 8
        if intermedio:
            lamina.dibujo.rounded_rectangle((137, y - 40, 739, y + 40), radius=14, outline=AZUL, width=2)
        lamina.dibujo.ellipse(
            (97 - radio, y - radio, 97 + radio, y + radio),
            fill=color if final or intermedio else FONDO, outline=color, width=2,
        )
        lamina.texto(164, y, partido.fecha.strftime("%d/%m"), 35, 650, color, ancla="lm")
        lamina.texto(
            336, y, etiquetas[partido.partido_id], 38, 640 if final else 480,
            ORO if final else BLANCO, ancla="lm", ancho=375,
        )

    if len(entre) != 2:
        raise ValueError("La lámina espera dos partidos entre las finales.")
    lamina.dibujo.line(
        [(751, entre[0]), (766, entre[0]), (766, entre[-1]), (751, entre[-1])],
        fill=AZUL, width=3,
    )
    lamina.texto(786, (entre[0] + entre[-1]) // 2 - 19, "Clausura", 28, 640, AZUL)
    lamina.texto(786, (entre[0] + entre[-1]) // 2 + 17, "entre finales", 28, 500, AZUL)
    lamina.guardar("carrusel_05_calendario.png")


def conversion(periodo, copa):
    con_remates = periodo.loc[periodo["remates_boca"].notna()]
    grupos = rendimiento(con_remates, "condicion_real").set_index("condicion_real")
    mayor = grupos["conversion_pct"].max()
    if grupos["conversion_pct"].idxmax() != "Neutral":
        raise ValueError("La sede con mayor conversión difiere del título.")

    lamina = Lamina()
    lamina.texto(MARGEN, 103, "La mayor conversión", 79, 770, ancho=928)
    lamina.texto(MARGEN, 208, "fue en cancha neutral", 79, 770, ORO, ancho=928)
    lamina.texto(1004, 355, "Goles/remates", 25, 550, AZUL, ancla="rt")
    for indice, sede in enumerate(("Neutral", "Local", "Visitante")):
        fila = grupos.loc[sede]
        y = 411 + indice * 221
        color = ORO if sede == "Neutral" else AZUL
        tasa = fila["conversion_pct"]
        texto_pct = f"{tasa:.1f}%".replace(".", ",")
        razon = f"{fila['gf']:.0f}/{fila['remates']:.0f}"
        n = int(fila["partidos"])
        lamina.texto(MARGEN, y, f"{sede} · {n} partidos", 38, 630)
        lamina.texto(1004, y, razon, 36, 610, color, ancla="rt")
        lamina.dibujo.rounded_rectangle(
            (76, y + 74, 76 + round(713 * tasa / mayor), y + 109), radius=17, fill=color,
        )
        lamina.texto(1004, y + 92, texto_pct, 47, 750, color, ancla="rm")
        print(f"{sede} | {razon} goles/remates | {n} partidos | {texto_pct}")
    vallas = copa["gc"].eq("0").sum()
    rivales_con_gol = copa.loc[copa["gc"].ne("0"), "rival"].tolist()
    if rivales_con_gol != ["Racing Club"] or copa["gc"].eq("").any():
        raise ValueError("Revisar el dato de las vallas invictas de Copa Argentina.")
    lamina.texto(MARGEN, 1072, "En la Copa, solo Racing le hizo goles:", 30, 620)
    lamina.texto(MARGEN, 1117, f"{vallas} vallas invictas en {len(copa)} partidos", 30, 520, AZUL)
    lamina.pie("16/7–2/12 · incluye las dos finales")
    lamina.guardar("carrusel_06_conversion.png", limite_palabras=None)


def banco(cal, fichas_finales):
    pid = FINALES["Copa Argentina"]
    final = cal.set_index("partido_id").loc[pid]
    suplentes = fichas_finales.loc[
        fichas_finales["partido_id"].eq(pid) & fichas_finales["titular"].eq(False)
    ].set_index("jugador")
    ingresaron = suplentes.loc[["Alan Velasco", "Adam Bareiro"], "minuto_entrada"]
    if not ingresaron.str.extract(r"^(\d+)", expand=False).eq("67").all():
        raise ValueError("El minuto de ingreso no coincide con la ficha.")
    if not all(nombre in final["goleadores_boca"] for nombre in ("Velasco", "Bareiro")):
        raise ValueError("Los goleadores del banco no coinciden con la ficha.")

    lamina = Lamina()
    lamina.texto(MARGEN, 103, "El banco hizo", 88, 770)
    lamina.texto(MARGEN, 208, "dos goles", 88, 770, ORO)
    lamina.dibujo.line((118, 442, 118, 967), fill=LINEA, width=3)
    for y, momento, texto, marcador in (
        (441, "67′", "Entraron Velasco y Bareiro", ""),
        (673, "80′", "Velasco", "2–0"),
        (927, "90+4′", "Bareiro", "3–0"),
    ):
        color = ORO if marcador else AZUL
        lamina.dibujo.ellipse((108, y - 10, 128, y + 10), fill=color)
        lamina.texto(163, y, momento, 44, 680, color, ancla="lm")
        lamina.texto(366, y, texto, 43, 650, ancho=625, ancla="lm")
        if marcador:
            lamina.texto(1004, y, marcador, 65, 760, ORO, ancla="rm")

    lamina.texto(366, 983, "Asistencia de Velasco", 29, 450, AZUL)
    lamina.pie("Final · Boca 3–0 Platense")
    lamina.guardar("carrusel_07_banco.png")


def enner_racing():
    from enner import GOLES_LIGA, REMATES_LIGA, estimar

    racing, modelos = estimar(RAIZ)
    binomial = modelos["binomial"]
    previo = modelos["poisson_goles"]
    if binomial.uno_cada != 91 or previo.uno_cada != 3519:
        raise ValueError("Las probabilidades difieren de las cifras aprobadas.")
    if not previo.base.startswith("1 gol en 276 min,"):
        raise ValueError("La muestra previa difiere del pie de la lámina.")

    lamina = Lamina()
    lamina.texto(MARGEN, 88, "1 de cada", 92, 770)
    lamina.texto(64, 190, str(binomial.uno_cada), 238, 790, ORO)
    lamina.texto(MARGEN, 419, "Enner ante Racing", 53, 730)
    lamina.texto(
        MARGEN, 482, f"{racing['goles']} goles en {racing['minutos']} minutos",
        37, 480, AZUL,
    )
    lamina.texto(MARGEN, 585, f"Binomial · {racing['remates']} remates", 32, 620)
    tasa = 100 * GOLES_LIGA / REMATES_LIGA
    lamina.texto(
        MARGEN, 632, f"si cada remate valía su conversión en Liga ({GOLES_LIGA}/{REMATES_LIGA} = {tasa:.0f} %)",
        27, 480, AZUL, ancho=928,
    )

    base = 1022
    escala = 690
    for proporcion in (0, 0.25, 0.50):
        y = base - round(escala * proporcion)
        lamina.dibujo.line((MARGEN, y, 1004, y), fill=LINEA, width=2)

    for indice, (goles, valor) in enumerate(zip(("0", "1", "2", "3"), binomial.probabilidades)):
        x = 184 + indice * 237
        alto = round(escala * valor)
        color = ORO if goles == "3" else AZUL
        lamina.dibujo.rounded_rectangle(
            (x - 77, base - alto, x + 77, base), radius=min(13, alto // 2), fill=color,
        )
        lamina.texto(x, 1051, goles, 36, 680, color, ancla="mt")
        etiqueta = f"{100 * valor:.1f}%".replace(".", ",")
        if goles == "3":
            lamina.texto(x, base - alto - 53, etiqueta, 34, 760, ORO, ancla="mt")
        else:
            lamina.texto(x, base - alto + 16, etiqueta, 33, 760, FONDO, ancla="mt")

    lamina.texto(TAMANO[0] // 2, 1110, "Goles", 26, 500, AZUL, ancla="mt")
    lamina.dibujo.line((MARGEN, 1208, 1004, 1208), fill=LINEA, width=2)
    lamina.texto(
        MARGEN, 1237, "Con su ritmo de gol previo daba 1 en 3.519,",
        28, 500, AZUL, ancho=928,
    )
    lamina.texto(
        MARGEN, 1274, "pero con apenas 1 gol en 276' la base es muy chica.",
        28, 500, AZUL, ancho=928,
    )
    lamina.guardar("carrusel_08_enner.png", limite_palabras=None)


def cierre_repo():
    lamina = Lamina()
    lamina.texto(MARGEN, 104, "El análisis", 96, 780)
    lamina.texto(MARGEN, 221, "completo", 96, 780, ORO)
    lamina.texto(MARGEN, 552, "github.com/PepiGercek/", 43, 540, AZUL, ancho=928)
    lamina.texto(MARGEN, 634, "boca-copa-argentina-2026", 68, 770, ancho=928)
    lamina.dibujo.rounded_rectangle((76, 759, 373, 783), radius=12, fill=ORO)
    lamina.pie("Datos · Notebook · Fuentes")
    lamina.guardar("carrusel_09_repo.png")


def main():
    cal, mins, perfiles, copa = cargar(RAIZ)
    _, ids, _, fichas_finales = comparar_finales(cal, mins)
    nombres = mins.set_index("jugador_id")["jugador"].to_dict()
    periodo = ventana_comun(cal)
    portada([apellido(nombres[jugador_id]) for jugador_id in ids])
    evolucion(periodo, mins, ids)
    heatmap(reparto(periodo, mins), ids)
    enner_racing()
    juveniles(cal, mins, perfiles)
    calendario(periodo)
    conversion(periodo, copa)
    banco(cal, fichas_finales)
    cierre_repo()


if __name__ == "__main__":
    main()
