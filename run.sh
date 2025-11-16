#!/bin/bash

# Script de lancement rapide pour Auto-QA Application

# Activer l'environnement virtuel s'il existe
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Vérifier que .env existe
if [ ! -f .env ]; then
    echo "❌ Fichier .env non trouvé"
    echo "Exécutez d'abord: ./setup.sh"
    exit 1
fi

# Lancer l'application
echo "🚀 Lancement de Auto-QA Application..."
echo "Appuyez sur Ctrl+C pour arrêter"
echo ""

python main.py "$@"
