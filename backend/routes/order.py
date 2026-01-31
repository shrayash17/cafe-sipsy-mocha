from flask import Blueprint, request, jsonify
from services.whatsapp_service import send_whatsapp_message
import json
import os

from utils.formatter import format_order_message

order_bp = Blueprint("order", __name__)

MENU_PATH = os.path.join("data", "menu.json")


@order_bp.route("/place-order", methods=["POST"])
def place_order():
    data = request.get_json()

    # Basic validation
    if not data or "table" not in data or "items" not in data:
        return jsonify({"error": "Invalid request data"}), 400

    table = data["table"]
    items = data["items"]

    if not items:
        return jsonify({"error": "No items selected"}), 400

    # Load menu
    with open(MENU_PATH, "r") as f:
        menu = json.load(f)

    menu_dict = {item["id"]: item for item in menu}

    order_items = []
    for item in items:
        item_id = item.get("id")
        qty = item.get("qty")

        if item_id not in menu_dict or qty <= 0:
            continue

        menu_item = menu_dict[item_id]
        order_items.append({
            "name": menu_item["name"],
            "price": menu_item["price"],
            "qty": qty
        })

    if not order_items:
        return jsonify({"error": "Invalid items"}), 400

    # Format message (for WhatsApp later)
    message = format_order_message(table, order_items)

    try:
        message_sid = send_whatsapp_message(message)
        print(f"WhatsApp message sent. SID: {message_sid}")
    except Exception as e:
        print("❌ WHATSAPP ERROR:")
        print(e)
        return jsonify({
        "error": "Failed to send WhatsApp message",
        "details": str(e)
    }), 500


    

    return jsonify({
        "success": True,
        "message": "Order received successfully"
    })
