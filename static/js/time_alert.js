document.addEventListener("DOMContentLoaded", function () {
    // Seleccionamos todas las alertas que tengan la clase 'alert'
    let alertas = document.querySelectorAll('.alert');

    alertas.forEach(function (alerta) {
        setTimeout(function () {
            // Verificamos si Bootstrap tiene la instancia del componente para cerrarlo suavemente
            let bsAlert = new bootstrap.Alert(alerta);
            bsAlert.close();
        }, 3000); // 5000 milisegundos = 5 segundos
    });
});