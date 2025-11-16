#!/bin/bash

# Script d'installation pour Auto-QA Application

echo "======================================"
echo "Installation Auto-QA Application"
echo "======================================"
echo ""

# Vérifier Python
echo "Vérification de Python..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 n'est pas installé"
    echo "Installez Python 3.8 ou supérieur: https://www.python.org/"
    exit 1
fi
echo "✅ Python 3 trouvé: $(python3 --version)"
echo ""

# Vérifier Tesseract
echo "Vérification de Tesseract OCR..."
if ! command -v tesseract &> /dev/null; then
    echo "❌ Tesseract n'est pas installé"
    echo ""
    echo "Installation requise:"
    echo "  Linux:   sudo apt-get install tesseract-ocr tesseract-ocr-fra"
    echo "  macOS:   brew install tesseract tesseract-lang"
    echo "  Windows: https://github.com/UB-Mannheim/tesseract/wiki"
    exit 1
fi
echo "✅ Tesseract trouvé: $(tesseract --version | head -n 1)"
echo ""

# Créer environnement virtuel (optionnel)
read -p "Créer un environnement virtuel ? (recommandé) [O/n]: " create_venv
if [[ "$create_venv" != "n" && "$create_venv" != "N" ]]; then
    echo "Création de l'environnement virtuel..."
    python3 -m venv venv
    echo "✅ Environnement virtuel créé"
    echo ""

    echo "Activation de l'environnement virtuel..."
    source venv/bin/activate
fi

# Installer les dépendances
echo "Installation des dépendances Python..."
pip install -r requirements.txt
echo "✅ Dépendances installées"
echo ""

# Créer fichier .env
if [ ! -f .env ]; then
    echo "Création du fichier .env..."
    cp .env.example .env
    echo "✅ Fichier .env créé"
    echo ""
    echo "⚠️  IMPORTANT: Éditez le fichier .env et ajoutez votre ANTHROPIC_API_KEY"
else
    echo "ℹ️  Le fichier .env existe déjà"
fi
echo ""

# Créer dossier screenshots si nécessaire
mkdir -p screenshots

echo "======================================"
echo "Installation terminée ! ✅"
echo "======================================"
echo ""
echo "Prochaines étapes:"
echo "1. Éditez .env et ajoutez votre clé API Anthropic"
echo "2. Lancez l'application: python main.py"
echo ""
if [[ "$create_venv" != "n" && "$create_venv" != "N" ]]; then
    echo "Pour activer l'environnement virtuel:"
    echo "  source venv/bin/activate"
    echo ""
fi
