const form = document.querySelector('.query-card');
const stage = document.querySelector('.stage');

if (form && stage) {
  form.addEventListener('submit', () => {
    if (form.checkValidity()) {
      stage.classList.add('is-submitting');
      const submitButton = form.querySelector('button[type="submit"]');
      if (submitButton) submitButton.disabled = true;
    }
  });
}
