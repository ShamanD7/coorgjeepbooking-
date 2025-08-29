const scriptURL = '1ZuKjbK0-5g6XH8taKtp7KIw-8sojhKzV1RJdX0CVCps';
const form = document.getElementById('booking-form');

form.addEventListener('submit', e => {
  e.preventDefault();
  const formData = new FormData(form);

  fetch(scriptURL, { method: 'POST', body: formData })
    .then(response => response.json())  // parse JSON response
    .then(data => {
      alert("✅ Booking submitted!");
      form.reset();
    })
    .catch(error => {
      console.error('Error!', error);
      alert("❌ Something went wrong. Please try again.");
    });
});
