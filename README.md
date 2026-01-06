# Kressium Commerce Lite

E-commerce modular con arquitectura limpia/hexagonal, enfocado en productos y órdenes de Kressium (importación/intermediación), con dominio robusto, validaciones fuertes y UI moderna.

![Architecture](https://img.shields.io/badge/Architecture-Hexagonal-blue)
![Python](https://img.shields.io/badge/Python-3.11+-green)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-teal)
![Next.js](https://img.shields.io/badge/Next.js-14+-black)
![TypeScript](https://img.shields.io/badge/TypeScript-5.3+-blue)

## Tabla de Contenidos

- [Descripción](#descripción)
- [Características](#características)
- [Arquitectura](#arquitectura)
- [Tecnologías](#tecnologías)
- [Instalación](#instalación)
- [Uso](#uso)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [API Documentation](#api-documentation)
- [Testing](#testing)
- [Roadmap](#roadmap)

## Descripción

Kressium Commerce Lite es un e-commerce "lite" pero serio a nivel ingeniería que demuestra:

- **Dominio sólido**: Entidades, reglas de negocio, value objects, invariantes
- **Casos de uso claros**: Application layer bien definida
- **Infraestructura intercambiable**: In-memory / SQLite / servicios fake
- **API bien diseñada**: FastAPI con OpenAPI/Swagger
- **UI moderna "wow"**: Next.js 14 con Tailwind CSS, Framer Motion, shadcn/ui
- **Calidad**: Tests, linters, arquitectura mantenible

## Características

### Backend (Python + FastAPI)

- **Arquitectura Hexagonal/Clean**
  - Dominio independiente de frameworks
  - Ports & Adapters pattern
  - Dependency Injection

- **Domain Layer completo**
  - Value Objects: Money, Quantity, Email, Sku, Address, IDs
  - Entities: Product, Cart, Order, Customer
  - Domain Events: OrderCreated, OrderPaid, OrderShipped, OrderCancelled
  - Validaciones fuertes e invariantes

- **Application Layer**
  - Use Cases: CreateProduct, AddToCart, Checkout, PayOrder, CancelOrder, ShipOrder
  - Ports (Interfaces): Repositories y Services
  - DTOs y Mappers

- **Adapters & Infrastructure**
  - InMemory repositories (para tests y desarrollo rápido)
  - Fake services: PaymentGateway, ShippingService, TaxService
  - API REST con FastAPI

- **Reglas de Negocio**
  - Precio nunca negativo
  - Stock nunca negativo
  - Cantidad > 0
  - Moneda consistente en totales
  - Validación de stock en checkout
  - Decremento de stock al pagar
  - Estados de orden (PendingPayment → Paid → Shipped / Cancelled)

### Frontend (Next.js + TypeScript)

- **UI Moderna**
  - Next.js 14 (App Router)
  - TypeScript
  - Tailwind CSS
  - shadcn/ui components
  - Framer Motion (animaciones)
  - Dark mode por defecto

- **Páginas**
  - Landing / Storefront
  - Product detail
  - Cart drawer
  - Checkout flow
  - Orders page

## Arquitectura

```
┌─────────────────────────────────────────┐
│            API REST (FastAPI)            │
│         Controllers & Schemas            │
└───────────────┬─────────────────────────┘
                │
┌───────────────▼─────────────────────────┐
│         Application Layer                │
│    Use Cases (Business Logic)            │
│         DTOs & Mappers                   │
└──┬────────────────────────────────────┬──┘
   │                                    │
   │  Ports (Interfaces)                │
   │                                    │
┌──▼─────────────┐         ┌────────────▼──┐
│   Repositories  │         │   Services    │
│   (Storage)     │         │   (External)  │
└──┬─────────────┘         └────────────┬──┘
   │                                    │
┌──▼────────────────────────────────────▼──┐
│          Domain Layer                     │
│   Entities, Value Objects, Events         │
│   Business Rules & Invariants             │
└───────────────────────────────────────────┘
```

### Capas

1. **Domain Layer** (`src/domain/`)
   - Entities: Product, Cart, Order, Customer
   - Value Objects: Money, Quantity, Email, Sku, Address
   - Events: OrderCreated, OrderPaid, etc.
   - Exceptions: DomainException, ValidationError, etc.

2. **Application Layer** (`src/application/`)
   - Use Cases: Orquestación de lógica de negocio
   - Ports: Interfaces para repositorios y servicios
   - DTOs: Objetos de transferencia de datos

3. **Adapters** (`src/adapters/`)
   - Repositories: InMemory (y futuro SQLite)
   - Web: Controllers FastAPI, Schemas Pydantic

4. **Infrastructure** (`src/infrastructure/`)
   - External: Fake services (Payment, Shipping, Tax)
   - DB: Modelos SQLite (pendiente)

## Tecnologías

### Backend

- **Python 3.11+**
- **FastAPI** - Framework web moderno
- **Pydantic** - Validación de datos
- **SQLAlchemy** - ORM (preparado para SQLite)
- **Pytest** - Testing
- **Black** - Code formatter
- **Ruff** - Linter
- **Mypy** - Type checking

### Frontend

- **Next.js 14** - React framework
- **TypeScript** - Type safety
- **Tailwind CSS** - Utility-first CSS
- **shadcn/ui** - Component library
- **Framer Motion** - Animations
- **TanStack Query** - Data fetching
- **Zod** - Schema validation

## Instalación

### Requisitos

- Python 3.11+
- Node.js 18+
- npm o yarn

### Backend Setup

```bash
cd backend

# Instalar Poetry (gestor de dependencias Python)
curl -sSL https://install.python-poetry.org | python3 -

# Instalar dependencias
poetry install

# Activar entorno virtual
poetry shell

# Ejecutar servidor de desarrollo
python main.py
```

El servidor estará disponible en `http://localhost:8000`

### Frontend Setup

```bash
cd frontend

# Instalar dependencias
npm install

# Ejecutar servidor de desarrollo
npm run dev
```

El frontend estará disponible en `http://localhost:3000`

## Uso

### 1. Iniciar el Backend

```bash
cd backend
poetry shell
python main.py
```

### 2. Seed Data (Opcional)

Cargar productos de ejemplo del catálogo Kressium:

```bash
cd backend
poetry shell
python seed_data.py
```

Esto cargará 15 productos industriales de ejemplo (motores, bombas, válvulas, etc.).

### 3. Explorar la API

Visita `http://localhost:8000/docs` para la documentación interactiva Swagger UI.

### Endpoints Principales

#### Products

- `POST /api/v1/products` - Crear producto
- `GET /api/v1/products` - Listar productos (con filtros)
- `GET /api/v1/products/{id}` - Obtener producto

#### Carts

- `POST /api/v1/carts/customer/{customer_id}` - Crear carrito
- `GET /api/v1/carts/{cart_id}` - Obtener carrito
- `POST /api/v1/carts/{cart_id}/items` - Agregar al carrito
- `DELETE /api/v1/carts/{cart_id}/items/{product_id}` - Remover del carrito

#### Orders

- `POST /api/v1/carts/{cart_id}/checkout` - Checkout (crear orden)
- `POST /api/v1/orders/{order_id}/pay` - Pagar orden
- `POST /api/v1/orders/{order_id}/cancel` - Cancelar orden
- `POST /api/v1/orders/{order_id}/ship` - Enviar orden
- `GET /api/v1/orders/{order_id}` - Obtener orden
- `GET /api/v1/customers/{customer_id}/orders` - Listar órdenes de cliente

## Estructura del Proyecto

```
kressium-commerce-lite/
├── backend/
│   ├── src/
│   │   ├── domain/              # Capa de dominio
│   │   │   ├── entities/        # Entidades de negocio
│   │   │   ├── value_objects/   # Value objects
│   │   │   ├── events/          # Eventos de dominio
│   │   │   └── exceptions.py    # Excepciones del dominio
│   │   ├── application/         # Capa de aplicación
│   │   │   ├── use_cases/       # Casos de uso
│   │   │   ├── ports/           # Interfaces (repositorios, servicios)
│   │   │   └── dto/             # Data Transfer Objects
│   │   ├── adapters/            # Adaptadores
│   │   │   ├── repositories/    # Implementaciones de repos
│   │   │   └── web/             # Controllers FastAPI
│   │   └── infrastructure/      # Infraestructura
│   │       ├── db/              # Database models
│   │       └── external/        # Servicios externos fake
│   ├── tests/                   # Tests
│   ├── main.py                  # Entry point
│   ├── seed_data.py             # Script de seed data
│   └── pyproject.toml           # Dependencias
└── frontend/
    ├── app/                     # Next.js App Router
    │   ├── store/              # Storefront pages
    │   ├── cart/               # Cart pages
    │   ├── checkout/           # Checkout pages
    │   └── orders/             # Orders pages
    ├── components/             # React components
    │   ├── ui/                 # UI components (shadcn)
    │   ├── layout/             # Layout components
    │   └── store/              # Store-specific components
    ├── lib/                    # Utilities
    └── package.json            # Dependencias
```

## API Documentation

### Ejemplo de Flujo Completo

```bash
# 1. Crear un producto
curl -X POST http://localhost:8000/api/v1/products \
  -H "Content-Type: application/json" \
  -d '{
    "sku": "TEST-001",
    "name": "Producto de Prueba",
    "price": 100.00,
    "currency": "USD",
    "stock": 10,
    "description": "Un producto de prueba",
    "category": "Test"
  }'

# 2. Crear carrito para cliente
curl -X POST http://localhost:8000/api/v1/carts/customer/customer-123

# 3. Agregar producto al carrito
curl -X POST http://localhost:8000/api/v1/carts/{cart_id}/items \
  -H "Content-Type: application/json" \
  -d '{
    "product_id": "{product_id}",
    "quantity": 2
  }'

# 4. Checkout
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

# 5. Pagar orden
curl -X POST http://localhost:8000/api/v1/orders/{order_id}/pay \
  -H "Content-Type: application/json" \
  -d '{
    "payment_method_token": "valid_token"
  }'
```

### Fake Services

#### Payment Gateway
- Token `"declined"` → Pago rechazado
- Montos terminados en `.99` → Pago rechazado
- Otros → Pago aprobado

#### Tax Service
- Mexico (MX): 16% IVA
- US: 8%
- Canada (CA): 13%
- Default: 10%

#### Shipping Service
- `standard`: $5/kg, 5-7 días
- `express`: $10/kg, 2-3 días
- `overnight`: $20/kg, 1 día
- Internacional: +50% costo, +3 días

## Testing

```bash
cd backend
poetry shell

# Ejecutar todos los tests
pytest

# Con cobertura
pytest --cov=src --cov-report=html

# Tests específicos
pytest tests/unit/
pytest tests/integration/
```

## Roadmap

### Fase 1 (MVP)

- Domain layer completo
- Application layer (use cases)
- InMemory repositories
- Fake external services
- API REST básica
- Seed data
- Frontend básico (pendiente)
- Tests unitarios (pendiente)

### Fase 2 (Próximas mejoras)

- SQLite persistencia
- Auth (JWT) + roles
- Reservas de stock (hold at checkout)
- Admin panel
- Event-driven (outbox pattern)
- Promotions/coupons
- Multi-currency
- Tests e2e
- Docker Compose completo

### Fase 3 (Producción)

- PostgreSQL
- Integración real de pagos (Stripe)
- Integración real de envíos
- Multi-warehouse
- Analytics & reporting
- CI/CD pipeline
- Kubernetes deployment

## Decisiones Arquitectónicas (ADRs)

### ADR-001: Arquitectura Hexagonal

**Decisión**: Usar arquitectura hexagonal/clean architecture.

**Contexto**: Necesitamos un código mantenible, testeable y que pueda evolucionar sin dependencias a frameworks.

**Consecuencias**:
- Dominio independiente y testeable
- Fácil cambio de infraestructura
- Clara separación de responsabilidades
- Más código boilerplate inicial

### ADR-002: Stock Strategy

**Decisión**: Decrementar stock al pagar (no al checkout).

**Contexto**: Simplificar MVP evitando reservas temporales.

**Consecuencias**:
- Implementación más simple
- No necesita background jobs para liberar reservas
- Posibles race conditions (mitigado con validación en checkout)

### ADR-003: In-Memory First

**Decisión**: Empezar con repositorios in-memory antes de SQLite.

**Contexto**: Desarrollo rápido y tests sencillos.

**Consecuencias**:
- Tests ultra rápidos
- No necesita setup de BD
- Fácil agregar SQLite después (misma interfaz)
- Datos no persisten entre ejecuciones

## Contribuciones

Este es un proyecto de demostración. Si quieres contribuir:

1. Fork el proyecto
2. Crea una rama feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## Autor

**Kressium Team**
