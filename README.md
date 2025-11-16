# Auto-QA Application

Application automatique de détection et de réponse aux questions et textes à trou affichés sur l'écran.

## 🎯 Fonctionnalités

- **Surveillance automatique** : Scanne l'écran en continu sans intervention
- **Détection OCR** : Extrait le texte de l'écran avec reconnaissance optique de caractères
- **Détection intelligente** : Identifie automatiquement :
  - Les questions (avec ?, Qui, Quoi, Où, Comment, etc.)
  - Les textes à trou (\_\_\_, [...], {...})
  - Les questions à choix multiples (QCM)
- **Réponses IA** : Utilise Claude AI pour générer des réponses précises
- **Multilingue** : Supporte français et anglais
- **🌐 Interface Web Style Cluely** :
  - Dashboard moderne avec thème sombre
  - Overlay transparent et flottant
  - Mise à jour en temps réel (WebSocket)
  - Aperçu de captures d'écran
  - Design minimaliste et discret

## 📋 Prérequis

### Système

- Python 3.8 ou supérieur
- Tesseract OCR installé sur votre système

#### Installation de Tesseract

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr tesseract-ocr-fra
```

**macOS:**
```bash
brew install tesseract tesseract-lang
```

**Windows:**
- Télécharger depuis: https://github.com/UB-Mannheim/tesseract/wiki
- Ajouter au PATH système

### Clé API

- Compte Anthropic avec accès à l'API Claude
- Clé API disponible sur: https://console.anthropic.com/

## 🚀 Installation

1. **Cloner le dépôt:**
```bash
git clone <repository-url>
cd exam
```

2. **Installer les dépendances Python:**
```bash
pip install -r requirements.txt
```

3. **Configurer l'application:**
```bash
cp .env.example .env
```

4. **Éditer `.env` et ajouter votre clé API:**
```bash
ANTHROPIC_API_KEY=your_actual_api_key_here
```

## 💻 Utilisation

### 🌐 NOUVELLE : Interface Web (Recommandé)

**Lancement rapide:**

```bash
./start_web.sh
```

Puis ouvrez votre navigateur sur **http://localhost:5000**

**Deux modes disponibles:**

1. **Dashboard complet** : http://localhost:5000
   - Interface de contrôle complète
   - Statistiques et historique
   - Aperçu des captures d'écran

2. **Mode Overlay flottant** : http://localhost:5000/overlay
   - Fenêtre transparente et minimale
   - Toujours visible au-dessus de tout
   - Style Cluely - Design discret

📖 **Guide complet** : Voir [WEB_README.md](WEB_README.md)

---

### 📟 Mode Terminal (Classique)

#### Mode automatique (surveillance continue)

Lance l'application qui surveille automatiquement l'écran:

```bash
python main.py
```

L'application va :
1. Capturer l'écran toutes les 3 secondes (configurable)
2. Détecter automatiquement les questions et textes à trou
3. Afficher les réponses dans le terminal

#### Mode unique (scan manuel)

Pour analyser l'écran une seule fois:

```bash
python main.py --once
```

#### Arrêter l'application

Appuyez sur `Ctrl+C` pour arrêter la surveillance.

## ⚙️ Configuration

Toutes les options sont configurables dans le fichier `.env`:

| Variable | Description | Valeur par défaut |
|----------|-------------|-------------------|
| `ANTHROPIC_API_KEY` | Clé API Claude (obligatoire) | - |
| `SCAN_INTERVAL` | Intervalle entre scans (secondes) | 3.0 |
| `OCR_LANGUAGE` | Langue OCR (fra/eng) | fra |
| `CLAUDE_MODEL` | Modèle Claude à utiliser | claude-3-5-sonnet-20241022 |
| `LOG_LEVEL` | Niveau de log | INFO |
| `SAVE_SCREENSHOTS` | Sauvegarder les captures | false |
| `CAPTURE_REGION` | Région spécifique (x,y,w,h) | (tout l'écran) |

## 📖 Exemples

### Exemple 1: Question simple

**Écran détecté:**
```
Quelle est la capitale de la France ?
```

**Sortie:**
```
Question 1: Quelle est la capitale de la France ?
Réponse: La capitale de la France est Paris.
```

### Exemple 2: Texte à trou

**Écran détecté:**
```
La __________ est l'organe principal du système circulatoire.
```

**Sortie:**
```
Texte à trou 1: La __________ est l'organe principal du système circulatoire.
Réponse: cœur
```

### Exemple 3: QCM

**Écran détecté:**
```
Quel est le plus grand océan ?
A) Océan Atlantique
B) Océan Pacifique
C) Océan Indien
D) Océan Arctique
```

**Sortie:**
```
Question 1: Quel est le plus grand océan ?
Réponse: B) Océan Pacifique - C'est le plus grand et le plus profond des océans.
```

## 🔧 Architecture

```
exam/
├── main.py                 # Point d'entrée, orchestration
├── screen_capture.py       # Capture d'écran
├── text_detector.py        # OCR avec Tesseract
├── question_analyzer.py    # Détection questions/textes à trou
├── answer_generator.py     # Génération réponses avec Claude
├── config.py              # Configuration centralisée
├── requirements.txt       # Dépendances Python
├── .env.example          # Template de configuration
└── README.md             # Documentation
```

## 🛡️ Mode simulation

Si aucune clé API n'est fournie, l'application fonctionne en mode simulation et affiche:
```
[MODE SIMULATION] Réponse à: [question]
```

Ceci permet de tester la détection sans consommer de crédits API.

## 📝 Notes importantes

- **Performance OCR**: La qualité de détection dépend de la clarté du texte à l'écran
- **Consommation API**: Chaque question/texte à trou consomme des tokens Claude
- **Vie privée**: L'application capture votre écran - utilisez-la de manière responsable
- **Permissions**: Peut nécessiter des permissions spéciales sur certains OS (accessibilité)

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à ouvrir une issue ou une pull request.

## 📄 Licence

Ce projet est fourni à des fins éducatives uniquement.

## ⚠️ Avertissement

Cette application est destinée à l'apprentissage et à la recherche. Son utilisation pour tricher aux examens est contraire à l'éthique et peut enfreindre les règlements académiques.
