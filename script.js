document.getElementById("searchIcon").addEventListener("click", function () {
    let searchBox = document.getElementById("searchBox");
    if (searchBox.style.display === "none" || searchBox.style.display === "") {
        searchBox.style.display = "block";
    } else {
        searchBox.style.display = "none";
    }
});

document.getElementById("searchIcon").addEventListener("click", function () {
    let searchBox = document.getElementById("searchBox");
    searchBox.style.display = "block"; // Show search box
});

document.getElementById("closeSearch").addEventListener("click", function () {
    let searchBox = document.getElementById("searchBox");
    searchBox.style.display = "none"; // Hide search box
});


