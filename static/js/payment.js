document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('payment-form');
    const litersInput = document.getElementById('liters');
    const totalAmountSpan = document.getElementById('total-amount');
    const payBtn = document.getElementById('pay-btn');
    const alertContainer = document.getElementById('alert-container');
    
    const PRICE_PER_LITER = 2;
    
    function updateTotal() {
        const liters = parseFloat(litersInput.value) || 0;
        const total = (liters * PRICE_PER_LITER).toFixed(2);
        totalAmountSpan.textContent = total;
    }
    
    litersInput.addEventListener('input', updateTotal);
    litersInput.addEventListener('change', updateTotal);
    
    function showAlert(message, type) {
        alertContainer.innerHTML = `
            <div class="alert alert-${type} alert-dismissible fade show" role="alert">
                <i class="bi bi-${type === 'success' ? 'check-circle' : 'exclamation-triangle'} me-2"></i>
                ${message}
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
        `;
    }
    
    function setLoading(loading) {
        if (loading) {
            payBtn.disabled = true;
            payBtn.innerHTML = `
                <span class="spinner-border spinner-border-sm me-2" role="status" aria-hidden="true"></span>
                Processing...
            `;
        } else {
            payBtn.disabled = false;
            payBtn.innerHTML = `<i class="bi bi-shield-lock me-2"></i>Pay via M-Pesa`;
        }
    }
    
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        alertContainer.innerHTML = '';
        
        const phone = document.getElementById('phone').value;
        const liters = litersInput.value;
        
        if (!phone || !liters) {
            showAlert('Please fill in all fields', 'danger');
            return;
        }
        
        if (!phone.match(/^254[0-9]{9}$/)) {
            showAlert('Please enter a valid phone number (254XXXXXXXXX)', 'danger');
            return;
        }
        
        if (parseFloat(liters) < 1 || parseFloat(liters) > 1000) {
            showAlert('Liters must be between 1 and 1000', 'danger');
            return;
        }
        
        setLoading(true);
        
        try {
            const formData = new FormData(form);
            
            const response = await fetch('/pay/', {
                method: 'POST',
                body: formData,
                headers: {
                    'X-Requested-With': 'XMLHttpRequest'
                }
            });
            
            const data = await response.json();
            
            if (data.success) {
                showAlert(`
                    <strong>STK Push sent!</strong><br>
                    Check your phone for the M-Pesa prompt.<br>
                    <small class="text-muted">Amount: KES ${data.amount} for ${data.liters}L of water</small>
                `, 'success');
                form.reset();
                updateTotal();
            } else {
                showAlert(data.error || 'Payment failed. Please try again.', 'danger');
            }
        } catch (error) {
            console.error('Error:', error);
            showAlert('An error occurred. Please try again.', 'danger');
        } finally {
            setLoading(false);
        }
    });
    
    updateTotal();
});
