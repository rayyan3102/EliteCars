// Booking form handling
document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('bookingForm');
    
    if (form) {
        form.addEventListener('submit', handleBooking);
    }
});

function handleBooking(e) {
    e.preventDefault();
    
    const button = document.querySelector('.submit-btn');
    button.disabled = true;
    button.innerHTML = 'Processing...';
    
    // Get form data
    const data = {
        car_id: parseInt(document.getElementById('carId').value),
        name: document.getElementById('customerName').value
    };
    
    // Send to server
    fetch('/api/book', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(result => {
        if (result.success) {
            showSuccess(result.booking);
        } else {
            alert('Failed: ' + result.message);
            button.disabled = false;
            button.innerHTML = 'Book Now';
        }
    })
    .catch(error => {
        alert('Error! Please try again.');
        button.disabled = false;
        button.innerHTML = 'Book Now';
    });
}

function showSuccess(booking) {
    const html = `
        <div class="success-message">
            <h3>✅ Booking Successful!</h3>
            <p><strong>Car:</strong> ${booking.car_name}</p>
            <p><strong>Customer:</strong> ${booking.customer}</p>
            <p><strong>Price:</strong> $${booking.price}/day</p>
            <a href="/cars" class="back-btn">Book Another Car</a>
        </div>
    `;
    
    document.getElementById('bookingForm').innerHTML = html;
}