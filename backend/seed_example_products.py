"""Seed 15 example products with images and descriptions into SQLite."""

import asyncio
from decimal import Decimal

from src.adapters.repositories import SqlAlchemyProductRepository
from src.application.use_cases.product_use_cases import CreateProduct
from src.infrastructure.db import engine, Base
from sqlalchemy import create_engine

# 15 Example products with descriptions and images
EXAMPLE_PRODUCTS = [
    {
        "sku": "TECH-LAPTOP-001",
        "name": "MacBook Pro 14\" M3 Pro",
        "price": Decimal("1999.99"),
        "currency": "USD",
        "stock": 12,
        "description": "Powerful laptop with M3 Pro chip, 8-core CPU, 16GB unified memory, 512GB SSD storage. Perfect for professionals.",
        "weight": 3.5,
        "category": "Laptops",
        "image_url": "https://images.unsplash.com/photo-1517694712202-14dd9538aa97?w=500&q=80",
    },
    {
        "sku": "TECH-PHONE-001",
        "name": "iPhone 15 Pro Max",
        "price": Decimal("1199.99"),
        "currency": "USD",
        "stock": 25,
        "description": "Latest iPhone with A17 Pro chip, 6.7\" Super Retina XDR display, advanced camera system with 48MP main camera.",
        "weight": 0.22,
        "category": "Smartphones",
        "image_url": "https://images.unsplash.com/photo-1592286927505-1def25115558?w=500&q=80",
    },
    {
        "sku": "TECH-TABLET-001",
        "name": "iPad Pro 12.9\" M2",
        "price": Decimal("1099.99"),
        "currency": "USD",
        "stock": 18,
        "description": "Premium tablet with M2 chip, ProMotion 120Hz display, supports Apple Pencil Pro. Ideal for creative work.",
        "weight": 0.68,
        "category": "Tablets",
        "image_url": "https://images.unsplash.com/photo-1561070791-2526d30994b5?w=500&q=80",
    },
    {
        "sku": "AUDIO-HEADPHONES-001",
        "name": "Sony WH-1000XM5 Headphones",
        "price": Decimal("399.99"),
        "currency": "USD",
        "stock": 30,
        "description": "Premium noise-cancelling headphones with 30-hour battery life, premium sound quality, and comfortable fit.",
        "weight": 0.25,
        "category": "Audio",
        "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&q=80",
    },
    {
        "sku": "AUDIO-SPEAKER-001",
        "name": "JBL Flip 6 Portable Speaker",
        "price": Decimal("129.99"),
        "currency": "USD",
        "stock": 45,
        "description": "Waterproof portable Bluetooth speaker with powerful sound, 12-hour battery life, and rugged design.",
        "weight": 0.285,
        "category": "Audio",
        "image_url": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=500&q=80",
    },
    {
        "sku": "CAM-DSLR-001",
        "name": "Canon EOS R5 Mirrorless Camera",
        "price": Decimal("3499.99"),
        "currency": "USD",
        "stock": 8,
        "description": "Professional mirrorless camera with 45MP sensor, 8K video recording, and advanced autofocus system.",
        "weight": 0.738,
        "category": "Cameras",
        "image_url": "https://images.unsplash.com/photo-1611532736579-6b16e2b50449?w=500&q=80",
    },
    {
        "sku": "STORAGE-SSD-001",
        "name": "Samsung 990 Pro SSD 4TB",
        "price": Decimal("449.99"),
        "currency": "USD",
        "stock": 35,
        "description": "High-speed NVMe SSD with 7400MB/s read speed, PCIe 4.0 technology, perfect for gaming and content creation.",
        "weight": 0.07,
        "category": "Storage",
        "image_url": "https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?w=500&q=80",
    },
    {
        "sku": "MONITOR-4K-001",
        "name": "LG UltraWide 34\" 4K Monitor",
        "price": Decimal("799.99"),
        "currency": "USD",
        "stock": 14,
        "description": "Ultra-wide 34-inch 4K IPS display with 144Hz refresh rate, USB-C connectivity, and height-adjustable stand.",
        "weight": 7.2,
        "category": "Monitors",
        "image_url": "https://images.unsplash.com/photo-1592286927505-1def25115558?w=500&q=80",
    },
    {
        "sku": "KEYBOARD-MECH-001",
        "name": "Corsair K95 Platinum Mechanical Keyboard",
        "price": Decimal("199.99"),
        "currency": "USD",
        "stock": 22,
        "description": "Premium mechanical keyboard with Cherry MX switches, per-key RGB lighting, and aluminum frame.",
        "weight": 1.05,
        "category": "Peripherals",
        "image_url": "https://images.unsplash.com/photo-1587829191301-4e5e93a9c1e7?w=500&q=80",
    },
    {
        "sku": "MOUSE-GAMING-001",
        "name": "Logitech G Pro X Superlight Mouse",
        "price": Decimal("149.99"),
        "currency": "USD",
        "stock": 40,
        "description": "Ultra-lightweight gaming mouse with sub-1ms wireless, 32000 DPI sensor, and 70-hour battery life.",
        "weight": 0.063,
        "category": "Peripherals",
        "image_url": "https://images.unsplash.com/photo-1527814050087-3793815479db?w=500&q=80",
    },
    {
        "sku": "ROUTER-WIFI6-001",
        "name": "ASUS ROG Rapture GT-AXE16000 Router",
        "price": Decimal("499.99"),
        "currency": "USD",
        "stock": 10,
        "description": "WiFi 6E tri-band router with 16Gbps total speed, supports latest gaming and streaming devices.",
        "weight": 0.8,
        "category": "Networking",
        "image_url": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=500&q=80",
    },
    {
        "sku": "MONITOR-GAMING-001",
        "name": "ASUS ProArt PA278QV Professional Monitor",
        "price": Decimal("599.99"),
        "currency": "USD",
        "stock": 16,
        "description": "27-inch color-accurate monitor with 100% Rec.709, perfect for photo and video editing professionals.",
        "weight": 5.8,
        "category": "Monitors",
        "image_url": "https://images.unsplash.com/photo-1609034227505-5876f6aa4e90?w=500&q=80",
    },
    {
        "sku": "WEBCAM-4K-001",
        "name": "Logitech Brio 4K Webcam",
        "price": Decimal("199.99"),
        "currency": "USD",
        "stock": 28,
        "description": "Ultra HD 4K webcam with auto-focus, RightLight 3 technology, and built-in noise-cancelling microphone.",
        "weight": 0.18,
        "category": "Peripherals",
        "image_url": "https://images.unsplash.com/photo-1565043666747-69f6646db940?w=500&q=80",
    },
    {
        "sku": "DESK-LAMP-001",
        "name": "BenQ ScreenBar Pro Monitor Light",
        "price": Decimal("109.99"),
        "currency": "USD",
        "stock": 50,
        "description": "Auto-dimming monitor light bar with ambient light sensor, USB-C power, reduces eye strain.",
        "weight": 0.45,
        "category": "Accessories",
        "image_url": "https://images.unsplash.com/photo-1565636192335-14c46fa2933b?w=500&q=80",
    },
    {
        "sku": "STAND-LAPTOP-001",
        "name": "Rain Design mStand Laptop Stand",
        "price": Decimal("49.99"),
        "currency": "USD",
        "stock": 60,
        "description": "Aluminum laptop stand for better ergonomics, compatible with laptops up to 17 inches.",
        "weight": 0.9,
        "category": "Accessories",
        "image_url": "https://images.unsplash.com/photo-1550355291-bbee04a92027?w=500&q=80",
    },
    {
        "sku": "DOCK-USB-001",
        "name": "Caldigit TS4 Thunderbolt 4 Dock",
        "price": Decimal("349.99"),
        "currency": "USD",
        "stock": 19,
        "description": "Ultimate docking station with 15 ports, 96W charging, supports dual 6K or single 8K displays.",
        "weight": 0.81,
        "category": "Docks",
        "image_url": "https://images.unsplash.com/photo-1587829191301-4e5e93a9c1e7?w=500&q=80",
    },
]


async def seed_example_products() -> None:
    """Seed 15 example products into SQLite."""
    print("🌱 Seeding 15 example products into SQLite...")

    # Ensure database tables exist (sync)
    try:
        sync_url = "sqlite:///./kressium.sqlite3"
        sync_engine = create_engine(sync_url)
        Base.metadata.create_all(bind=sync_engine)
        print("✅ Database tables ensured")
    except Exception as e:
        print("⚠️ Could not ensure database tables:", e)
        return

    product_repo = SqlAlchemyProductRepository()
    create_product_use_case = CreateProduct(product_repo)

    created_count = 0
    for product_data in EXAMPLE_PRODUCTS:
        try:
            product_dto = await create_product_use_case.execute(**product_data)
            print(f"✅ Created: {product_dto.sku} - {product_dto.name}")
            created_count += 1
        except Exception as e:
            print(f"❌ Error creating {product_data['sku']}: {e}")

    print(f"\n✨ Successfully seeded {created_count}/{len(EXAMPLE_PRODUCTS)} example products!")
    print("\n📦 Product Categories:")
    categories = set(p["category"] for p in EXAMPLE_PRODUCTS)
    for category in sorted(categories):
        count = sum(1 for p in EXAMPLE_PRODUCTS if p["category"] == category)
        print(f"  - {category}: {count} products")


if __name__ == "__main__":
    asyncio.run(seed_example_products())
