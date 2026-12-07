
from pathlib import Path
from pypdf import PdfReader
from docx import Document


def extraer_texto(archivo):
    extension = Path(archivo.filename).suffix.lower()

    if extension == ".pdf":
        lector = PdfReader(archivo)
        texto = ""

        for pagina in lector.pages:
            contenido = pagina.extract_text()
            if contenido:
                texto += contenido + "\n"

        return texto

    elif extension == ".docx":
        documento = Document(archivo)
        texto = ""

        for parrafo in documento.paragraphs:
            if parrafo.text.strip():
                texto += parrafo.text + "\n"

        for tabla in documento.tables:
            for fila in tabla.rows:
                texto += " | ".join(
                    celda.text for celda in fila.cells
                ) + "\n"

        return texto

    elif extension == ".txt":
        contenido = archivo.read()

        try:
            return contenido.decode("utf-8-sig")
        except UnicodeDecodeError:
            return contenido.decode("latin-1")

    else:
        raise ValueError("Formato no permitido. Usa PDF, DOCX o TXT.")
