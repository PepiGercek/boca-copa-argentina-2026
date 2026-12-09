"""Probabilidad de un triplete de Enner Valencia contra Racing."""

import csv
from dataclasses import dataclass
from math import comb, exp, fsum
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PARTIDO_RACING = "ca-2026-3713"

# Agregado de Liga Profesional 2026 publicado por FotMob.
# La fuente y la cobertura están en docs/fuentes.md.
PARTIDOS_LIGA = 12
MINUTOS_LIGA = 458
GOLES_LIGA = 4
REMATES_LIGA = 18
XG_LIGA = 3.80


@dataclass(frozen=True)
class Estimacion:
    nombre: str
    base: str
    media: float
    probabilidades: tuple[float, float, float, float]

    @property
    def triplete(self):
        return self.probabilidades[3]

    @property
    def uno_cada(self):
        return round(1 / self.triplete) if self.triplete > 0 else None


def poisson(media):
    p0 = exp(-media)
    hasta_dos = (p0, p0 * media, p0 * media**2 / 2)
    return (*hasta_dos, max(0.0, 1 - fsum(hasta_dos)))


def binomial(remates, conversion):
    hasta_dos = tuple(
        comb(remates, goles) * conversion**goles * (1 - conversion)**(remates - goles)
        if goles <= remates else 0.0
        for goles in range(3)
    )
    triplete = fsum(
        comb(remates, goles) * conversion**goles * (1 - conversion)**(remates - goles)
        for goles in range(3, remates + 1)
    )
    return (*hasta_dos, triplete)


def estimar(raiz=RAIZ):
    ruta = Path(raiz) / "data" / "processed" / "enner_boca_2026.csv"
    with ruta.open(encoding="utf-8-sig", newline="") as archivo:
        partidos = list(csv.DictReader(archivo))

    objetivo = [p for p in partidos if p["partido_id"] == PARTIDO_RACING]
    if len(objetivo) != 1:
        raise ValueError("Se esperaba una sola ficha del cruce con Racing en Copa Argentina.")
    racing = objetivo[0]
    minutos_racing = int(racing["minutos"])
    remates_racing = int(racing["remates"])
    previos = [p for p in partidos if p["fecha"] < racing["fecha"]]
    minutos_previos = sum(int(p["minutos"]) for p in previos)
    goles_previos = sum(int(p["goles"]) for p in previos)
    if minutos_previos <= 0:
        raise ValueError("Faltan minutos anteriores al partido contra Racing.")

    goles_por_90 = 90 * goles_previos / minutos_previos
    xg_por_90 = 90 * XG_LIGA / MINUTOS_LIGA
    conversion = GOLES_LIGA / REMATES_LIGA
    media_goles = goles_por_90 * minutos_racing / 90
    media_xg = xg_por_90 * minutos_racing / 90

    modelos = {
        "poisson_goles": Estimacion(
            "Poisson con goles previos",
            f"{goles_previos} gol en {minutos_previos} min, {len(previos)} partidos previos",
            media_goles, poisson(media_goles),
        ),
        "poisson_xg": Estimacion(
            "Poisson con xG de Liga",
            f"{XG_LIGA:.2f} xG en {MINUTOS_LIGA} min, {PARTIDOS_LIGA} partidos de Liga",
            media_xg, poisson(media_xg),
        ),
        "binomial": Estimacion(
            "Binomial con conversion de Liga",
            f"{GOLES_LIGA} goles / {REMATES_LIGA} remates de Liga, fijando {remates_racing} remates",
            remates_racing * conversion, binomial(remates_racing, conversion),
        ),
    }
    return racing, modelos


def main():
    racing, modelos = estimar()
    print(f"Racing | {racing['fecha']} | {racing['minutos']} min | {racing['remates']} remates")
    for modelo in modelos.values():
        p0, p1, p2, p3 = modelo.probabilidades
        frecuencia = f"1 de cada {modelo.uno_cada:,}".replace(",", ".") if modelo.uno_cada else "sin frecuencia finita"
        print(f"\n{modelo.nombre} | {modelo.base}")
        print(f"Media del modelo: {modelo.media:.6f}")
        print(f"0: {p0:.6%} | 1: {p1:.6%} | 2: {p2:.6%} | 3+: {p3:.6%}")
        print(f"3+ goles: {frecuencia}")


if __name__ == "__main__":
    main()
