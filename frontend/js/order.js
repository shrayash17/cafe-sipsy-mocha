// order.js
import { API_BASE_URL, qs } from "./utils.js";
import { menuItems } from "./menu.js";

export async function placeOrder() {
  const items = [];

  menuItems.forEach((item) => {
    const qty = parseInt(qs(`qty-${item.id}`).value);
    if (qty > 0) {
      items.push({
        id: item.id,
        qty: qty
      });
    }
  });

  if (items.length === 0) {
    alert("Please select at least one item");
    return;
  }

  const body = {
    table: 5,
    items: items
  };

  try {
    const res = await fetch(`${API_BASE_URL}/api/place-order`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify(body)
    });

    const data = await res.json();

    if (res.ok) {
      alert("✅ Order placed successfully");
    } else {
      alert("❌ " + data.error);
    }

  } catch (err) {
    alert("❌ Backend not reachable");
  }
}
