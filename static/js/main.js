document.addEventListener("DOMContentLoaded", () => {
    // Mobile Navigation Toggle
    const navToggle = document.getElementById("navToggle");
    const navLinks = document.getElementById("navLinks");
    if (navToggle && navLinks) {
        navToggle.addEventListener("click", () => {
            navLinks.classList.toggle("open");
        });
    }

    // Hero Slider
    const slides = document.querySelectorAll(".hero-slide");
    const dots = document.querySelectorAll(".slider-dots .dot");
    const prevBtn = document.getElementById("prevSlide");
    const nextBtn = document.getElementById("nextSlide");

    if (slides.length > 0) {
        let current = 0;
        let timer = null;

        const showSlide = (index) => {
            slides[current].classList.remove("active");
            if (dots[current]) dots[current].classList.remove("active");
            current = (index + slides.length) % slides.length;
            slides[current].classList.add("active");
            if (dots[current]) dots[current].classList.add("active");
        };

        const startAuto = () => {
            stopAuto();
            timer = setInterval(() => showSlide(current + 1), 6000);
        };

        const stopAuto = () => {
            if (timer) clearInterval(timer);
        };

        if (prevBtn) {
            prevBtn.addEventListener("click", () => {
                showSlide(current - 1);
                startAuto();
            });
        }

        if (nextBtn) {
            nextBtn.addEventListener("click", () => {
                showSlide(current + 1);
                startAuto();
            });
        }

        dots.forEach((dot) => {
            dot.addEventListener("click", () => {
                const idx = parseInt(dot.getAttribute("data-index"), 10);
                showSlide(idx);
                startAuto();
            });
        });

        startAuto();
    }
});
