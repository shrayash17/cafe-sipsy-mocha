// menu.js
import { qs } from "./utils.js";

export const menuItems = [
  { id: 1, name: "Paneer Butter Masala", price: 150 },
  { id: 2, name: "Butter Naan", price: 30 },
  { id: 3, name: "Veg Biryani", price: 180 }
];

export function renderMenu() {
  const menuDiv = qs("menu");

  menuItems.forEach((item) => {
    const div = document.createElement("div");
    div.className = "menu-item";

    div.innerHTML = `
      <span>${item.name} – ₹${item.price}</span>
      <input type="number" min="0" value="0" id="qty-${item.id}">
    `;

    menuDiv.appendChild(div);
  });
}
