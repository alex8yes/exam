# Guide de démarrage rapide

## Installation en 3 étapes

### 1. Installer Tesseract OCR

**Linux:**
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr tesseract-ocr-fra
```

**macOS:**
```bash
brew install tesseract tesseract-lang
```

### 2. Configurer l'application

```bash
./setup.sh
```

Puis éditez `.env` et ajoutez votre clé API:
```bash
ANTHROPIC_API_KEY=sk-ant-xxxxx
```

### 3. Lancer l'application

**Mode automatique (surveillance continue):**
```bash
./run.sh
```

**Mode test unique:**
```bash
./run.sh --once
```

**Tester sans API (mode démo):**
```bash
python test_demo.py
```

## Obtenir une clé API Anthropic

1. Créez un compte sur: https://console.anthropic.com/
2. Allez dans "API Keys"
3. Créez une nouvelle clé
4. Copiez-la dans `.env`

## Utilisation

Une fois lancée, l'application va automatiquement:
1. 📸 Capturer l'écran toutes les 3 secondes
2. 🔍 Détecter le texte avec OCR
3. ❓ Identifier les questions et textes à trou
4. 🤖 Générer et afficher les réponses

Les réponses s'affichent dans le terminal en temps réel !

## Arrêter l'application

Appuyez sur `Ctrl+C`

## Configuration

Éditez `.env` pour personnaliser:
- `SCAN_INTERVAL`: Temps entre chaque scan (secondes)
- `OCR_LANGUAGE`: Langue (fra/eng)
- `CAPTURE_REGION`: Zone spécifique de l'écran

## Problèmes courants

**"Tesseract not found":**
- Installez Tesseract OCR (voir étape 1)

**"ANTHROPIC_API_KEY non définie":**
- L'app fonctionne en mode simulation
- Ajoutez votre clé API dans `.env` pour les vraies réponses

**OCR ne détecte rien:**
- Vérifiez que le texte à l'écran est clair et lisible
- Essayez d'augmenter la taille de police
- Ajustez `CAPTURE_REGION` pour cibler une zone précise

## Support

Voir README.md pour la documentation complète.
