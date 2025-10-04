// Cambiar tema claro/oscuro
function toggleTheme() {
    let htmlTag = document.documentElement;
    let currentTheme = htmlTag.getAttribute("data-bs-theme") || "light";
    let newTheme = currentTheme === "light" ? "dark" : "light";
    htmlTag.setAttribute("data-bs-theme", newTheme);
}