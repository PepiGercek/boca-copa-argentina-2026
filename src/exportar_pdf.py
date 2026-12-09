"""Exporta las láminas en su orden de lectura y verifica el PDF."""

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image
from pypdf import PdfReader
from pypdfium2 import PdfDocument
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen.canvas import Canvas

RAIZ = Path(__file__).resolve().parents[1]
REPORTES = RAIZ / "reports"
TAMANO_PNG = (1080, 1350)
TAMANO_PAGINA = (540, 675)
LAMINAS = (
    "carrusel_01_portada.png",
    "carrusel_02_evolucion.png",
    "carrusel_03_heatmap.png",
    "carrusel_08_enner.png",
    "carrusel_04_juveniles.png",
    "carrusel_05_calendario.png",
    "carrusel_06_conversion.png",
    "carrusel_07_banco.png",
    "carrusel_09_repo.png",
)
SALIDA = REPORTES / "carrusel_boca_copa_argentina_2026.pdf"
URL_REPO = "https://github.com/PepiGercek/boca-copa-argentina-2026"


def escribir_pdf(destino):
    pdf = Canvas(str(destino), pagesize=TAMANO_PAGINA, pageCompression=1)
    pdf.setTitle("Boca campeón de la Copa Argentina 2026")
    pdf.setSubject("Reparto de minutos, el once de las finales y el triplete de Enner Valencia")
    for nombre in LAMINAS:
        with Image.open(REPORTES / nombre) as png:
            if png.size != TAMANO_PNG or png.mode != "RGB":
                raise ValueError(f"Tamaño o modo inesperado en {nombre}")
            pdf.drawImage(ImageReader(png), 0, 0, *TAMANO_PAGINA)
        if nombre == LAMINAS[-1]:
            pdf.linkURL(URL_REPO, (36, 315, 504, 415), relative=0, thickness=0)
        pdf.showPage()
    pdf.save()


def verificar_pdf(ruta):
    with ruta.open("rb") as archivo:
        paginas = PdfReader(archivo).pages
        if len(paginas) != len(LAMINAS):
            raise ValueError("Cantidad de páginas incorrecta")
        for pagina, nombre in zip(paginas, LAMINAS):
            dimensiones = (float(pagina.mediabox.width), float(pagina.mediabox.height))
            if dimensiones != TAMANO_PAGINA:
                raise ValueError(f"Tamaño de página incorrecto en {nombre}")
            imagenes = list(pagina.images)
            if len(imagenes) != 1:
                raise ValueError(f"Cantidad de imágenes incorrecta en {nombre}")
            with Image.open(REPORTES / nombre) as fuente:
                incrustada = imagenes[0].image.convert("RGB")
                if incrustada.size != fuente.size or incrustada.tobytes() != fuente.tobytes():
                    raise ValueError(f"El PDF no conserva la imagen de {nombre}")

        enlaces = [referencia.get_object() for referencia in paginas[-1].get("/Annots", [])]
        destinos = [
            enlace.get("/A", {}).get("/URI") for enlace in enlaces
            if enlace.get("/Subtype") == "/Link"
        ]
        if destinos != [URL_REPO]:
            raise ValueError("El enlace de la última página no apunta al repo.")


def renderizar_revision(ruta, destino):
    ancho, alto = 270, 338
    columnas = 3
    filas = (len(LAMINAS) + columnas - 1) // columnas
    mosaico = Image.new("RGB", (columnas * ancho, filas * alto), "#0e1726")
    with PdfDocument(ruta) as documento:
        for numero in range(len(documento)):
            pagina = documento[numero]
            try:
                mapa = pagina.render(scale=2)
                try:
                    imagen = mapa.to_pil()
                    if imagen.size != TAMANO_PNG:
                        raise ValueError(f"Tamaño de render incorrecto en la página {numero + 1}")
                    miniatura = imagen.resize((ancho, alto), Image.Resampling.LANCZOS)
                    mosaico.paste(miniatura, (numero % columnas * ancho, numero // columnas * alto))
                finally:
                    mapa.close()
            finally:
                pagina.close()
    mosaico.save(destino)


def main():
    argumentos = argparse.ArgumentParser(description=__doc__)
    argumentos.add_argument("--revision", type=Path, help="Ruta opcional del mosaico del PDF")
    opciones = argumentos.parse_args()

    with TemporaryDirectory(dir=REPORTES) as temporal:
        borrador = Path(temporal) / SALIDA.name
        escribir_pdf(borrador)
        verificar_pdf(borrador)
        if opciones.revision:
            renderizar_revision(borrador, opciones.revision)
        borrador.replace(SALIDA)

    print(f"PDF verificado: {SALIDA.relative_to(RAIZ)} | {len(LAMINAS)} paginas | 4:5")
    print(f"Las {len(LAMINAS)} paginas coinciden pixel a pixel con los PNG de origen.")
    print(f"Enlace verificado en la ultima pagina: {URL_REPO}")
    if opciones.revision:
        print(f"Revision renderizada: {opciones.revision}")


if __name__ == "__main__":
    main()
