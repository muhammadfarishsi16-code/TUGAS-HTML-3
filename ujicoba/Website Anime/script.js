const list = document.querySelector("#anime-list");
const searchInput = document.querySelector("#q");

async function fetchAnime(query = "one piece") {
  list.innerHTML = "<p>Sedang memuat...</p>";
  try {
    const res = await fetch(`https://api.jikan.moe/v4/anime?q=${encodeURIComponent(query)}&limit=12`);
    const data = await res.json();
    list.innerHTML = "";

    if (!data.data.length) {
      list.innerHTML = "<p>Tidak ada hasil.</p>";
      return;
    }

    data.data.forEach(anime => {
      const card = document.createElement("article");
      card.className = "card";
      card.innerHTML = `
        <a class="thumb" href="${anime.url}" target="_blank">
          <img src="${anime.images.jpg.image_url}" alt="Poster ${anime.title}">
        </a>
        <h3 class="title">${anime.title}</h3>
        <p class="sub">${anime.type || "?"} • ${anime.year || "?"}</p>
        <div class="rating">${anime.score ? anime.score+"/10" : "N/A"}</div>
        <p class="synopsis">${anime.synopsis ? anime.synopsis.substring(0, 140) + "..." : "Tidak ada ringkasan."}</p>
      `;
      list.appendChild(card);
    });
  } catch (err) {
    list.innerHTML = "<p>Gagal memuat data 😢</p>";
  }
}

searchInput.addEventListener("input", e => {
  const q = e.target.value.trim();
  if (q.length > 2) {
    fetchAnime(q);
  }
});

fetchAnime(); // default pertama kali
