# KRESSIUM COMMERCE LITE - SERVIDORES ACTIVOS

## Estado Actual: SISTEMA COMPLETO FUNCIONANDO

### Backend API - ACTIVO
**URL:** http://localhost:8000

**Endpoints Disponibles:**
- Documentación Interactiva: http://localhost:8000/docs
- Health Check: http://localhost:8000/health
- API Base: http://localhost:8000/api/v1

**Productos Cargados:** 15 productos industriales de Kressium

### Frontend - ACTIVO
**URL:** http://localhost:3000

**Características:**
- Interfaz moderna con diseño dark mode
- Grid de productos con filtros por categoría
- Información de stock en tiempo real
- Responsive design

---

## Acceso Rápido

### 1. Ver el Sitio Web
Abre tu navegador en: **http://localhost:3000**

Verás:
- Hero section con información de Kressium Commerce
- 15 productos industriales organizados por categorías
- Filtros interactivos por categoría
- Cards de productos con precios, stock y descripción

### 2. Explorar la API
Abre tu navegador en: **http://localhost:8000/docs**

Desde aquí puedes:
- Ver toda la documentación de la API
- Probar endpoints directamente desde el navegador
- Ver modelos de datos y schemas
- Ejecutar requests sin necesidad de terminal

### 3. Verificar Estado
```bash
# Backend
curl http://localhost:8000/health

# Frontend
curl http://localhost:3000
```

---

## Catálogo de Productos Disponibles

### Categorías (15 productos total):

1. **Motores Eléctricos** (1)
   - Motor Eléctrico Industrial 5HP - $2,450 USD

2. **Bombas Industriales** (1)
   - Bomba Centrífuga 10HP - $3,200 USD

3. **Válvulas** (1)
   - Válvula de Bola 2" Acero Inoxidable - $185 USD

4. **Rodamientos** (1)
   - Rodamiento SKF 6205-2RS - $28.50 USD

5. **Sensores** (1)
   - Sensor de Temperatura PT100 - $95 USD

6. **Automatización** (2)
   - PLC Siemens S7-1200 - $1,850 USD
   - Variador de Frecuencia 3HP - $725 USD

7. **Cables** (1)
   - Cable de Control 18 AWG (100m) - $145 USD

8. **Filtración** (1)
   - Filtro de Aire Industrial - $78 USD

9. **Instrumentación** (1)
   - Manómetro Digital 0-200 PSI - $165 USD

10. **Transformadores** (1)
    - Transformador 220V a 110V 5KVA - $580 USD

11. **Transmisión** (1)
    - Acoplamiento Flexible 1" Lovejoy - $125 USD

12. **Lubricantes** (1)
    - Grasa Industrial Mobil XHP 222 (20kg) - $195 USD

13. **Refacciones** (1)
    - Sello Mecánico para Bomba 1.5" - $145 USD

14. **Intercambiadores** (1)
    - Chaqueta de Enfriamiento Industrial - $890 USD

---

## Funcionalidades Implementadas

### Backend (FastAPI)
- Arquitectura Hexagonal/Clean completa
- CRUD de productos
- Gestión de carritos de compra
- Sistema de checkout con cálculo de impuestos y envío
- Estados de órdenes (Pending → Paid → Shipped)
- Servicios fake para pago, envío e impuestos
- Validaciones robustas en todas las capas
- 15 productos de catálogo Kressium

### Frontend (Next.js 14)
- Diseño moderno con gradientes y glassmorphism
- Grid responsive de productos
- Filtros por categoría
- Indicadores de stock visual
- Cards de producto con hover effects
- Diseño dark mode
- Información de precios y disponibilidad

---

## Ejemplo de Uso Completo

### Desde el Navegador Web

1. **Ver productos:** http://localhost:3000
2. **Filtrar por categoría:** Click en los botones de categoría
3. **Ver API:** http://localhost:8000/docs

### Desde Terminal (curl)

```bash
# 1. Ver todos los productos
curl http://localhost:8000/api/v1/products | python3 -m json.tool

# 2. Crear un carrito
curl -X POST http://localhost:8000/api/v1/carts/customer/cliente-001

# 3. Ver un producto específico (necesitas el ID del paso 1)
curl http://localhost:8000/api/v1/products/{product_id}

# 4. Agregar al carrito (usa IDs reales de los pasos anteriores)
curl -X POST http://localhost:8000/api/v1/carts/{cart_id}/items \
  -H "Content-Type: application/json" \
  -d '{"product_id": "{product_id}", "quantity": 2}'

# 5. Hacer checkout
curl -X POST http://localhost:8000/api/v1/carts/{cart_id}/checkout \
  -H "Content-Type: application/json" \
  -d '{
    "street": "Av. Reforma 123",
    "city": "Ciudad de México",
    "state": "CDMX",
    "postal_code": "06600",
    "country": "MX",
    "shipping_method": "standard"
  }'

# 6. Pagar orden
curl -X POST http://localhost:8000/api/v1/orders/{order_id}/pay \
  -H "Content-Type: application/json" \
  -d '{"payment_method_token": "approved"}'
```

---

## Arquitectura Implementada

```
Frontend (Next.js)          Backend (FastAPI)
http://localhost:3000       http://localhost:8000
        │                           │
        │    HTTP Requests          │
        └──────────────────────────>│
                                    │
                            ┌───────▼────────┐
                            │  API REST      │
                            │  Controllers   │
                            └───────┬────────┘
                                    │
                            ┌───────▼────────┐
                            │  Use Cases     │
                            │  (Application) │
                            └───────┬────────┘
                                    │
                            ┌───────▼────────┐
                            │  Domain Layer  │
                            │  Entities, VOs │
                            └───────┬────────┘
                                    │
                            ┌───────▼────────┐
                            │  Repositories  │
                            │  (InMemory)    │
                            └────────────────┘
```

---

## Características Técnicas

### Backend
- **Lenguaje:** Python 3.13
- **Framework:** FastAPI
- **Arquitectura:** Hexagonal/Clean
- **Persistencia:** InMemory (listo para SQLite)
- **Validación:** Pydantic
- **Documentación:** OpenAPI/Swagger automática

### Frontend
- **Framework:** Next.js 14 (App Router)
- **Lenguaje:** TypeScript
- **Estilos:** TailwindCSS
- **UI:** Diseño custom con gradientes
- **Estado:** React hooks

---

## Próximos Pasos Recomendados

1. Explorar la UI en http://localhost:3000
2. Probar la API en http://localhost:8000/docs
3. Implementar página de detalle de producto
4. Agregar funcionalidad de carrito
5. Implementar flujo de checkout completo
6. Agregar autenticación de usuarios

---

## Contacto y Soporte

Para más información:
- Ver README.md principal
- Ver QUICK_START.md para ejemplos detallados
- Documentación API: http://localhost:8000/docs

---

**Proyecto creado con:**
- Arquitectura Hexagonal/Clean
- Domain-Driven Design
- Test-Driven Development (preparado)
- Best practices de ingeniería de software

**Kressium Commerce Lite** - E-commerce modular profesional
