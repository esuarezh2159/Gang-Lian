// ========== HERO CAROUSEL - MEJORADO ==========

const heroCarouselSlides = document.querySelectorAll('.hero-carousel-slide');
const carouselDots = document.querySelectorAll('.carousel-dot');
let currentSlide = 0;
let autoSlideTimer;

function updateCarousel(slideIndex) {
    if (slideIndex >= heroCarouselSlides.length) {
        currentSlide = 0;
    } else if (slideIndex < 0) {
        currentSlide = heroCarouselSlides.length - 1;
    } else {
        currentSlide = slideIndex;
    }
    
    // Remover clase active de todos
    heroCarouselSlides.forEach(slide => slide.classList.remove('active'));
    carouselDots.forEach(dot => dot.classList.remove('active'));
    
    // Agregar clase active al slide actual
    if (heroCarouselSlides[currentSlide]) {
        heroCarouselSlides[currentSlide].classList.add('active');
    }
    if (carouselDots[currentSlide]) {
        carouselDots[currentSlide].classList.add('active');
    }
    
    // Reiniciar auto-slide
    clearTimeout(autoSlideTimer);
    startAutoSlide();
}

function startAutoSlide() {
    autoSlideTimer = setTimeout(() => {
        updateCarousel(currentSlide + 1);
    }, 5000);
}

// Esperar a que el DOM esté listo
document.addEventListener('DOMContentLoaded', () => {
    // Inicializar con el primer slide activo
    if (heroCarouselSlides.length > 0) {
        heroCarouselSlides[0].classList.add('active');
        if (carouselDots[0]) {
            carouselDots[0].classList.add('active');
        }
    }

    // Event listeners para puntos
    carouselDots.forEach((dot, index) => {
        dot.addEventListener('click', (e) => {
            e.preventDefault();
            updateCarousel(index);
        });
    });

    // Iniciar auto-slide
    startAutoSlide();

    // Pausar auto-slide cuando se interactúa
    const controls = document.querySelector('.hero-carousel-controls');
    if (controls) {
        controls.addEventListener('mouseenter', () => {
            clearTimeout(autoSlideTimer);
        });

        // Reanudar auto-slide cuando se sale del área
        controls.addEventListener('mouseleave', () => {
            startAutoSlide();
        });
    }
});

// ========== CATÁLOGO TABS ==========

const catalogTabs = document.querySelectorAll('.catalog-tab');
const catalogContents = document.querySelectorAll('.catalog-content');

catalogTabs.forEach(tab => {
    tab.addEventListener('click', () => {
        // Remover clase active de todos los tabs
        catalogTabs.forEach(t => t.classList.remove('active'));
        // Remover clase active de todos los contenidos
        catalogContents.forEach(c => c.classList.remove('active'));
        
        // Agregar clase active al tab clickeado
        tab.classList.add('active');
        
        // Agregar clase active al contenido correspondiente
        const category = tab.getAttribute('data-category');
        const activeContent = document.querySelector(`.catalog-content[data-category="${category}"]`);
        if (activeContent) {
            activeContent.classList.add('active');
        }
    });
});

// ========== MENÚ MÓVIL ==========

const menuToggleMobile = document.getElementById('menuToggleMobile');
const navbarMenu = document.querySelector('.navbar-menu');
const navbar = document.querySelector('.navbar');
const heroFullscreen = document.querySelector('.hero-fullscreen');

if (menuToggleMobile) {
    menuToggleMobile.addEventListener('click', () => {
        navbarMenu.classList.toggle('active');
    });
}

// Cerrar menú al hacer click en un link
const navbarLinks = document.querySelectorAll('.navbar-link');
navbarLinks.forEach(link => {
    link.addEventListener('click', (e) => {
        // No cerrar si es un dropdown toggle
        if (!link.classList.contains('navbar-dropdown-toggle')) {
            navbarMenu.classList.remove('active');
        }
    });
});

// Cerrar menú al hacer click fuera
document.addEventListener('click', (e) => {
    if (!e.target.closest('.navbar') && navbarMenu.classList.contains('active')) {
        navbarMenu.classList.remove('active');
    }
});

// Mostrar/ocultar border del navbar al hacer scroll
window.addEventListener('scroll', () => {
    if (heroFullscreen) {
        const heroBottom = heroFullscreen.offsetHeight;
        const scrollY = window.scrollY;
        
        if (scrollY > heroBottom - 100) {
            navbar.classList.add('show-border');
        } else {
            navbar.classList.remove('show-border');
        }
    }
});

// Inicializar estado del navbar al cargar
window.addEventListener('load', () => {
    if (heroFullscreen && window.scrollY > heroFullscreen.offsetHeight - 100) {
        navbar.classList.add('show-border');
    }
});

// ========== FORMULARIO DE CONTACTO ==========

const contactForm = document.getElementById('contactForm');
if (contactForm) {
    contactForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        const nombre = document.getElementById('nombre').value;
        const email = document.getElementById('email').value;
        const asunto = document.getElementById('asunto').value;
        const mensaje = document.getElementById('mensaje').value;
        const mensajeRespuesta = document.getElementById('mensajeRespuesta');

        try {
            const response = await fetch('/api/contacto', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    nombre: nombre,
                    email: email,
                    asunto: asunto,
                    mensaje: mensaje
                })
            });

            const data = await response.json();

            if (response.ok) {
                mensajeRespuesta.textContent = '✓ Mensaje enviado correctamente. Nos pondremos en contacto pronto.';
                mensajeRespuesta.classList.add('success');
                mensajeRespuesta.classList.remove('error');
                contactForm.reset();
            } else {
                mensajeRespuesta.textContent = '✗ Error: ' + (data.error || 'Hubo un error al enviar el mensaje');
                mensajeRespuesta.classList.add('error');
                mensajeRespuesta.classList.remove('success');
            }
        } catch (error) {
            mensajeRespuesta.textContent = '✗ Error de conexión. Intenta de nuevo.';
            mensajeRespuesta.classList.add('error');
            mensajeRespuesta.classList.remove('success');
        }

        mensajeRespuesta.style.display = 'block';
        setTimeout(() => {
            mensajeRespuesta.style.display = 'none';
        }, 5000);
    });
}

// ========== ANIMACIONES EN SCROLL ==========

const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

document.querySelectorAll('.product-card, .service-card, .info-box').forEach(el => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(20px)';
    el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    observer.observe(el);
});
