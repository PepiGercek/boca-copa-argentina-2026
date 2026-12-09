from pathlib import Path

from analisis import cargar, comparar_finales, validar, ventana_comun


def test_integridad_de_fichas():
    raiz = Path(__file__).resolve().parents[1]
    validar(*cargar(raiz))


def test_ventana_y_cruce_de_finales():
    raiz = Path(__file__).resolve().parents[1]
    cal, mins, _, copa = cargar(raiz)
    ventana = ventana_comun(cal)
    resumen, titulares, participantes, _ = comparar_finales(cal, mins)
    assert len(ventana) == 32
    assert len(copa) == 6
    assert set(resumen.index).issubset(ventana["partido_id"])
    assert titulares.issubset(participantes)
