document.getElementById('wishForm').addEventListener('submit', function(event) {
    event.preventDefault();

    const name = document.getElementById('name').value;
    const year = document.getElementById('year').value;
    const resultDiv = document.getElementById('wishResult');

    fetch('/generate_wish', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ name: name, year: year }),
    })
    .then(response => response.json())
    .then(data => {
        if (data.wish) {
            resultDiv.textContent = data.wish;
            resultDiv.style.display = 'block';
        } else {
            resultDiv.textContent = 'Error: ' + data.error;
            resultDiv.style.display = 'block';
        }
    })
    .catch((error) => {
        console.error('Error:', error);
        resultDiv.textContent = 'An error occurred. Please try again.';
        resultDiv.style.display = 'block';
    });
});
