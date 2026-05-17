"""
Luxury Watches API — Backend Flask
Servicio telemático para catálogo de relojes de alta gama
"""

from flask import Flask, jsonify, request
from datetime import datetime
import os, socket

app = Flask(__name__)

# ─── Catálogo de relojes de lujo ─────────────────────────────────────────────
watches = [
    {
        "id": 1,
        "brand": "Audemars Piguet",
        "model": "Royal Oak Selfwinding",
        "reference": "15510ST.OO.1320ST.06",
        "price": 22900,
        "currency": "USD",
        "movement": "Calibre 4302",
        "case_material": "Acero inoxidable",
        "dial_color": "Azul",
        "water_resistance": "50m",
        "power_reserve": "70h",
        "year": 2021,
        "limited": False,
        "in_stock": True,
        "image_url": "https://images.unsplash.com/photo-1523170335258-f5ed11844a49?w=600&q=80",
        "description": "El ícono absoluto del acero de lujo. Diseñado por Gérald Genta en 1972, el Royal Oak redefinió la relojería de alta gama con su bisel octagonal y correa integrada."
    },
    {
        "id": 2,
        "brand": "Rolex",
        "model": "Daytona",
        "reference": "116500LN",
        "price": 14550,
        "currency": "USD",
        "movement": "Calibre 4130",
        "case_material": "Oystersteel",
        "dial_color": "Negro",
        "water_resistance": "100m",
        "power_reserve": "72h",
        "year": 2023,
        "limited": False,
        "in_stock": False,
        "image_url": "https://images.unsplash.com/photo-1547996160-81dfa63595aa?w=600&q=80",
        "description": "El cronógrafo más deseable del mundo. La Daytona, inspirada en los circuitos de carreras, combina precisión extrema con una elegancia atemporal reconocida en todo el planeta."
    },
    {
        "id": 3,
        "brand": "Patek Philippe",
        "model": "Nautilus",
        "reference": "5711/1A-010",
        "price": 34835,
        "currency": "USD",
        "movement": "Calibre 26-330 S C",
        "case_material": "Acero inoxidable",
        "dial_color": "Azul oliva",
        "water_resistance": "120m",
        "power_reserve": "45h",
        "year": 2021,
        "limited": True,
        "in_stock": False,
        "image_url": "https://images.unsplash.com/photo-1639037001340-2d0f12e8ef47?w=600&q=80",
        "description": "La última referencia 5711 antes de su discontinuación. Considerada por muchos el reloj deportivo de acero más codiciado jamás fabricado. Una pieza de historia."
    },
    {
        "id": 4,
        "brand": "Vacheron Constantin",
        "model": "Overseas Chronograph",
        "reference": "5500V/110A-B148",
        "price": 31800,
        "currency": "USD",
        "movement": "Calibre 5200",
        "case_material": "Acero inoxidable",
        "dial_color": "Azul",
        "water_resistance": "150m",
        "power_reserve": "52h",
        "year": 2022,
        "limited": False,
        "in_stock": True,
        "image_url": "https://images.unsplash.com/photo-1434056886845-dac89ffe9b56?w=600&q=80",
        "description": "De la manufactura más antigua en producción continua desde 1755. El Overseas encarna la sofisticación suiza con su sistema de intercambio de brazaletes y acabados excepcionales."
    },
    {
        "id": 5,
        "brand": "Richard Mille",
        "model": "RM 011 Felipe Massa",
        "reference": "RM 011-03",
        "price": 195000,
        "currency": "USD",
        "movement": "Calibre RMAC2",
        "case_material": "Carbono NTPT",
        "dial_color": "Esqueleto",
        "water_resistance": "50m",
        "power_reserve": "55h",
        "year": 2023,
        "limited": True,
        "in_stock": True,
        "image_url": "https://images.unsplash.com/photo-1612817288484-6f916006741a?w=600&q=80",
        "description": "Ingeniería de Fórmula 1 en tu muñeca. Richard Mille revolucionó la relojería con materiales aeroespaciales y tolerancias de manufactura sin precedente en la industria."
    },
    {
        "id": 6,
        "brand": "A. Lange & Söhne",
        "model": "Lange 1",
        "reference": "191.032",
        "price": 33500,
        "currency": "USD",
        "movement": "Calibre L121.1",
        "case_material": "Oro rosa",
        "dial_color": "Argenté",
        "water_resistance": "30m",
        "power_reserve": "72h",
        "year": 2023,
        "limited": False,
        "in_stock": True,
        "image_url": "https://images.unsplash.com/photo-1516574187841-cb9cc2ca948b?w=600&q=80",
        "description": "La joya de la relojería alemana. El Lange 1 introdujo la pantalla de fecha grande outsize en 1994 y redefinió el estándar de la manufactura artesanal de alta precisión."
    }
]

next_id = 7

# ─── Health Check ─────────────────────────────────────────────────────────────
@app.route('/api/health')
def health():
    return jsonify({
        "status": "healthy",
        "service": "Luxury Watches API",
        "timestamp": datetime.utcnow().isoformat(),
        "hostname": socket.gethostname(),
        "version": "2.0.0"
    }), 200


# ─── Info del sistema ─────────────────────────────────────────────────────────
@app.route('/api/info')
def info():
    return jsonify({
        "service": "Luxury Watches",
        "version": "2.0.0",
        "total_watches": len(watches),
        "brands": list(set(w["brand"] for w in watches)),
        "environment": os.getenv("ENVIRONMENT", "production")
    })


# ─── Listar todos los relojes ─────────────────────────────────────────────────
@app.route('/api/watches', methods=['GET'])
def get_watches():
    brand = request.args.get('brand')
    in_stock = request.args.get('in_stock')
    limited = request.args.get('limited')

    result = watches[:]

    if brand:
        result = [w for w in result if brand.lower() in w['brand'].lower()]
    if in_stock is not None:
        result = [w for w in result if w['in_stock'] == (in_stock == 'true')]
    if limited is not None:
        result = [w for w in result if w['limited'] == (limited == 'true')]

    return jsonify({
        "total": len(result),
        "watches": result
    })


# ─── Obtener un reloj por ID ──────────────────────────────────────────────────
@app.route('/api/watches/<int:watch_id>', methods=['GET'])
def get_watch(watch_id):
    watch = next((w for w in watches if w['id'] == watch_id), None)
    if not watch:
        return jsonify({"error": "Reloj no encontrado"}), 404
    return jsonify(watch)


# ─── Crear nuevo reloj ────────────────────────────────────────────────────────
@app.route('/api/watches', methods=['POST'])
def create_watch():
    global next_id
    data = request.get_json()
    if not data or not data.get('brand') or not data.get('model'):
        return jsonify({"error": "brand y model son requeridos"}), 400
    watch = {
        "id": next_id,
        "brand": data['brand'],
        "model": data['model'],
        "reference": data.get('reference', 'N/A'),
        "price": data.get('price', 0),
        "currency": "USD",
        "movement": data.get('movement', 'N/A'),
        "case_material": data.get('case_material', 'N/A'),
        "dial_color": data.get('dial_color', 'N/A'),
        "water_resistance": data.get('water_resistance', 'N/A'),
        "power_reserve": data.get('power_reserve', 'N/A'),
        "year": data.get('year', datetime.utcnow().year),
        "limited": data.get('limited', False),
        "in_stock": data.get('in_stock', True),
        "image_url": data.get('image_url', ''),
        "description": data.get('description', '')
    }
    watches.append(watch)
    next_id += 1
    return jsonify(watch), 201


# ─── Actualizar reloj ─────────────────────────────────────────────────────────
@app.route('/api/watches/<int:watch_id>', methods=['PUT'])
def update_watch(watch_id):
    watch = next((w for w in watches if w['id'] == watch_id), None)
    if not watch:
        return jsonify({"error": "Reloj no encontrado"}), 404
    data = request.get_json()
    for key in ['brand', 'model', 'price', 'in_stock', 'limited', 'description']:
        if key in data:
            watch[key] = data[key]
    return jsonify(watch)


# ─── Eliminar reloj ───────────────────────────────────────────────────────────
@app.route('/api/watches/<int:watch_id>', methods=['DELETE'])
def delete_watch(watch_id):
    global watches
    original = len(watches)
    watches = [w for w in watches if w['id'] != watch_id]
    if len(watches) == original:
        return jsonify({"error": "Reloj no encontrado"}), 404
    return jsonify({"message": f"Reloj {watch_id} eliminado"}), 200


# ─── Marcas disponibles ───────────────────────────────────────────────────────
@app.route('/api/brands', methods=['GET'])
def get_brands():
    brands = list(set(w['brand'] for w in watches))
    return jsonify({"brands": sorted(brands)})


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
