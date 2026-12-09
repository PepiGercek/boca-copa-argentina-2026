import argparse
import csv
from collections import Counter
from pathlib import Path
from tempfile import NamedTemporaryFile


def leer_tabla(ruta, delimitador=","):
    with ruta.open(encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo, delimiter=delimitador)
        return lector.fieldnames, list(lector)


def guardar_tabla(ruta, campos, filas):
    with NamedTemporaryFile(
        mode="w", encoding="utf-8", newline="", dir=ruta.parent, delete=False
    ) as archivo:
        temporal = Path(archivo.name)
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(filas)
    try:
        temporal.replace(ruta)
    finally:
        temporal.unlink(missing_ok=True)


def indexar(filas, campo):
    indice = {fila[campo]: fila for fila in filas}
    if len(indice) != len(filas) or "" in indice:
        raise ValueError(f"Identificadores vacíos o repetidos en {campo}")
    return indice


def minutos_reglamentarios(marca, duracion):
    return min(int(marca.split("+", 1)[0]), duracion)


def cargar_ficha(ficha, partido, jugadores):
    partido_id = partido["partido_id"]
    duracion = int(partido["duracion_min"])
    titulares = ficha["titulares"].split()
    convocados = titulares + ficha["banco"].split()
    if len(titulares) != 11 or len(convocados) != len(set(convocados)):
        raise ValueError(f"Convocatoria inválida en {partido_id}")

    entradas = dict.fromkeys(titulares, "0")
    salidas = {}

    for evento in ficha["cambios"].split():
        minuto, cambio = evento.split(":")
        sale, entra = cambio.split(">")
        if sale not in entradas or sale in salidas or entra in entradas or entra not in convocados:
            raise ValueError(f"Cambio inválido en {partido_id}: {evento}")
        salidas[sale] = minuto
        entradas[entra] = minuto

    for evento in ficha["expulsiones"].split():
        minuto, sale = evento.split(":")
        if sale not in entradas or sale in salidas:
            raise ValueError(f"Expulsión inválida en {partido_id}: {evento}")
        salidas[sale] = minuto

    filas = []
    for clave in convocados:
        jugador_id = f"boc-{clave}"
        perfil = jugadores[jugador_id]
        entro = clave in entradas
        inicio = entradas.get(clave, "")
        fin = salidas.get(clave, str(duracion)) if entro else ""
        minutos = 0
        if entro:
            minutos = (
                minutos_reglamentarios(fin, duracion)
                - minutos_reglamentarios(inicio, duracion)
            )
            if minutos < 0:
                raise ValueError(f"Tramo inválido de {jugador_id} en {partido_id}")
            if minutos == 0:
                minutos = ""
                if clave not in salidas:
                    fin = ""

        filas.append({
            "partido_id": partido_id,
            "jugador_id": jugador_id,
            "jugador": perfil["jugador"],
            "titular": int(clave in titulares),
            "ingreso_confirmado": int(entro),
            "minutos": minutos,
            "minuto_entrada": inicio,
            "minuto_salida": fin,
            "fuente_formacion": ficha["fuente_formacion"],
            "fuente_minutos": ficha["fuente_minutos"],
        })

    esperado = 11 * duracion - sum(
        duracion - minutos_reglamentarios(evento.split(":")[0], duracion)
        for evento in ficha["expulsiones"].split()
    )
    if sum(int(fila["minutos"] or 0) for fila in filas) != esperado:
        raise ValueError(f"Minutos reglamentarios incompletos en {partido_id}")
    return filas


def main():
    argumentos = argparse.ArgumentParser(description="Incorpora fichas verificadas de Boca.")
    argumentos.add_argument("fichas", type=Path)
    argumentos.add_argument("perfiles", type=Path, nargs="?")
    opciones = argumentos.parse_args()

    procesados = Path(__file__).resolve().parents[1] / "data" / "processed"
    ruta_minutos = procesados / "minutos_2026.csv"
    ruta_jugadores = procesados / "jugadores_2026.csv"
    _, calendario = leer_tabla(procesados / "calendario_2026.csv")
    campos_minutos, anteriores = leer_tabla(ruta_minutos)
    campos_jugadores, perfiles = leer_tabla(ruta_jugadores)
    _, fichas = leer_tabla(opciones.fichas, "|")
    if opciones.perfiles:
        _, perfiles_adicionales = leer_tabla(opciones.perfiles)
        jugadores = indexar(perfiles, "jugador_id")
        for perfil in perfiles_adicionales:
            jugador_id = perfil["jugador_id"]
            if jugador_id in jugadores and jugadores[jugador_id] != perfil:
                raise ValueError(f"El perfil de {jugador_id} ya tiene otros datos")
            jugadores[jugador_id] = perfil
        perfiles = list(jugadores.values())

    jugadores = indexar(perfiles, "jugador_id")
    partidos = indexar(calendario, "partido_id")
    fichas_por_id = indexar(fichas, "partido_id")
    nuevas = [
        fila
        for partido_id, ficha in fichas_por_id.items()
        for fila in cargar_ficha(ficha, partidos[partido_id], jugadores)
    ]
    minutos = [
        fila for fila in anteriores if fila["partido_id"] not in fichas_por_id
    ] + nuevas
    claves = {(fila["partido_id"], fila["jugador_id"]) for fila in minutos}
    if len(claves) != len(minutos):
        raise ValueError("Hay filas duplicadas de jugador y partido")
    for partido_id, jugador_id in claves:
        if partido_id not in partidos or jugador_id not in jugadores:
            raise ValueError(f"Falta el cruce de {partido_id} y {jugador_id}")

    titulares = Counter(fila["partido_id"] for fila in minutos if int(fila["titular"]) == 1)
    if any(titulares[partido_id] != 11 for partido_id, _ in claves):
        raise ValueError("Alguna ficha no contiene exactamente 11 titulares")

    minutos.sort(key=lambda fila: (partidos[fila["partido_id"]]["fecha"], fila["jugador_id"]))
    perfiles.sort(key=lambda fila: fila["jugador_id"])
    guardar_tabla(ruta_jugadores, campos_jugadores, perfiles)
    guardar_tabla(ruta_minutos, campos_minutos, minutos)

    cobertura = Counter(partidos[partido_id]["competencia"] for partido_id in titulares)
    for competencia, cantidad in sorted(cobertura.items()):
        print(f"{competencia}: {cantidad} fichas con 11 titulares")
    print(f"{len(minutos)} filas de jugador y partido. {len(jugadores)} perfiles.")


if __name__ == "__main__":
    main()
