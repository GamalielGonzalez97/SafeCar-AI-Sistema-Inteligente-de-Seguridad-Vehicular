setInterval(() => {
  fetch("/estado")
    .then((response) => response.json())
    .then((data) => {
      const estado = document.getElementById("estado");

      const contador = document.getElementById("contador");

      contador.innerHTML = `${data.segundos} segundos`;

      if (data.alerta) {
        estado.innerHTML = "⚠ ALERTA PERSONA EN VEHÍCULO";

        estado.style.background = "red";

        estado.style.color = "white";
      } else if (data.rostro) {
        estado.innerHTML = "Persona detectada";

        estado.style.background = "green";

        estado.style.color = "white";
      } else {
        estado.innerHTML = "Sin detección";

        estado.style.background = "gray";

        estado.style.color = "white";
      }
    });
}, 1000);
