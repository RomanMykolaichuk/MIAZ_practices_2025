async function loadExpenses() {
  const res = await fetch("/api/expenses");
  const data = await res.json();

  const tbody = document.querySelector("#expensesTable tbody");
  tbody.innerHTML = "";

  data.forEach(exp => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${exp.expense_id}</td>
      <td>${exp.category}</td>
      <td>${exp.amount.toFixed(2)}</td>
      <td><button class="delete-btn" data-id="${exp.expense_id}">Видалити</button></td>
    `;
    tbody.appendChild(tr);
  });

  // Додаємо обробники для кнопок видалення
  document.querySelectorAll(".delete-btn").forEach(btn => {
    btn.addEventListener("click", async () => {
      const id = btn.dataset.id;
      await fetch(`/api/expenses/${id}`, { method: "DELETE" });
      loadExpenses();
    });
  });
}

document.getElementById("addForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const form = e.target;
  const category = form.category.value;
  const amount = parseFloat(form.amount.value);

  if (!category || isNaN(amount)) {
    alert("Введіть коректні дані!");
    return;
  }

  await fetch("/api/expenses", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ category, amount })
  });

  form.reset();
  loadExpenses();
});

// Завантажуємо дані при старті
loadExpenses();
