const inputs = document.querySelectorAll(".searchInput");
const searchBtns = document.querySelectorAll(".search-btn");

let debounceTimer;

/* -------------------------
   BUTTON SEARCH (full page)
-------------------------- */
searchBtns.forEach(btn => {
    btn.addEventListener("click", () => {
        const wrapper = btn.closest(".search-box, .landing-search, .landing-input-wrap");
        const input = wrapper ? wrapper.querySelector(".searchInput") : null;
        let query = input ? input.value.trim() : "";

        if (!query) return;

        window.location.href = `/search?q=${query}`;
    });
});


/* -------------------------
   LIVE SUGGESTIONS
-------------------------- */
inputs.forEach(inp => {

    inp.addEventListener("keyup", () => {
        const wrapper = inp.closest(".search-box, .landing-input-wrap, .landing-search");
        const suggestionsBox = wrapper ? wrapper.querySelector(".suggestions-box") : null;
        const query = inp.value.trim();

        if (!suggestionsBox) return;

        clearTimeout(debounceTimer);

        debounceTimer = setTimeout(async () => {
            if (!query || query.length < 2) {
                suggestionsBox.style.display = "none";
                return;
            }

            let res = await fetch(`/medicines?search=${query}`);
            let data = await res.json();

            suggestionsBox.innerHTML = "";

            if (data.length === 0) {
                suggestionsBox.style.display = "none";
                return;
            }

            data.forEach(med => {

                let div = document.createElement("div");
                div.classList.add("suggestion-item");
                div.textContent = med.name;

                div.addEventListener("click", () => {
                    inp.value = med.name;
                    suggestionsBox.style.display = "none";
                });

                suggestionsBox.appendChild(div);
            });

            suggestionsBox.style.display = "block";

        }, 500); 
    });

});

// for logout functionality
document.addEventListener('DOMContentLoaded', function(){
    const logoutLink = document.getElementById('logout-link');
    if (logoutLink) {
        logoutLink.addEventListener('click', function(e){
            e.preventDefault();
            fetch('/logout', {method: 'POST', headers: {'Content-Type': 'application/json'}})
                .then(res => {
                    if (res.ok) return res.json();
                    throw new Error('Logout failed');
                })
                .then(() => { 
                    alert("Logged out successfully!");
                    window.location = '/';
                    })
                .catch(err => { 
                    console.error(err);
                    window.location = '/'; });
        });
    }
});
