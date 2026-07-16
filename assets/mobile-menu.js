document.addEventListener('DOMContentLoaded', () => {
    const openMenuBtn = document.querySelector('button[aria-label="Open menu"]');
    const closeMenuBtn = document.querySelector('button[aria-label="Close menu"]');
    const menuOverlay = document.querySelector('.fixed.inset-0.z-\\[60\\].lg\\:hidden');
    const menuAside = menuOverlay ? menuOverlay.querySelector('aside') : null;
    const menuLinks = menuOverlay ? menuOverlay.querySelectorAll('nav a') : [];

    if (!openMenuBtn || !closeMenuBtn || !menuOverlay || !menuAside) return;

    function openMenu() {
        // Show overlay
        menuOverlay.classList.remove('opacity-0', 'pointer-events-none');
        menuOverlay.classList.add('opacity-100', 'pointer-events-auto');
        
        // Slide in aside
        menuAside.classList.remove('translate-x-full');
        menuAside.classList.add('translate-x-0');
        
        // Lock body scroll
        document.body.classList.add('menu-open');

        // Animate links
        menuLinks.forEach((link, idx) => {
            setTimeout(() => {
                link.style.opacity = '1';
                link.style.transform = 'translateX(0)';
            }, 50 * idx); // stagger slightly
        });
    }

    function closeMenu() {
        // Hide overlay
        menuOverlay.classList.remove('opacity-100', 'pointer-events-auto');
        menuOverlay.classList.add('opacity-0', 'pointer-events-none');
        
        // Slide out aside
        menuAside.classList.remove('translate-x-0');
        menuAside.classList.add('translate-x-full');
        
        // Unlock body scroll
        document.body.classList.remove('menu-open');

        // Reset links
        menuLinks.forEach((link) => {
            link.style.opacity = '0';
            link.style.transform = 'translateX(20px)';
        });
    }

    openMenuBtn.addEventListener('click', openMenu);
    closeMenuBtn.addEventListener('click', closeMenu);
    
    // Close when clicking the backdrop overlay
    menuOverlay.addEventListener('click', (e) => {
        if (e.target === menuOverlay || e.target.classList.contains('bg-ink/40')) {
            closeMenu();
        }
    });

    // Close when clicking any link inside the menu
    menuLinks.forEach(link => {
        link.addEventListener('click', closeMenu);
    });
});
