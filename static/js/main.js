// Search functionality
document.addEventListener('DOMContentLoaded', function() {
    initializeSearch();
    initializeMobileMenu();
    initializeSmoothScrolling();
    initializeDropdowns();
});

// Search functionality
function initializeSearch() {
    const searchInput = document.getElementById('searchInput');
    const searchButton = document.getElementById('searchButton');
    const searchResults = document.getElementById('searchResults');
    
    if (!searchInput) return;
    
    let searchTimeout;
    
    searchInput.addEventListener('input', function() {
        clearTimeout(searchTimeout);
        const query = this.value.trim();
        
        if (query.length < 2) {
            searchResults.classList.remove('active');
            return;
        }
        
        searchTimeout = setTimeout(() => {
            performSearch(query);
        }, 500);
    });
    
    searchButton.addEventListener('click', function() {
        const query = searchInput.value.trim();
        if (query) {
            performSearch(query);
        }
    });
    
    searchInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            const query = this.value.trim();
            if (query) {
                performSearch(query);
            }
        }
    });
    
    // Close search results when clicking outside
    document.addEventListener('click', function(e) {
        if (!searchResults.contains(e.target) && e.target !== searchInput && e.target !== searchButton) {
            searchResults.classList.remove('active');
        }
    });
}

async function performSearch(query) {
    const searchResults = document.getElementById('searchResults');
    
    try {
        const response = await fetch(`/search/?q=${encodeURIComponent(query)}`);
        const data = await response.json();
        
        displaySearchResults(data, query);
        searchResults.classList.add('active');
    } catch (error) {
        console.error('Search error:', error);
        searchResults.innerHTML = '<div class="search-result-item">Error performing search</div>';
        searchResults.classList.add('active');
    }
}

function displaySearchResults(results, query) {
    const searchResults = document.getElementById('searchResults');
    let html = '';
    
    if (results.news.length === 0 && results.programs.length === 0 && results.publications.length === 0) {
        html = '<div class="search-result-item">No results found for "' + query + '"</div>';
    } else {
        if (results.news.length > 0) {
            html += '<div class="search-result-category">';
            html += '<h4>News & Stories</h4>';
            results.news.forEach(item => {
                html += `
                    <div class="search-result-item" onclick="window.location.href='/news/${item.id}/'">
                        <h5>${item.title}</h5>
                        <p>${item.excerpt}</p>
                    </div>
                `;
            });
            html += '</div>';
        }
        
        if (results.programs.length > 0) {
            html += '<div class="search-result-category">';
            html += '<h4>Programs</h4>';
            results.programs.forEach(item => {
                html += `
                    <div class="search-result-item" onclick="window.location.href='/programs/${item.id}/'">
                        <h5>${item.title}</h5>
                        <p>${item.short_description.substring(0, 100)}...</p>
                    </div>
                `;
            });
            html += '</div>';
        }
        
        if (results.publications.length > 0) {
            html += '<div class="search-result-category">';
            html += '<h4>Publications</h4>';
            results.publications.forEach(item => {
                html += `
                    <div class="search-result-item" onclick="window.location.href='/resources/#publications'">
                        <h5>${item.title}</h5>
                        <p>${item.description.substring(0, 100)}...</p>
                    </div>
                `;
            });
            html += '</div>';
        }
    }
    
    searchResults.innerHTML = html;
}

// Mobile menu functionality
function initializeMobileMenu() {
    const navToggle = document.getElementById('navToggle');
    const navMenu = document.getElementById('navMenu');
    
    if (navToggle && navMenu) {
        navToggle.addEventListener('click', function() {
            navMenu.classList.toggle('active');
            this.classList.toggle('active');
        });
    }
}

// Smooth scrolling
function initializeSmoothScrolling() {
    const navLinks = document.querySelectorAll('.nav-link[href^="#"]');
    
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const targetId = this.getAttribute('href');
            const targetElement = document.querySelector(targetId);
            
            if (targetElement) {
                const offsetTop = targetElement.offsetTop - 80;
                window.scrollTo({
                    top: offsetTop,
                    behavior: 'smooth'
                });
            }
        });
    });
}

// Dropdown functionality for mobile
function initializeDropdowns() {
    const dropdowns = document.querySelectorAll('.nav-dropdown > .nav-link');
    
    dropdowns.forEach(dropdown => {
        dropdown.addEventListener('click', function(e) {
            if (window.innerWidth <= 768) {
                e.preventDefault();
                const parent = this.parentElement;
                parent.classList.toggle('active');
            }
        });
    });
}

// Utility functions
function scrollToSection(sectionId) {
    const element = document.getElementById(sectionId);
    if (element) {
        const offsetTop = element.offsetTop - 80;
        window.scrollTo({
            top: offsetTop,
            behavior: 'smooth'
        });
    }
}

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}