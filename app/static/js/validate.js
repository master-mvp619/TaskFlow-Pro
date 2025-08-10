// Hook simple de validación extra (si quieres añadir reglas dinámicas)
document.addEventListener('DOMContentLoaded', () => {
  const forms = document.querySelectorAll('form[novalidate]');
  forms.forEach(f => {
    f.addEventListener('submit', (e) => {
      if (!f.checkValidity()) {
        e.preventDefault();
        alert('Por favor revisa los campos marcados.');
      }
    });
  });
});
