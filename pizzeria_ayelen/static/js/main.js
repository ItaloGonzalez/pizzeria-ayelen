document.addEventListener('DOMContentLoaded', function() {
    // Formulario de pedidos
    const form = document.getElementById('pedidoForm');
    
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const formData = {
            nombre: document.getElementById('nombre').value,
            telefono: document.getElementById('telefono').value,
            direccion: document.getElementById('direccion').value,
            pedido: document.getElementById('pedido').value,
            pago: document.querySelector('input[name="pago"]:checked')?.value || ''
        };
        
        try {
            const response = await fetch('/api/pedidos', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(formData