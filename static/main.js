// Smooth scroll for Learn More button
document.getElementById("learnMoreBtn").addEventListener("click", function () {
    document.getElementById("about").scrollIntoView({
        behavior: "smooth"
    });
});
// Smooth scroll for nav links
document.querySelectorAll("nav ul li a").forEach(link => {
    link.addEventListener("click", function (e) {
        const target = document.querySelector(this.getAttribute("href"));
        if (target) {
            e.preventDefault();
            target.scrollIntoView({ behavior: "smooth" });
        }
    });
});

// Smooth scroll for navigation links
document.querySelectorAll("nav ul li a").forEach(link => {
    link.addEventListener("click", function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute("href"));
        if (target) {
            target.scrollIntoView({
                behavior: "smooth"
            });
        }
    });
});

// Handle suggestion form submission
document.getElementById("suggestionForm").addEventListener("submit", function(e){
    e.preventDefault();
    alert("Thank you for your suggestion! We appreciate your input.");
    this.reset();
});
