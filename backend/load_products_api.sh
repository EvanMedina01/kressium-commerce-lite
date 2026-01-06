#!/bin/bash

# Script to load Kressium products via API

echo "Loading Kressium products via API..."

# Product 1
curl -X POST http://localhost:8000/api/v1/products -H "Content-Type: application/json" -d '{
  "sku": "KRS-IND-002", "name": "Bomba Centrífuga 10HP", "price": 3200.00, "currency": "USD", "stock": 8,
  "description": "Bomba centrífuga industrial para líquidos, 10HP, caudal 150 GPM, hierro fundido.", "weight": 85.0, "category": "Bombas Industriales"
}' > /dev/null 2>&1

# Product 2
curl -X POST http://localhost:8000/api/v1/products -H "Content-Type: application/json" -d '{
  "sku": "KRS-VAL-003", "name": "Válvula de Bola 2\" Acero Inoxidable", "price": 185.00, "currency": "USD", "stock": 50,
  "description": "Válvula de bola 2 pulgadas, acero inoxidable 316, presión 1000 PSI.", "weight": 2.8, "category": "Válvulas"
}' > /dev/null 2>&1

# Product 3
curl -X POST http://localhost:8000/api/v1/products -H "Content-Type: application/json" -d '{
  "sku": "KRS-ROD-004", "name": "Rodamiento SKF 6205-2RS", "price": 28.50, "currency": "USD", "stock": 200,
  "description": "Rodamiento rígido de bolas SKF 6205-2RS, sellado doble, uso industrial.", "weight": 0.12, "category": "Rodamientos"
}' > /dev/null 2>&1

# Product 4
curl -X POST http://localhost:8000/api/v1/products -H "Content-Type: application/json" -d '{
  "sku": "KRS-SEN-005", "name": "Sensor de Temperatura PT100", "price": 95.00, "currency": "USD", "stock": 35,
  "description": "Sensor de temperatura RTD PT100, rango -50 a 400°C, conexión 1/2\" NPT.", "weight": 0.3, "category": "Sensores"
}' > /dev/null 2>&1

# Product 5
curl -X POST http://localhost:8000/api/v1/products -H "Content-Type: application/json" -d '{
  "sku": "KRS-PLC-006", "name": "PLC Siemens S7-1200", "price": 1850.00, "currency": "USD", "stock": 12,
  "description": "Controlador lógico programable Siemens S7-1200, 14 entradas/10 salidas digitales.", "weight": 1.2, "category": "Automatización"
}' > /dev/null 2>&1

# Product 6
curl -X POST http://localhost:8000/api/v1/products -H "Content-Type: application/json" -d '{
  "sku": "KRS-CAB-007", "name": "Cable de Control 18 AWG (100m)", "price": 145.00, "currency": "USD", "stock": 40,
  "description": "Cable de control multiconductor 18 AWG, 10 conductores, PVC, rollo 100 metros.", "weight": 12.5, "category": "Cables"
}' > /dev/null 2>&1

# Product 7
curl -X POST http://localhost:8000/api/v1/products -H "Content-Type: application/json" -d '{
  "sku": "KRS-FIL-008", "name": "Filtro de Aire Industrial", "price": 78.00, "currency": "USD", "stock": 60,
  "description": "Filtro de aire para compresores industriales, eficiencia 99.5%, 1\" NPT.", "weight": 1.5, "category": "Filtración"
}' > /dev/null 2>&1

# Product 8
curl -X POST http://localhost:8000/api/v1/products -H "Content-Type: application/json" -d '{
  "sku": "KRS-MAN-009", "name": "Manómetro Digital 0-200 PSI", "price": 165.00, "currency": "USD", "stock": 25,
  "description": "Manómetro digital con pantalla LCD, rango 0-200 PSI, precisión ±0.5%.", "weight": 0.45, "category": "Instrumentación"
}' > /dev/null 2>&1

# Product 9
curl -X POST http://localhost:8000/api/v1/products -H "Content-Type: application/json" -d '{
  "sku": "KRS-TRA-010", "name": "Transformador 220V a 110V 5KVA", "price": 580.00, "currency": "USD", "stock": 18,
  "description": "Transformador reductor 220V a 110V, potencia 5KVA, encapsulado en resina.", "weight": 32.0, "category": "Transformadores"
}' > /dev/null 2>&1

# Product 10
curl -X POST http://localhost:8000/api/v1/products -H "Content-Type: application/json" -d '{
  "sku": "KRS-ACO-011", "name": "Acoplamiento Flexible 1\" Lovejoy", "price": 125.00, "currency": "USD", "stock": 30,
  "description": "Acoplamiento flexible tipo jaw, 1 pulgada, Lovejoy, para transmisión de potencia.", "weight": 1.8, "category": "Transmisión"
}' > /dev/null 2>&1

# Product 11
curl -X POST http://localhost:8000/api/v1/products -H "Content-Type: application/json" -d '{
  "sku": "KRS-GRE-012", "name": "Grasa Industrial Mobil XHP 222 (20kg)", "price": 195.00, "currency": "USD", "stock": 45,
  "description": "Grasa industrial de litio Mobil XHP 222, uso general, cubeta 20kg.", "weight": 20.0, "category": "Lubricantes"
}' > /dev/null 2>&1

# Product 12
curl -X POST http://localhost:8000/api/v1/products -H "Content-Type: application/json" -d '{
  "sku": "KRS-VFD-013", "name": "Variador de Frecuencia 3HP", "price": 725.00, "currency": "USD", "stock": 10,
  "description": "Variador de frecuencia (VFD) 3HP, entrada 220V trifásica, control vectorial.", "weight": 4.5, "category": "Automatización"
}' > /dev/null 2>&1

# Product 13
curl -X POST http://localhost:8000/api/v1/products -H "Content-Type: application/json" -d '{
  "sku": "KRS-SEL-014", "name": "Sello Mecánico para Bomba 1.5\"", "price": 145.00, "currency": "USD", "stock": 22,
  "description": "Sello mecánico para bomba centrífuga, 1.5 pulgadas, carburo de silicio.", "weight": 0.6, "category": "Refacciones"
}' > /dev/null 2>&1

# Product 14
curl -X POST http://localhost:8000/api/v1/products -H "Content-Type: application/json" -d '{
  "sku": "KRS-CHA-015", "name": "Chaqueta de Enfriamiento Industrial", "price": 890.00, "currency": "USD", "stock": 6,
  "description": "Chaqueta de enfriamiento para tanques, acero inoxidable 304, 100 litros.", "weight": 28.0, "category": "Intercambiadores"
}' > /dev/null 2>&1

echo "All products loaded successfully!"
