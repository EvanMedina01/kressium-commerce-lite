"""Populate products via API."""

import requests
from decimal import Decimal
import sys

# Productos de Kressium
PRODUCTS = [
    {
        "sku": "KRS-IND-001",
        "name": "Motor Eléctrico Industrial 5HP",
        "price": "2450.00",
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
        "price": "3200.00",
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
        "price": "185.00",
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
        "price": "28.50",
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
        "price": "95.00",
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
        "price": "1850.00",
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
        "price": "145.00",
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
        "price": "78.00",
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
        "price": "165.00",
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
        "price": "580.00",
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
        "price": "125.00",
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
        "price": "195.00",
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
        "price": "725.00",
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
        "price": "145.00",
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
        "price": "890.00",
        "currency": "USD",
        "stock": 6,
        "description": "Chaqueta de enfriamiento para tanques, acero inoxidable 304, 100 litros.",
        "weight": 28.0,
        "category": "Intercambiadores",
        "image_url": "https://images.unsplash.com/photo-1581092162384-8987c1d64718?w=800&q=80",
    },
]

def populate():
    print("🌱 Populating Kressium products via API...")

    base_url = "http://localhost:8000/api/v1"
    created = 0
    errors = 0

    for product in PRODUCTS:
        try:
            response = requests.post(f"{base_url}/products", json=product)
            if response.status_code == 201:
                print(f"✅ Created: {product['sku']} - {product['name']}")
                created += 1
            elif response.status_code == 409:
                print(f"⚠️  Already exists: {product['sku']}")
            else:
                print(f"❌ Error creating {product['sku']}: {response.status_code} - {response.text}")
                errors += 1
        except Exception as e:
            print(f"❌ Exception creating {product['sku']}: {e}")
            errors += 1

    print(f"\n✨ Created {created} products, {errors} errors")

    # Verificar
    try:
        response = requests.get(f"{base_url}/products")
        total = len(response.json())
        print(f"📦 Total products in database: {total}")
    except Exception as e:
        print(f"⚠️  Could not verify: {e}")

if __name__ == "__main__":
    populate()
