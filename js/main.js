/**
 * Panraf Hospital Main JS
 * Functionality: Theme toggle, AOS init, Navbar effects
 */

document.addEventListener('DOMContentLoaded', () => {
    
    // ----------------------------------------------------------------------
    // AOS Animation Initialization
    // ----------------------------------------------------------------------
    AOS.init({
        duration: 800,
        easing: 'ease-out-cubic',
        once: true,
        offset: 50
    });

    // ----------------------------------------------------------------------
    // Dark/Light Mode Toggle
    // ----------------------------------------------------------------------
    const themeToggle = document.getElementById('theme-toggle');
    const body = document.body;
    const icon = themeToggle.querySelector('i');

    // Check localStorage preference
    const savedTheme = localStorage.getItem('panraf-theme') || 'light';
    setTheme(savedTheme);

    themeToggle.addEventListener('click', () => {
        const currentTheme = body.getAttribute('data-theme');
        const newTheme = currentTheme === 'light' ? 'dark' : 'light';
        setTheme(newTheme);
    });

    function setTheme(theme) {
        body.setAttribute('data-theme', theme);
        localStorage.setItem('panraf-theme', theme);
        
        // Update Icon
        if (theme === 'dark') {
            icon.classList.remove('fa-moon');
            icon.classList.add('fa-sun');
        } else {
            icon.classList.remove('fa-sun');
            icon.classList.add('fa-moon');
        }
    }

    // ----------------------------------------------------------------------
    // Navbar Scroll Effect
    // ----------------------------------------------------------------------
    const navbar = document.querySelector('.navbar');
    
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    });

    // ----------------------------------------------------------------------
    // Animated Stats Counter (Intersection Observer)
    // ----------------------------------------------------------------------
    const statsSection = document.querySelector('.section-stats');
    let started = false; // Function run status

    if (statsSection) {
        const observer = new IntersectionObserver((entries) => {
            if (entries[0].isIntersecting && !started) {
                // You could add logic here to animate numbers 0 -> 10k etc.
                // For now, the AOS fade in handles the visual entry
                started = true; 
            }
        });
        observer.observe(statsSection);
    }
});
