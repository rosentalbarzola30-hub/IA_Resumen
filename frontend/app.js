
const archivo = document.getElementById("archivo");
const texto = document.getElementById("texto");
const nombreArchivo = document.getElementById("nombreArchivo");
const btnAnalizar = document.getElementById("btnAnalizar");
const btnLimpiar = document.getElementById("btnLimpiar");
const contenido = document.getElementById("contenido");
const estado = document.getElementById("estado");

archivo.addEventListener("change", () => {
    const seleccionado = archivo.files[0];

    if (seleccionado) {
        nombreArchivo.textContent = seleccionado.name;
        texto.value = "";
    }
});

btnAnalizar.addEventListener("click", async () => {
    const seleccionado = archivo.files[0];
    const textoIngresado = texto.value.trim();

    if (!seleccionado && !textoIngresado) {
        alert("Selecciona un documento o pega un texto.");
        return;
    }

    const datos = new FormData();

    if (seleccionado) {
        datos.append("archivo", seleccionado);
    } else {
        datos.append("texto", textoIngresado);
    }

    estado.textContent = "Procesando contenido...";
    contenido.textContent = "";
    btnAnalizar.disabled = true;

    try {
        const respuesta = await fetch(
            "http://127.0.0.1:5000/api/documento",
            {
                method: "POST",
                body: datos
            }
        );

        const resultado = await respuesta.json();

        if (!respuesta.ok) {
            throw new Error(resultado.error || "Error al procesar.");
        }

        estado.textContent =
            `${resultado.total_palabras} palabras · ` +
            `${resultado.total_caracteres} caracteres`;

        contenido.textContent = resultado.texto;

    } catch (error) {
        estado.textContent = "No se pudo procesar el contenido.";
        alert(error.message);

    } finally {
        btnAnalizar.disabled = false;
    }
});

btnLimpiar.addEventListener("click", () => {
    archivo.value = "";
    texto.value = "";
    nombreArchivo.textContent = "Ningún archivo seleccionado";
    contenido.textContent = "";
    estado.textContent = "Aquí aparecerá el contenido extraído.";
});
