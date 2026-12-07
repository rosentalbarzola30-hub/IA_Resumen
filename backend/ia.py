
import requests

URL_OLLAMA = "http://localhost:11434/api/generate"
MODELO = "qwen2.5:3b"


def consultar_ia(prompt):
    try:
        respuesta = requests.post(
            URL_OLLAMA,
            json={
                "model": MODELO,
                "prompt": prompt,
                "stream": False
            },
            timeout=180
        )

        respuesta.raise_for_status()
        return respuesta.json()["response"]

    except requests.RequestException as error:
        raise RuntimeError(
            f"No se pudo conectar con Ollama: {error}"
        )


def generar_resumen(texto):
    prompt = f"""
    Analiza el siguiente documento y genera un resumen
    claro y organizado, conservando sus ideas principales.

    DOCUMENTO:
    {texto}
    """
    return consultar_ia(prompt)


def responder_pregunta(texto, pregunta):
    prompt = f"""
    Responde la pregunta utilizando únicamente
    la información del documento.

    Si no encuentras la respuesta, indícalo claramente.

    DOCUMENTO:
    {texto}

    PREGUNTA:
    {pregunta}
    """
    return consultar_ia(prompt)
