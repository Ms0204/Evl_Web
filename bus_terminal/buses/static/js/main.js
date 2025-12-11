// Main JavaScript for Bus Terminal Management System

document.addEventListener('DOMContentLoaded', function() {
    console.log('Bus Terminal Management System loaded');
    
    // Initialize tooltips if Bootstrap is available
    if (typeof bootstrap !== 'undefined') {
        const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
        tooltipTriggerList.map(function (tooltipTriggerEl) {
            return new bootstrap.Tooltip(tooltipTriggerEl);
        });
    }

    // Set width for state progress bars from data attribute
    const progressBars = document.querySelectorAll('.state-progress[data-width]');
    progressBars.forEach(bar => {
        const width = bar.getAttribute('data-width');
        // Limitar el ancho máximo a 100% para visualización
        const maxWidth = Math.min(width * 10, 100); // Escalar para mejor visualización
        bar.style.width = maxWidth + '%';
    });

    // Search form enhancement
    const searchForms = document.querySelectorAll('form');
    searchForms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const inputs = form.querySelectorAll('input[type="text"]');
            inputs.forEach(input => {
                input.value = input.value.trim();
            });
        });
    });

    // Add animation to stat cards
    const statCards = document.querySelectorAll('.stat-card');
    statCards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.1}s`;
    });

    // Table row hover effect
    const tableRows = document.querySelectorAll('table tbody tr');
    tableRows.forEach(row => {
        row.addEventListener('mouseenter', function() {
            this.style.backgroundColor = '#f0f9ff';
        });
        row.addEventListener('mouseleave', function() {
            this.style.backgroundColor = '';
        });
    });

    // Confirmation for delete actions
    const deleteButtons = document.querySelectorAll('a[data-confirm]');
    deleteButtons.forEach(btn => {
        btn.addEventListener('click', function(e) {
            if (!confirm(this.getAttribute('data-confirm'))) {
                e.preventDefault();
            }
        });
    });
});

// Utility function to format dates
function formatDate(dateString) {
    const options = { year: 'numeric', month: 'long', day: 'numeric', hour: '2-digit', minute: '2-digit' };
    return new Date(dateString).toLocaleDateString('es-CO', options);
}

// Utility function to format currency
function formatCurrency(value) {
    return new Intl.NumberFormat('es-CO', { 
        style: 'currency', 
        currency: 'COP' 
    }).format(value);
}

// Function to show alerts
function showAlert(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    const container = document.querySelector('.main-content');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);
    }
}

// Export functions for use in other scripts
window.BusTerminal = {
    formatDate,
    formatCurrency,
    showAlert
};
