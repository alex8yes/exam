// Script pour l'overlay transparent

const socket = io();
let isMinimized = false;

// Éléments DOM
const overlayContainer = document.getElementById('overlay-container');
const controlBar = document.getElementById('control-bar');
const resultsOverlay = document.getElementById('results-overlay');
const statusDot = document.getElementById('overlay-status-dot');
const statusText = document.getElementById('overlay-status-text');
const toggleBtn = document.getElementById('toggle-btn');
const closeBtn = document.getElementById('close-btn');

// Connexion WebSocket
socket.on('connect', () => {
    console.log('Overlay connecté');
    statusText.textContent = 'Connecté';
});

socket.on('disconnect', () => {
    console.log('Overlay déconnecté');
    statusText.textContent = 'Déconnecté';
});

socket.on('new_results', (data) => {
    console.log('Nouveaux résultats dans overlay:', data);
    displayResults(data.results);
    statusText.textContent = `${data.results.length} résultat(s)`;
});

// Minimiser/Agrandir
toggleBtn.addEventListener('click', () => {
    isMinimized = !isMinimized;
    overlayContainer.classList.toggle('minimized', isMinimized);
    toggleBtn.textContent = isMinimized ? '+' : '─';
});

// Fermer
closeBtn.addEventListener('click', () => {
    window.close();
});

// Rendre l'overlay déplaçable
let isDragging = false;
let currentX;
let currentY;
let initialX;
let initialY;

controlBar.addEventListener('mousedown', (e) => {
    if (e.target.classList.contains('control-btn')) {
        return;
    }

    isDragging = true;
    initialX = e.clientX - overlayContainer.offsetLeft;
    initialY = e.clientY - overlayContainer.offsetTop;
});

document.addEventListener('mousemove', (e) => {
    if (isDragging) {
        e.preventDefault();
        currentX = e.clientX - initialX;
        currentY = e.clientY - initialY;

        overlayContainer.style.left = `${currentX}px`;
        overlayContainer.style.top = `${currentY}px`;
        overlayContainer.style.right = 'auto';
    }
});

document.addEventListener('mouseup', () => {
    isDragging = false;
});

// Afficher les résultats
function displayResults(results) {
    if (!results || results.length === 0) {
        return;
    }

    // Supprimer l'état vide
    const emptyState = resultsOverlay.querySelector('.empty-overlay');
    if (emptyState) {
        emptyState.remove();
    }

    // Ajouter chaque résultat
    results.forEach(result => {
        const card = createOverlayResult(result);
        resultsOverlay.insertBefore(card, resultsOverlay.firstChild);
    });

    // Limiter à 10 résultats dans l'overlay
    while (resultsOverlay.children.length > 10) {
        resultsOverlay.removeChild(resultsOverlay.lastChild);
    }

    // Auto scroll en haut
    resultsOverlay.scrollTop = 0;
}

// Créer un résultat pour l'overlay
function createOverlayResult(result) {
    const card = document.createElement('div');
    card.className = 'overlay-result';

    const typeClass = result.type === 'question' ? 'question' : 'fill-blank';
    const typeLabel = result.type === 'question' ? '❓ Question' : '📝 Texte';

    card.innerHTML = `
        <div class="overlay-result-type ${typeClass}">${typeLabel}</div>
        <div class="overlay-question">${escapeHtml(result.content)}</div>
        <div class="overlay-answer">
            <div class="overlay-answer-label">Réponse</div>
            <div class="overlay-answer-text">${escapeHtml(result.answer)}</div>
        </div>
    `;

    return card;
}

// Échapper le HTML
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Charger les résultats existants
async function loadExistingResults() {
    try {
        const response = await fetch('/api/results');
        const data = await response.json();

        if (data.results && data.results.length > 0) {
            displayResults(data.results);
        }
    } catch (error) {
        console.error('Erreur lors du chargement des résultats:', error);
    }
}

// Initialisation
loadExistingResults();
