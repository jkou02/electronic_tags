// Configuración
let API_BASE_URL = 'http://localhost:8000';
let autoRefreshInterval = null;

// Inicializar al cargar la página
document.addEventListener('DOMContentLoaded', () => {
    // Cargar URL guardada
    const savedUrl = localStorage.getItem('apiUrl');
    if (savedUrl) {
        API_BASE_URL = savedUrl;
        document.getElementById('apiUrl').value = savedUrl;
    }

    // Cargar datos iniciales
    loadProducts();
    loadTags();

    // Auto-refresh cada 5 segundos
    autoRefreshInterval = setInterval(() => {
        loadProducts();
        loadTags();
    }, 5000);

    // Probar conexión inicial
    testConnection();
});

// Guardar URL del API
document.getElementById('apiUrl').addEventListener('change', (e) => {
    API_BASE_URL = e.target.value;
    localStorage.setItem('apiUrl', API_BASE_URL);
    testConnection();
});

// ==================== CONEXIÓN ====================

async function testConnection() {
    const statusEl = document.getElementById('connectionStatus');

    try {
        const response = await fetch(`${API_BASE_URL}/health`);
        if (response.ok) {
            statusEl.textContent = '✓ Conectado';
            statusEl.className = 'success';
        } else {
            throw new Error('Error de conexión');
        }
    } catch (error) {
        statusEl.textContent = '✗ Sin conexión';
        statusEl.className = 'error';
    }
}

// ==================== PRODUCTOS ====================

async function loadProducts() {
    const container = document.getElementById('productsList');

    try {
        const response = await fetch(`${API_BASE_URL}/api/products`);

        if (!response.ok) {
            throw new Error('Error al cargar productos');
        }

        const products = await response.json();

        if (products.length === 0) {
            container.innerHTML = '<p class="empty-state">No hay productos creados</p>';
            return;
        }

        container.innerHTML = products.map(product => `
            <div class="product-item">
                <div class="product-header">
                    <div>
                        <div class="product-name">${escapeHtml(product.name)}</div>
                        <div class="product-id">ID: ${product.product_id}</div>
                    </div>
                    <div class="product-price">${formatPrice(product.price, product.currency)}</div>
                </div>
                <div class="product-actions">
                    <button onclick="openEditModal('${product.product_id}')" class="btn-secondary">Editar</button>
                    <button onclick="deleteProduct('${product.product_id}')" class="btn-danger">Eliminar</button>
                </div>
            </div>
        `).join('');

    } catch (error) {
        console.error('Error:', error);
        container.innerHTML = '<p class="empty-state">Error al cargar productos</p>';
    }
}

async function createProduct(event) {
    event.preventDefault();

    const name = document.getElementById('productName').value;
    const price = parseFloat(document.getElementById('productPrice').value);
    const currency = document.getElementById('productCurrency').value;

    try {
        const response = await fetch(`${API_BASE_URL}/api/products`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ name, price, currency })
        });

        if (!response.ok) {
            throw new Error('Error al crear producto');
        }

        // Limpiar formulario
        document.getElementById('productForm').reset();

        // Recargar lista
        await loadProducts();

        showNotification('Producto creado exitosamente', 'success');

    } catch (error) {
        console.error('Error:', error);
        showNotification('Error al crear producto', 'error');
    }
}

async function deleteProduct(productId) {
    if (!confirm('¿Estás seguro de eliminar este producto? Se desasignará de todas las etiquetas.')) {
        return;
    }

    try {
        const response = await fetch(`${API_BASE_URL}/api/products/${productId}`, {
            method: 'DELETE'
        });

        if (!response.ok) {
            throw new Error('Error al eliminar producto');
        }

        await loadProducts();
        await loadTags();

        showNotification('Producto eliminado', 'success');

    } catch (error) {
        console.error('Error:', error);
        showNotification('Error al eliminar producto', 'error');
    }
}

function openEditModal(productId) {
    // Buscar el producto
    fetch(`${API_BASE_URL}/api/products/${productId}`)
        .then(response => response.json())
        .then(product => {
            document.getElementById('editProductId').value = product.product_id;
            document.getElementById('editProductName').value = product.name;
            document.getElementById('editProductPrice').value = product.price;
            document.getElementById('editProductCurrency').value = product.currency;

            document.getElementById('editModal').style.display = 'block';
        })
        .catch(error => {
            console.error('Error:', error);
            showNotification('Error al cargar producto', 'error');
        });
}

function closeEditModal() {
    document.getElementById('editModal').style.display = 'none';
}

async function updateProduct(event) {
    event.preventDefault();

    const productId = document.getElementById('editProductId').value;
    const name = document.getElementById('editProductName').value;
    const price = parseFloat(document.getElementById('editProductPrice').value);
    const currency = document.getElementById('editProductCurrency').value;

    try {
        const response = await fetch(`${API_BASE_URL}/api/products/${productId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ name, price, currency })
        });

        if (!response.ok) {
            throw new Error('Error al actualizar producto');
        }

        closeEditModal();
        await loadProducts();
        await loadTags();

        showNotification('Producto actualizado', 'success');

    } catch (error) {
        console.error('Error:', error);
        showNotification('Error al actualizar producto', 'error');
    }
}

// ==================== ETIQUETAS ====================

async function loadTags() {
    const container = document.getElementById('tagsList');

    try {
        const [tagsResponse, productsResponse] = await Promise.all([
            fetch(`${API_BASE_URL}/api/tags`),
            fetch(`${API_BASE_URL}/api/products`)
        ]);

        if (!tagsResponse.ok || !productsResponse.ok) {
            throw new Error('Error al cargar datos');
        }

        const tags = await tagsResponse.json();
        const products = await productsResponse.json();

        if (tags.length === 0) {
            container.innerHTML = '<p class="empty-state">No hay etiquetas conectadas aún</p>';
            return;
        }

        container.innerHTML = tags.map(tag => {
            const assignedProduct = tag.product_id ?
                products.find(p => p.product_id === tag.product_id) : null;

            return `
                <div class="tag-item">
                    <div class="tag-header">
                        <div class="tag-id">🏷️ ${tag.tag_id}</div>
                        <span class="tag-status ${tag.product_id ? 'assigned' : 'unassigned'}">
                            ${tag.product_id ? '● Asignada' : '○ Sin asignar'}
                        </span>
                    </div>
                    
                    ${tag.last_seen ? `
                        <div class="tag-last-seen">
                            Última conexión: ${formatDate(tag.last_seen)}
                        </div>
                    ` : ''}
                    
                    <div class="tag-assignment">
                        <label>Producto asignado:</label>
                        <select onchange="assignProduct('${tag.tag_id}', this.value)">
                            <option value="">-- Sin asignar --</option>
                            ${products.map(p => `
                                <option value="${p.product_id}" ${p.product_id === tag.product_id ? 'selected' : ''}>
                                    ${escapeHtml(p.name)} - ${formatPrice(p.price, p.currency)}
                                </option>
                            `).join('')}
                        </select>
                    </div>
                    
                    ${assignedProduct ? `
                        <div style="margin-top: 10px; padding: 10px; background: rgba(37, 99, 235, 0.1); border-radius: 6px;">
                            <strong>Mostrando:</strong> ${escapeHtml(assignedProduct.name)} - ${formatPrice(assignedProduct.price, assignedProduct.currency)}
                        </div>
                    ` : ''}
                </div>
            `;
        }).join('');

    } catch (error) {
        console.error('Error:', error);
        container.innerHTML = '<p class="empty-state">Error al cargar etiquetas</p>';
    }
}

async function assignProduct(tagId, productId) {
    try {
        if (productId === '') {
            // Desasignar
            const response = await fetch(`${API_BASE_URL}/api/tags/${tagId}/assign`, {
                method: 'DELETE'
            });

            if (!response.ok && response.status !== 404) {
                throw new Error('Error al desasignar');
            }

            showNotification('Producto desasignado', 'success');
        } else {
            // Asignar
            const response = await fetch(`${API_BASE_URL}/api/tags/${tagId}/assign`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ product_id: productId })
            });

            if (!response.ok) {
                throw new Error('Error al asignar producto');
            }

            showNotification('Producto asignado exitosamente', 'success');
        }

        await loadTags();

    } catch (error) {
        console.error('Error:', error);
        showNotification('Error al asignar producto', 'error');
        await loadTags();
    }
}

// ==================== UTILIDADES ====================

function formatPrice(price, currency) {
    const formatted = new Intl.NumberFormat('es-CL').format(price);
    return `${formatted} ${currency}`;
}

function formatDate(dateString) {
    const date = new Date(dateString);
    const now = new Date();
    const diffMs = now - date;
    const diffMins = Math.floor(diffMs / 60000);

    if (diffMins < 1) return 'Ahora mismo';
    if (diffMins < 60) return `Hace ${diffMins} min`;

    const diffHours = Math.floor(diffMins / 60);
    if (diffHours < 24) return `Hace ${diffHours}h`;

    return date.toLocaleString('es-CL');
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

function showNotification(message, type) {
    // Crear notificación temporal
    const notification = document.createElement('div');
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 25px;
        background: ${type === 'success' ? '#10b981' : '#ef4444'};
        color: white;
        border-radius: 8px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        z-index: 10000;
        animation: slideIn 0.3s ease;
        font-weight: 600;
    `;
    notification.textContent = message;

    document.body.appendChild(notification);

    setTimeout(() => {
        notification.style.animation = 'fadeOut 0.3s ease';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

// Cerrar modal al hacer clic fuera
window.onclick = function (event) {
    const modal = document.getElementById('editModal');
    if (event.target === modal) {
        closeEditModal();
    }
}
