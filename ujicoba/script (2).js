const API_KEY = "tt3896198"; // Ganti dengan API key OMDb kamu (http://www.omdbapi.com/apikey.aspx)
const list = document.querySelector("#movie-list");
const searchInput = document.querySelector("#q");

async function fetchMovies(query = "batman") {
    list.innerHTML = "<p>Memuat...</p>";
    const res = await fetch(`https://www.omdbapi.com/?apikey=${API_KEY}&s=${encodeURIComponent(query)}`);
    const data = await res.json();
    list.innerHTML = "";

    if (data.Response === "False") {
        list.innerHTML = "<p>Tidak ada hasil.</p>";
        return;
    }

    data.Search.forEach(movie => {
        const card = document.createElement("article");
        card.className = "card";
        card.innerHTML = `
      <div class="thumb"><img src="${movie.Poster !== "N/A" ? movie.Poster : ""}" alt="Poster ${movie.Title}"></div>
      <h3 class="title">${movie.Title}</h3>
      <p class="sub">${movie.Year}</p>
    `;
        card.onclick = () => showDetail(movie.imdbID);
        list.appendChild(card);
    });
}

async function showDetail(id) {
    const res = await fetch(`https://www.omdbapi.com/?apikey=${API_KEY}&i=${id}&plot=full`);
    const data = await res.json();
    document.querySelector("#d-title").textContent = `${data.Title} (${data.Year})`;
    document.querySelector("#d-info").textContent = `Genre: ${data.Genre} | Rating: ${data.imdbRating} | Sutradara: ${data.Director}`;
    document.querySelector("#d-plot").textContent = data.Plot;
    document.querySelector("#detail").style.display = "flex";
}

function closeDetail() {
    document.querySelector("#detail").style.display = "none";
}

document.querySelector("#close-btn").addEventListener("click", closeDetail);

searchInput.addEventListener("input", e => {
    const q = e.target.value.trim();
    if (q.length > 2) fetchMovies(q);
});

// load default
fetchMovies();
