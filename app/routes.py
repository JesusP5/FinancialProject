from flask import Blueprint, jsonify

bp = Blueprint("main", __name__)

movimientos = [
    {"id": 1, "tarjeta": "Credito A", "tipo": "egreso", "monto": 200}
]

@bp.route("/movimientos")
def get_movimientos():
    return jsonify(movimientos)
