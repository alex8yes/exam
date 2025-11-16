// Application principale - Dashboard Auto-QA

const socket = io();
let isRunning = false;

// Éléments DOM
const startBtn = document.getElementById('start-btn');
const stopBtn = document.getElementById('stop-btn');
const processOnceBtn = document.getElementById('process-once-btn');
const overlayBtn = document.getElementById('overlay-btn');
const clearBtn = document.getElementById('clear-btn');
const statusIndicator = document.getElementById('status-indicator');
const statusText = document.getElementById('status-text');
const statusDot = document.querySelector('.status-dot');
const questionsCount = document.getElementById('questions-count');
const scanInterval = document.getElementById('scan-interval');
const resultsContainer = document.getElementById('results-container');
const screenshotSection = document.getElementById('screenshot-section');
const screenshotPreview = document.getElementById('screenshot-preview');

// Connexion WebSocket
socket.on('connect', () => {
    console.log('Connecté au serveur');
    updateStatus();
});

socket.on('disconnect', () => {
    console.log('Déconnecté du serveur');
});

socket.on('new_results', (data) => {
    console.log('Nouveaux résultats reçus:', data);
    displayResults(data.results);
    if (data.screenshot) {
        displayScreenshot(data.screenshot);
    }
    updateQuestionsCount(data.results.length);
});

// Démarrer la surveillance
startBtn.addEventListener('click', async () => {
    try {
        const response = await fetch('/api/start', { method: 'POST' });
        const data = await response.json();

        if (data.status === 'started' || data.status === 'already_running') {
            isRunning = true;
            updateUIState();
            showNotification('Surveillance démarrée', 'success');
        }
    } catch (error) {
        console.error('Erreur:', error);
        showNotification('Erreur lors du démarrage', 'error');
    }
});

// Arrêter la surveillance
stopBtn.addEventListener('click', async () => {
    try {
        const response = await fetch('/api/stop', { method: 'POST' });
        const data = await response.json();

        if (data.status === 'stopped') {
            isRunning = false;
            updateUIState();
            showNotification('Surveillance arrêtée', 'info');
        }
    } catch (error) {
        console.error('Erreur:', error);
        showNotification('Erreur lors de l\'arrêt', 'error');
    }
});

// Traitement unique
processOnceBtn.addEventListener('click', async () => {
    processOnceBtn.disabled = true;
    processOnceBtn.innerHTML = '<span class="btn-icon">⏳</span>Traitement...';

    try {
        const response = await fetch('/api/process_once', { method: 'POST' });
        const data = await response.json();

        if (data.error) {
            showNotification(data.error, 'error');
        } else {
            displayResults(data.results);
            if (data.screenshot) {
                displayScreenshot(data.screenshot);
            }
            updateQuestionsCount(data.results.length);
            showNotification(`${data.results.length} résultat(s) trouvé(s)`, 'success');
        }
    } catch (error) {
        console.error('Erreur:', error);
        showNotification('Erreur lors du traitement', 'error');
    } finally {
        processOnceBtn.disabled = false;
        processOnceBtn.innerHTML = '<span class="btn-icon">📸</span>Scan Unique';
    }
});

// Ouvrir l'overlay
overlayBtn.addEventListener('click', () => {
    window.open('/overlay', 'Auto-QA Overlay', 'width=450,height=700,resizable=yes,scrollbars=yes');
});

// Effacer les résultats
clearBtn.addEventListener('click', () => {
    resultsContainer.innerHTML = `
        <div class="empty-state">
            <div class="empty-icon">📋</div>
            <p>Aucun résultat pour le moment</p>
            <p class="empty-hint">Cliquez sur "Démarrer" ou "Scan Unique" pour commencer</p>
        </div>
    `;
    screenshotSection.style.display = 'none';
    questionsCount.textContent = '0';
    showNotification('Résultats effacés', 'info');
});

// Mise à jour de l'interface
function updateUIState() {
    if (isRunning) {
        startBtn.disabled = true;
        stopBtn.disabled = false;
        statusText.textContent = 'En cours';
        statusDot.classList.add('active');
    } else {
        startBtn.disabled = false;
        stopBtn.disabled = true;
        statusText.textContent = 'Arrêté';
        statusDot.classList.remove('active');
    }
}

// Afficher les résultats
function displayResults(results) {
    if (!results || results.length === 0) {
        return;
    }

    // Supprimer l'état vide
    const emptyState = resultsContainer.querySelector('.empty-state');
    if (emptyState) {
        emptyState.remove();
    }

    // Ajouter chaque résultat
    results.forEach(result => {
        const card = createResultCard(result);
        resultsContainer.insertBefore(card, resultsContainer.firstChild);
    });

    // Limiter à 50 résultats
    while (resultsContainer.children.length > 50) {
        resultsContainer.removeChild(resultsContainer.lastChild);
    }
}

// Créer une carte de résultat
function createResultCard(result) {
    const card = document.createElement('div');
    card.className = 'result-card';

    const typeClass = result.type === 'question' ? 'question' : 'fill-blank';
    const typeLabel = result.type === 'question' ? '❓ Question' : '📝 Texte à trou';
    const timestamp = result.timestamp ? new Date(result.timestamp * 1000).toLocaleTimeString() : new Date().toLocaleTimeString();

    card.innerHTML = `
        <div class="result-header">
            <span class="result-type ${typeClass}">${typeLabel}</span>
            <span class="result-timestamp">${timestamp}</span>
        </div>
        <div class="result-content">
            <div class="result-question">${escapeHtml(result.content)}</div>
            <div class="result-answer">
                <div class="result-answer-label">RÉPONSE</div>
                <div class="result-answer-text">${escapeHtml(result.answer)}</div>
            </div>
        </div>
    `;

    return card;
}

// Afficher la capture d'écran
function displayScreenshot(base64Image) {
    screenshotPreview.src = `data:image/png;base64,${base64Image}`;
    screenshotSection.style.display = 'block';
}

// Mettre à jour le compteur de questions
function updateQuestionsCount(count) {
    const currentCount = parseInt(questionsCount.textContent);
    questionsCount.textContent = currentCount + count;
}

// Mettre à jour le statut
async function updateStatus() {
    try {
        const response = await fetch('/api/status');
        const data = await response.json();

        isRunning = data.running;
        updateUIState();

        if (data.scan_interval) {
            scanInterval.textContent = `${data.scan_interval}s`;
        }
    } catch (error) {
        console.error('Erreur lors de la récupération du statut:', error);
    }
}

// Notification toast
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 16px 20px;
        background: ${type === 'success' ? '#10b981' : type === 'error' ? '#ef4444' : '#6366f1'};
        color: white;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
        z-index: 10000;
        font-size: 14px;
        font-weight: 500;
        animation: slideInRight 0.3s ease-out;
    `;
    notification.textContent = message;

    document.body.appendChild(notification);

    setTimeout(() => {
        notification.style.animation = 'slideOutRight 0.3s ease-out';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

// Échapper le HTML
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Styles d'animation
const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from {
            transform: translateX(400px);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    @keyframes slideOutRight {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(400px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// Initialisation
updateStatus();
setInterval(updateStatus, 5000);
