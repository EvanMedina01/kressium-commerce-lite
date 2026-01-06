"""Seed data script for Kressium products."""

import asyncio
from decimal import Decimal

from src.adapters.repositories import SqlAlchemyProductRepository
from src.application.use_cases.product_use_cases import CreateProduct
from src.infrastructure.db import engine, Base

# Kressium catalog - Import/intermediación products
KRESSIUM_PRODUCTS = [
    {
        "sku": "KRS-IND-001",
        "name": "Motor Eléctrico Industrial 5HP",
        "price": Decimal("2450.00"),
        "currency": "USD",
        "stock": 15,
        "description": "Motor eléctrico industrial trifásico, 5HP, 220/440V, 60Hz. Ideal para maquinaria pesada.",
        "weight": 45.5,
        "category": "Motores Eléctricos",
        "image_url": "https://images.unsplash.com/photo-1581092918056-0c4c3acd3789?w=800&q=80",
    },
    {
        "sku": "KRS-IND-002",
        "name": "Bomba Centrífuga 10HP",
        "price": Decimal("3200.00"),
        "currency": "USD",
        "stock": 8,
        "description": "Bomba centrífuga industrial para líquidos, 10HP, caudal 150 GPM, hierro fundido.",
        "weight": 85.0,
        "category": "Bombas Industriales",
        "image_url": "https://images.unsplash.com/photo-1581092162384-8987c1d64718?w=800&q=80",
    },
    {
        "sku": "KRS-VAL-003",
        "name": "Válvula de Bola 2\" Acero Inoxidable",
        "price": Decimal("185.00"),
        "currency": "USD",
        "stock": 50,
        "description": "Válvula de bola 2 pulgadas, acero inoxidable 316, presión 1000 PSI.",
        "weight": 2.8,
        "category": "Válvulas",
        "image_url": "https://images.unsplash.com/photo-1565891741441-64926e441838?w=800&q=80",
    },
    {
        "sku": "KRS-ROD-004",
        "name": "Rodamiento SKF 6205-2RS",
        "price": Decimal("28.50"),
        "currency": "USD",
        "stock": 200,
        "description": "Rodamiento rígido de bolas SKF 6205-2RS, sellado doble, uso industrial.",
        "weight": 0.12,
        "category": "Rodamientos",
        "image_url": "https://images.unsplash.com/photo-1565530953273-df0a8f33d3cb?w=800&q=80",
    },
    {
        "sku": "KRS-SEN-005",
        "name": "Sensor de Temperatura PT100",
        "price": Decimal("95.00"),
        "currency": "USD",
        "stock": 35,
        "description": "Sensor de temperatura RTD PT100, rango -50 a 400°C, conexión 1/2\" NPT.",
        "weight": 0.3,
        "category": "Sensores",
        "image_url": "https://images.unsplash.com/photo-1581092160562-40aa08e78837?w=800&q=80",
    },
    {
        "sku": "KRS-PLC-006",
        "name": "PLC Siemens S7-1200",
        "price": Decimal("1850.00"),
        "currency": "USD",
        "stock": 12,
        "description": "Controlador lógico programable Siemens S7-1200, 14 entradas/10 salidas digitales.",
        "weight": 1.2,
        "category": "Automatización",
        "image_url": "https://images.unsplash.com/photo-1581092921461-eab62e97a780?w=800&q=80",
    },
    {
        "sku": "KRS-CAB-007",
        "name": "Cable de Control 18 AWG (100m)",
        "price": Decimal("145.00"),
        "currency": "USD",
        "stock": 40,
        "description": "Cable de control multiconductor 18 AWG, 10 conductores, PVC, rollo 100 metros.",
        "weight": 12.5,
        "category": "Cables",
        "image_url": "https://images.unsplash.com/photo-1473341304170-971dccb5ac1e?w=800&q=80",
    },
    {
        "sku": "KRS-FIL-008",
        "name": "Filtro de Aire Industrial",
        "price": Decimal("78.00"),
        "currency": "USD",
        "stock": 60,
        "description": "Filtro de aire para compresores industriales, eficiencia 99.5%, 1\" NPT.",
        "weight": 1.5,
        "category": "Filtración",
        "image_url": "https://images.unsplash.com/photo-1581092583537-20d51b4b4f1b?w=800&q=80",
    },
    {
        "sku": "KRS-MAN-009",
        "name": "Manómetro Digital 0-200 PSI",
        "price": Decimal("165.00"),
        "currency": "USD",
        "stock": 25,
        "description": "Manómetro digital con pantalla LCD, rango 0-200 PSI, precisión ±0.5%.",
        "weight": 0.45,
        "category": "Instrumentación",
        "image_url": "https://images.unsplash.com/photo-1581092795360-fd1ca04f0952?w=800&q=80",
    },
    {
        "sku": "KRS-TRA-010",
        "name": "Transformador 220V a 110V 5KVA",
        "price": Decimal("580.00"),
        "currency": "USD",
        "stock": 18,
        "description": "Transformador reductor 220V a 110V, potencia 5KVA, encapsulado en resina.",
        "weight": 32.0,
        "category": "Transformadores",
        "image_url": "https://images.unsplash.com/photo-1473341304170-971dccb5ac1e?w=800&q=80",
    },
    {
        "sku": "KRS-ACO-011",
        "name": "Acoplamiento Flexible 1\" Lovejoy",
        "price": Decimal("125.00"),
        "currency": "USD",
        "stock": 30,
        "description": "Acoplamiento flexible tipo jaw, 1 pulgada, Lovejoy, para transmisión de potencia.",
        "weight": 1.8,
        "category": "Transmisión",
        "image_url": "https://images.unsplash.com/photo-1565891741441-64926e441838?w=800&q=80",
    },
    {
        "sku": "KRS-GRE-012",
        "name": "Grasa Industrial Mobil XHP 222 (20kg)",
        "price": Decimal("195.00"),
        "currency": "USD",
        "stock": 45,
        "description": "Grasa industrial de litio Mobil XHP 222, uso general, cubeta 20kg.",
        "weight": 20.0,
        "category": "Lubricantes",
        "image_url": "https://images.unsplash.com/photo-1581092921461-eab62e97a780?w=800&q=80",
    },
    {
        "sku": "KRS-VFD-013",
        "name": "Variador de Frecuencia 3HP",
        "price": Decimal("725.00"),
        "currency": "USD",
        "stock": 10,
        "description": "Variador de frecuencia (VFD) 3HP, entrada 220V trifásica, control vectorial.",
        "weight": 4.5,
        "category": "Automatización",
        "image_url": "https://images.unsplash.com/photo-1581092918056-0c4c3acd3789?w=800&q=80",
    },
    {
        "sku": "KRS-SEL-014",
        "name": "Sello Mecánico para Bomba 1.5\"",
        "price": Decimal("145.00"),
        "currency": "USD",
        "stock": 22,
        "description": "Sello mecánico para bomba centrífuga, 1.5 pulgadas, carburo de silicio.",
        "weight": 0.6,
        "category": "Refacciones",
        "image_url": "https://images.unsplash.com/photo-1565530953273-df0a8f33d3cb?w=800&q=80",
    },
    {
        "sku": "KRS-CHA-015",
        "name": "Chaqueta de Enfriamiento Industrial",
        "price": Decimal("890.00"),
        "currency": "USD",
        "stock": 6,
        "description": "Chaqueta de enfriamiento para tanques, acero inoxidable 304, 100 litros.",
        "weight": 28.0,
        "category": "Intercambiadores",
        "image_url": "https://images.unsplash.com/photo-1581092162384-8987c1d64718?w=800&q=80",
    },
]


async def seed_products() -> None:
    """Seed products into SQLite via SqlAlchemyProductRepository.

    This will ensure tables exist before running the seeding logic so the
    script can be executed standalone.
    """
    print("🌱 Seeding Kressium product catalog into SQLite...")

    # Ensure database tables exist (use a synchronous engine for the one-off create_all
    # to avoid asyncio.run conflicts when this script is executed standalone).
    try:
        from sqlalchemy import create_engine

        sync_url = "sqlite:///./kressium.sqlite3"
        sync_engine = create_engine(sync_url)
        Base.metadata.create_all(bind=sync_engine)
        print("✅ Database tables ensured (sync create_engine)")
    except Exception as e:
        print("⚠️  Could not ensure database tables (sync):", e)

    product_repo = SqlAlchemyProductRepository()
    create_product_use_case = CreateProduct(product_repo)

    for product_data in KRESSIUM_PRODUCTS:
        try:
            product_dto = await create_product_use_case.execute(**product_data)
            print(f"✅ Created: {product_dto.sku} - {product_dto.name}")
        except Exception as e:
            print(f"❌ Error creating {product_data['sku']}: {e}")

    print(f"\n✨ Seeded {len(KRESSIUM_PRODUCTS)} products successfully!")
    print("\n📦 Product Categories:")
    categories = set(p["category"] for p in KRESSIUM_PRODUCTS)
    for category in sorted(categories):
        count = sum(1 for p in KRESSIUM_PRODUCTS if p["category"] == category)
        print(f"  - {category}: {count} products")


if __name__ == "__main__":
    asyncio.run(seed_products())
