"""Cálculos reproducibles a partir de las fichas de Boca de 2026."""

from datetime import datetime
from pathlib import Path

import pandas as pd

INICIO = "2026-07-16"
FIN = "2026-12-02"
TORNEOS = ["Copa Argentina", "Copa Sudamericana", "Clausura"]
FINALES = {"Sudamericana": "sd-2026-1727", "Copa Argentina": "ca-2026-3716"}
PROVEEDOR_XG = "OrcaScore"


def _bandera(serie):
    valores = serie.str.strip().str.casefold()
    equivalencias = {
        "sí": True, "si": True, "true": True, "1": True,
        "no": False, "false": False, "0": False,
    }
    desconocidos = set(valores) - set(equivalencias) - {""}
    if desconocidos:
        raise ValueError(f"Valores desconocidos en {serie.name}: {sorted(desconocidos)}")
    return valores.map(equivalencias).astype("boolean")


def cargar(raiz=Path.cwd()):
    carpeta = Path(raiz) / "data" / "processed"
    tablas = {
        nombre: pd.read_csv(
            carpeta / f"{nombre}_2026.csv",
            dtype=str,
            keep_default_na=False,
            encoding="utf-8-sig",
        )
        for nombre in ("calendario", "minutos", "jugadores", "copa_argentina")
    }
    cal = tablas["calendario"]
    cal["fecha"] = pd.to_datetime(cal["fecha"], format="%Y-%m-%d")
    for campo in (
        "duracion_min", "gf", "gc", "horas_desde_anterior", "remates_boca",
        "remates_rival", "posesion_boca", "xg_boca", "xg_rival",
    ):
        cal[campo] = pd.to_numeric(cal[campo].replace("", None))
    mins = tablas["minutos"]
    mins["minutos"] = pd.to_numeric(mins["minutos"].replace("", None))
    for campo in ("titular", "ingreso_confirmado"):
        mins[campo] = _bandera(mins[campo])
    mins["jugo"] = mins["titular"].fillna(False) | mins["ingreso_confirmado"].fillna(False)
    mins["ingreso_sin_minutos"] = mins["jugo"] & mins["minutos"].isna()

    jugadores = tablas["jugadores"]
    nacimientos = ("fecha_nacimiento", "nacimiento", "fecha_nac", "nacimiento_iso", "fecha_nacimiento_iso")
    campo = next((nombre for nombre in nacimientos if nombre in jugadores), None)
    if campo is None:
        raise ValueError(f"No se encontró la fecha de nacimiento en {jugadores.columns.tolist()}")
    jugadores["nacimiento"] = pd.to_datetime(jugadores[campo].replace("", None), format="%Y-%m-%d")
    return cal, mins, jugadores, tablas["copa_argentina"]


def ventana_comun(cal):
    seleccion = cal["competencia"].isin(TORNEOS) & cal["fecha"].between(INICIO, FIN)
    return cal.loc[seleccion].sort_values(["fecha", "inicio_local"]).copy()


def comparar_finales(cal, mins):
    resumen = cal.set_index("partido_id").loc[list(FINALES.values()), [
        "fecha", "competencia", "rival", "gf", "gc",
    ]]
    jugadores = mins.loc[mins["partido_id"].isin(FINALES.values()) & mins["jugo"]]
    titulares = [
        set(jugadores.loc[
            jugadores["partido_id"].eq(pid) & jugadores["titular"].fillna(False), "jugador_id"
        ])
        for pid in FINALES.values()
    ]
    participantes = [
        set(jugadores.loc[jugadores["partido_id"].eq(pid), "jugador_id"])
        for pid in FINALES.values()
    ]
    once = set.intersection(*titulares)
    ambos = set.intersection(*participantes)
    return resumen, once, ambos, jugadores


def rotacion(cal, mins, once):
    titulares = (
        mins.loc[mins["titular"].fillna(False)]
        .groupby("partido_id")["jugador_id"]
        .agg(set)
        .to_dict()
    )
    tabla = cal.copy()
    tabla["del_once_final"] = [
        len(titulares[pid] & once) if pid in titulares else pd.NA
        for pid in tabla["partido_id"]
    ]
    tabla["cambios_desde_anterior"] = [
        len(titulares[pid] - titulares[anterior])
        if pid in titulares and anterior in titulares else pd.NA
        for pid, anterior in zip(tabla["partido_id"], tabla["anterior_id"])
    ]
    return tabla


def reparto(periodo, mins):
    cruces = mins.merge(
        periodo[["partido_id", "competencia"]], on="partido_id", validate="many_to_one"
    )
    nombres = cruces.set_index("jugador_id")["jugador"].to_dict()
    posibles = periodo.groupby("competencia")["duracion_min"].sum().reindex(TORNEOS)
    agregado = cruces.groupby(["jugador_id", "competencia"]).agg(
        minutos=("minutos", lambda datos: datos.sum(min_count=1)),
        titularidades=("titular", "sum"),
        partidos_jugados=("jugo", "sum"),
        ingresos_sin_minutos=("ingreso_sin_minutos", "sum"),
    )
    indice = pd.MultiIndex.from_product([nombres, TORNEOS], names=agregado.index.names)
    tabla = agregado.reindex(indice, fill_value=0).reset_index()
    sin_cifra = tabla["minutos"].eq(0) & tabla["ingresos_sin_minutos"].gt(0)
    tabla.loc[sin_cifra, "minutos"] = float("nan")
    tabla["jugador"] = tabla["jugador_id"].map(nombres)
    tabla["minutos_posibles"] = tabla["competencia"].map(posibles)
    tabla["porcentaje"] = 100 * tabla["minutos"] / tabla["minutos_posibles"]
    return tabla


def sub21(cal, mins, jugadores):
    copa = cal.loc[cal["competencia"].eq("Copa Argentina"), ["partido_id", "fecha", "rival", "dt"]]
    jugados = mins.loc[mins["jugo"]].merge(copa, on="partido_id", validate="many_to_one")
    jugados = jugados.merge(
        jugadores[["jugador_id", "nacimiento"]], on="jugador_id", how="left", validate="many_to_one"
    )
    fecha = jugados["fecha"].dt
    nacimiento = jugados["nacimiento"].dt
    antes_del_cumple = (
        fecha.month.lt(nacimiento.month)
        | (fecha.month.eq(nacimiento.month) & fecha.day.lt(nacimiento.day))
    )
    jugados["edad"] = fecha.year - nacimiento.year - antes_del_cumple.astype(int)
    jovenes = jugados.loc[jugados["edad"].lt(21)]
    tabla = copa.merge(
        jovenes.groupby("partido_id").agg(
            minutos_sub21=("minutos", lambda datos: datos.sum(min_count=1)),
            jugadores_sub21=("jugador", lambda nombres: ", ".join(sorted(nombres))),
            sub21_sin_minutos=("ingreso_sin_minutos", "sum"),
        ),
        on="partido_id", how="left", validate="one_to_one",
    )
    tabla["jugadores_sin_edad"] = tabla["partido_id"].map(
        jugados["edad"].isna().groupby(jugados["partido_id"]).sum()
    )
    sin_juveniles = tabla["jugadores_sub21"].isna() & tabla["jugadores_sin_edad"].eq(0)
    tabla.loc[sin_juveniles, "minutos_sub21"] = 0
    tabla["sub21_sin_minutos"] = tabla["sub21_sin_minutos"].fillna(0).astype(int)
    return tabla.sort_values("fecha")


def rendimiento(partidos, grupo):
    filas = []
    for nombre, juegos in partidos.groupby(grupo, sort=False):
        tiros = juegos.loc[juegos["remates_boca"].notna()]
        xg = juegos.loc[
            juegos["proveedor_xg"].eq(PROVEEDOR_XG)
            & juegos["xg_boca"].notna() & juegos["xg_rival"].notna()
        ]
        total_tiros = tiros["remates_boca"].sum(min_count=1)
        filas.append({
            grupo: nombre,
            "partidos": len(juegos),
            "ganados": juegos["gf"].gt(juegos["gc"]).sum(),
            "empatados": juegos["gf"].eq(juegos["gc"]).sum(),
            "perdidos": juegos["gf"].lt(juegos["gc"]).sum(),
            "gf": juegos["gf"].sum(),
            "gc": juegos["gc"].sum(),
            "gf_por_partido": juegos["gf"].mean(),
            "gc_por_partido": juegos["gc"].mean(),
            "partidos_con_remates": len(tiros),
            "remates": total_tiros,
            "conversion_pct": 100 * tiros["gf"].sum() / total_tiros if total_tiros > 0 else float("nan"),
            "partidos_con_xg": len(xg),
            "xg_boca_por_partido": xg["xg_boca"].mean(),
            "xg_rival_por_partido": xg["xg_rival"].mean(),
        })
    return pd.DataFrame(filas)


def por_descanso(partidos):
    con_horas = partidos.loc[partidos["horas_desde_anterior"].notna()].copy()
    con_horas["intervalo"] = con_horas["horas_desde_anterior"].ge(96).map({
        False: "Menos de 96 h", True: "96 h o más",
    })
    return rendimiento(con_horas, "intervalo")


def validar(cal, mins, jugadores, copa):
    assert cal["partido_id"].ne("").all() and cal["partido_id"].is_unique
    assert copa["partido_id"].is_unique
    proyectada = cal.loc[cal["competencia"].eq("Copa Argentina"), "partido_id"]
    assert set(copa["partido_id"]) == set(proyectada)
    assert not mins[["partido_id", "jugador_id"]].eq("").any().any()
    assert not mins.duplicated(["partido_id", "jugador_id"]).any()
    assert set(mins["partido_id"]) == set(cal["partido_id"])
    assert jugadores["jugador_id"].ne("").all() and jugadores["jugador_id"].is_unique
    assert set(mins["jugador_id"]).issubset(jugadores["jugador_id"])
    assert mins["titular"].notna().all()
    once = mins.groupby("partido_id")["titular"].sum()
    assert once.eq(11).all(), once.loc[once.ne(11)].to_dict()
    assert mins.loc[mins["minutos"].eq(0), "ingreso_confirmado"].eq(False).fillna(False).all()
    assert mins.loc[mins["minutos"].eq(0), "jugo"].eq(False).all()
    assert mins.loc[mins["minutos"].gt(0), "jugo"].all()
    minutos_con_tope = mins.merge(cal[["partido_id", "duracion_min"]], on="partido_id")
    conocidos = minutos_con_tope.loc[minutos_con_tope["minutos"].notna()]
    assert conocidos["minutos"].between(0, conocidos["duracion_min"]).all()

    horarios = {
        fila.partido_id: datetime.fromisoformat(fila.inicio_local)
        for fila in cal.itertuples() if fila.inicio_local
    }
    assert all(hora.utcoffset() is not None for hora in horarios.values())
    ids = set(cal["partido_id"])
    for fila in cal.itertuples():
        anterior = fila.anterior_id
        assert not anterior or anterior in ids, (fila.partido_id, anterior)
        if fila.partido_id not in horarios or anterior not in horarios:
            assert pd.isna(fila.horas_desde_anterior), fila.partido_id
            continue
        horas = (horarios[fila.partido_id] - horarios[anterior]).total_seconds() / 3600
        assert horas > 0 and abs(horas - fila.horas_desde_anterior) < 0.011, fila.partido_id

    con_xg = cal["xg_boca"].notna() | cal["xg_rival"].notna()
    assert cal.loc[con_xg, ["xg_boca", "xg_rival"]].notna().all().all()
    assert cal.loc[con_xg, ["proveedor_xg", "fuente_xg"]].fillna("").ne("").all().all()
