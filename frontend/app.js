const API_URL = "http://127.0.0.1:8000/api/recipes";

async function fetchRecipes(query = "") {
  const response = await fetch(`${API_URL}${query}`);
  const data = await response.json();
  renderRecipes(data.data);
}

function renderRecipes(recipes) {
  const container = document.getElementById("recipes");
  container.innerHTML = "";

  if (recipes.length === 0) {
    container.innerHTML = "<p class='text-center'>No recipes found.</p>";
    return;
  }

  recipes.forEach(r => {
    const card = document.createElement("div");
    card.className = "col";
    card.innerHTML = `
      <div class="card h-100 shadow-sm">
        <div class="card-body">
          <h5 class="card-title">${r.title}</h5>
          <h6 class="card-subtitle text-muted">${r.cuisine || "Unknown Cuisine"}</h6>
          <p class="card-text mt-2">${r.description || ""}</p>
        </div>
        <div class="card-footer">
          <small class="text-muted">⭐ ${r.rating || "N/A"} | ⏱ ${r.total_time || "?"} mins | 🔥 ${r.calories || "?"} kcal</small>
        </div>
      </div>
    `;
    container.appendChild(card);
  });
}

// Search form handling
document.getElementById("searchForm").addEventListener("submit", (e) => {
  e.preventDefault();
  const title = document.getElementById("title").value;
  const cuisine = document.getElementById("cuisine").value;
  const rating = document.getElementById("rating").value;

  let query = "/search?";
  if (title) query += `title=${encodeURIComponent(title)}&`;
  if (cuisine) query += `cuisine=${encodeURIComponent(cuisine)}&`;
  if (rating) query += `rating=${encodeURIComponent(rating)}&`;

  fetchRecipes(query);
});

// Load initial recipes
fetchRecipes();
