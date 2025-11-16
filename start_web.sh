#!/bin/bash

# Script de lancement de l'interface web Auto-QA

echo "🚀 Démarrage de l'interface web Auto-QA..."
echo ""

# Activer l'environnement virtuel s'il existe
if [ -d "venv" ]; then
    source venv/bin/activate
    echo "✓ Environnement virtuel activé"
fi

# Vérifier que .env existe
if [ ! -f .env ]; then
    echo "⚠️  Fichier .env non trouvé, création..."
    cp .env.example .env
fi

# Installer les dépendances si nécessaire
if ! python -c "import flask" 2>/dev/null; then
    echo "📦 Installation des dépendances..."
    pip install -r requirements.txt
fi

echo ""
echo "════════════════════════════════════════════"
echo "  Auto-QA Interface Web"
echo "════════════════════════════════════════════"
echo ""
echo "  📱 Dashboard: http://localhost:5000"
echo "  🪟 Overlay:   http://localhost:5000/overlay"
echo ""
echo "  Appuyez sur Ctrl+C pour arrêter"
echo ""
echo "════════════════════════════════════════════"
echo ""

# Lancer l'application
python web_app.py
