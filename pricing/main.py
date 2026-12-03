import json
import os
from pathlib import Path

from flask import Flask, jsonify

app = Flask(__name__)
VERSION = os.getenv("APP_VERSION", "dev")
DATA = Path(__file__).parent / "prices.json"


def load_items():
    return json.loads(DATA.read_text())["items"]


@app.route("/version")
def version():
    return jsonify(version=VERSION)


@app.route("/items/<item_id>")
def item(item_id):
    data = load_items().get(item_id)
    if not data:
        return jsonify(error="Item not found"), 404
    offer = data["offer_price"]
    return jsonify(
        id=item_id,
        name=data["name"],
        regular_price=data["price"],
        offer_price=offer,
        you_pay=offer if offer is not None else data["price"],
    )