# Guía de Inicio Rápido - Kressium Commerce Lite

## Estado del Servidor

### Backend - ACTIVO
El servidor backend está corriendo en: **http://localhost:8000**

## URLs Importantes

### API Backend
- **API Base**: http://localhost:8000
- **Documentación Swagger**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **Productos**: http://localhost:8000/api/v1/products

### Datos Cargados
- 15 productos industriales de Kressium ya están disponibles
- Categorías: Motores, Bombas, Válvulas, Sensores, PLCs, Cables, Filtros, Instrumentación, Transformadores, Acoplamientos, Lubricantes, Variadores, Refacciones, Intercambiadores

## Endpoints Principales

### Productos
```bash
# Listar todos los productos
curl http://localhost:8000/api/v1/products

# Ver un producto específico
curl http://localhost:8000/api/v1/products/{product_id}

# Crear un nuevo producto
curl -X POST http://localhost:8000/api/v1/products \
  -H "Content-Type: application/json" \
  -d '{
    "sku": "TEST-001",
    "name": "Producto de Prueba",
    "price": 100.00,
    "currency": "USD",
    "stock": 10,
    "description": "Descripción del producto"
  }'
```

### Carrito
```bash
# Crear carrito para un cliente
curl -X POST http://localhost:8000/api/v1/carts/customer/{customer_id}

# Agregar producto al carrito
curl -X POST http://localhost:8000/api/v1/carts/{cart_id}/items \
  -H "Content-Type: application/json" \
  -d '{
    "product_id": "{product_id}",
    "quantity": 2
  }'

# Ver carrito
curl http://localhost:8000/api/v1/carts/{cart_id}
```

### Checkout y Órdenes
```bash
# Hacer checkout
curl -X POST http://localhost:8000/api/v1/carts/{cart_id}/checkout \
  -H "Content-Type: application/json" \
  -d '{
    "street": "123 Main St",
    "city": "Ciudad de México",
    "state": "CDMX",
    "postal_code": "01000",
    "country": "MX",
    "shipping_method": "standard"
  }'

# Pagar orden
curl -X POST http://localhost:8000/api/v1/orders/{order_id}/pay \
  -H "Content-Type: application/json" \
  -d '{
    "payment_method_token": "valid_token"
  }'
```

## Ejemplo de Flujo Completo

### 1. Listar productos disponibles
```bash
curl http://localhost:8000/api/v1/products
```

### 2. Crear un carrito para el cliente "customer-123"
```bash
CART_RESPONSE=$(curl -s -X POST http://localhost:8000/api/v1/carts/customer/customer-123)
CART_ID=$(echo $CART_RESPONSE | python3 -c "import sys, json; print(json.load(sys.stdin)['id'])")
echo "Cart ID: $CART_ID"
```

### 3. Obtener el ID de un producto (por ejemplo, el primero)
```bash
PRODUCT_RESPONSE=$(curl -s http://localhost:8000/api/v1/products)
PRODUCT_ID=$(echo $PRODUCT_RESPONSE | python3 -c "import sys, json; print(json.load(sys.stdin)[0]['id'])")
echo "Product ID: $PRODUCT_ID"
```

### 4. Agregar producto al carrito
```bash
curl -X POST http://localhost:8000/api/v1/carts/$CART_ID/items \
  -H "Content-Type: application/json" \
  -d "{\"product_id\": \"$PRODUCT_ID\", \"quantity\": 2}"
```

### 5. Hacer checkout
```bash
ORDER_RESPONSE=$(curl -s -X POST http://localhost:8000/api/v1/carts/$CART_ID/checkout \
  -H "Content-Type: application/json" \
  -d '{
    "street": "Av. Reforma 123",
    "city": "Ciudad de México",
    "state": "CDMX",
    "postal_code": "06600",
    "country": "MX",
    "shipping_method": "standard"
  }')
ORDER_ID=$(echo $ORDER_RESPONSE | python3 -c "import sys, json; print(json.load(sys.stdin)['order']['id'])")
echo "Order ID: $ORDER_ID"
```

### 6. Pagar la orden
```bash
curl -X POST http://localhost:8000/api/v1/orders/$ORDER_ID/pay \
  -H "Content-Type: application/json" \
  -d '{"payment_method_token": "approved_payment"}'
```

## Notas sobre Servicios Fake

### Payment Gateway
- Token "declined" → Rechazado
- Montos terminados en .99 → Rechazado
- Otros tokens → Aprobado

### Cálculo de Impuestos
- México (MX): 16% IVA
- USA (US): 8%
- Canadá (CA): 13%
- Otros: 10%

### Envío
- Standard: $5/kg, 5-7 días
- Express: $10/kg, 2-3 días
- Overnight: $20/kg, 1 día
- Internacional: +50% costo, +3 días

## Frontend

El frontend está configurado pero aún no implementado. Para desarrollarlo:

```bash
cd frontend
npm install
npm run dev
```

El frontend estará disponible en: http://localhost:3000

## Características Implementadas

- Arquitectura Hexagonal/Clean completa
- Domain Layer con Value Objects y Entities
- Application Layer con Use Cases
- API REST con FastAPI
- Validaciones fuertes en todas las capas
- Eventos de dominio
- Repositorios InMemory
- Servicios fake (Payment, Shipping, Tax)
- 15 productos industriales de Kressium

## Próximos Pasos

1. Implementar frontend con Next.js
2. Agregar tests unitarios
3. Implementar persistencia con SQLite
4. Agregar autenticación
5. Panel de administración

## Contacto

Para más información, consulta el README.md principal del proyecto.
