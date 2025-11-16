# 🌐 Auto-QA - Interface Web (Style Cluely)

Interface web moderne avec overlay transparent pour la détection automatique de questions et réponses en temps réel.

## 🎨 Interface Style Cluely

Cette interface reproduit le design et les fonctionnalités de **Cluely.com** :

- **Overlay transparent et flottant** qui reste au-dessus de toutes les fenêtres
- **Design minimaliste et discret** avec thème sombre
- **Mise à jour en temps réel** via WebSocket
- **Aperçu de capture d'écran** pour voir ce que l'IA analyse
- **Déplaçable** - vous pouvez bouger l'overlay n'importe où
- **Minimisable** - réduire l'overlay en une barre compacte

## 🚀 Lancement rapide

### Option 1 : Script automatique (recommandé)

```bash
./start_web.sh
```

### Option 2 : Lancement manuel

```bash
pip install -r requirements.txt
python web_app.py
```

L'application démarre sur **http://localhost:5000**

## 📱 Deux interfaces disponibles

### 1️⃣ Dashboard Principal (http://localhost:5000)

Interface complète avec :
- ✅ Contrôles de démarrage/arrêt
- 📊 Statistiques en temps réel
- 📸 Aperçu des captures d'écran
- 📋 Historique complet des résultats
- ⚙️ Panneau de configuration

**Parfait pour** : Monitoring et configuration

### 2️⃣ Mode Overlay (http://localhost:5000/overlay)

Fenêtre flottante minimaliste :
- 🪟 Transparente et toujours visible
- 🎯 Affiche uniquement les réponses importantes
- 🖱️ Déplaçable partout sur l'écran
- 📌 Reste au-dessus de toutes les fenêtres
- 🔄 Mise à jour en temps réel

**Parfait pour** : Utilisation discrète pendant le travail

## 🎯 Comment l'utiliser

### Mode Dashboard

1. **Ouvrez** http://localhost:5000 dans votre navigateur
2. **Cliquez** sur "Démarrer" pour lancer la surveillance automatique
3. **Observez** les résultats s'afficher en temps réel
4. **Utilisez** "Scan Unique" pour analyser l'écran une fois

### Mode Overlay

1. **Dans le Dashboard**, cliquez sur "Mode Overlay"
2. **Une nouvelle fenêtre** s'ouvre avec l'overlay flottant
3. **Déplacez** l'overlay en le faisant glisser
4. **Minimisez** avec le bouton "─" pour réduire en barre
5. **Les réponses** s'affichent automatiquement en temps réel

## ⚡ Fonctionnalités

### Dashboard

| Fonctionnalité | Description |
|----------------|-------------|
| 🚀 Démarrer | Lance la surveillance continue (toutes les 3s) |
| ⏸️ Arrêter | Stoppe la surveillance |
| 📸 Scan Unique | Analyse l'écran immédiatement |
| 🪟 Mode Overlay | Ouvre l'overlay flottant |
| 🗑️ Effacer | Supprime tous les résultats |
| 📊 Stats | Compteur de questions et statut |

### Overlay

| Fonctionnalité | Description |
|----------------|-------------|
| 🖱️ Glisser-Déposer | Déplacez l'overlay n'importe où |
| ─ Minimiser | Réduit en petite barre |
| ✕ Fermer | Ferme l'overlay |
| 🔄 Auto-refresh | Mise à jour automatique |
| 📝 Derniers résultats | Affiche les 10 dernières réponses |

## 🎨 Design

### Palette de couleurs

- **Primaire** : #6366f1 (Indigo)
- **Secondaire** : #8b5cf6 (Violet)
- **Succès** : #10b981 (Vert)
- **Fond** : Thème sombre (#0f172a, #1e293b)
- **Texte** : Blanc cassé (#f1f5f9)

### Typography

- Police : **Inter** (Google Fonts)
- Style moderne et professionnel
- Poids variables (300-700)

### Effets

- **Blur backdrop** sur l'overlay
- **Animations fluides** (slide, fade, pulse)
- **Ombres portées** pour la profondeur
- **Transitions** douces sur tous les éléments

## 🔧 Configuration

Les paramètres se configurent dans `.env` :

```bash
# Intervalle de scan (secondes)
SCAN_INTERVAL=3.0

# Langue OCR
OCR_LANGUAGE=fra

# Clé API Anthropic (pour vraies réponses)
ANTHROPIC_API_KEY=votre_clé_ici
```

## 📡 API Endpoints

### REST API

```
GET  /                  - Dashboard principal
GET  /overlay          - Page overlay
GET  /api/status       - Statut de l'application
GET  /api/results      - Derniers résultats
POST /api/start        - Démarrer la surveillance
POST /api/stop         - Arrêter la surveillance
POST /api/process_once - Traiter l'écran une fois
```

### WebSocket

```
Event: connect         - Connexion établie
Event: disconnect      - Déconnexion
Event: new_results     - Nouveaux résultats disponibles
```

## 🖥️ Compatibilité

- ✅ Chrome / Edge (recommandé)
- ✅ Firefox
- ✅ Safari
- ✅ Opera
- ⚠️ IE non supporté

**Résolution minimale** : 1280x720

## 🐛 Dépannage

### L'overlay ne s'affiche pas
- Vérifiez que les popups ne sont pas bloquées
- Autorisez les fenêtres contextuelles pour localhost

### Pas de capture d'écran
- Normal dans un environnement serveur
- Fonctionne uniquement sur votre ordinateur local
- Assurez-vous que PIL/Pillow peut capturer l'écran

### WebSocket ne se connecte pas
- Vérifiez que Flask-SocketIO est installé
- Redémarrez l'application
- Vérifiez la console du navigateur (F12)

### Mode simulation uniquement
- Ajoutez votre `ANTHROPIC_API_KEY` dans `.env`
- Redémarrez l'application

## 📱 Screenshots

### Dashboard
```
┌─────────────────────────────────────────┐
│ 🤖 Auto-QA                              │
├─────────────────────────────────────────┤
│ ● En cours                              │
│ Questions: 12                           │
│ Intervalle: 3s                          │
│                                         │
│ [▶ Démarrer]  [⏸ Arrêter]              │
│ [📸 Scan]     [🪟 Overlay]             │
└─────────────────────────────────────────┘
```

### Overlay
```
┌──────────────────────┐
│ ● Connecté      ─  ✕ │
├──────────────────────┤
│ ❓ Question          │
│ Quelle est...?       │
│ ┃ Paris              │
└──────────────────────┘
```

## 🚀 Performance

- **Léger** : ~50 MB de RAM
- **Rapide** : Réponse < 500ms
- **Temps réel** : WebSocket avec latence < 100ms
- **Optimisé** : Limite de 50 résultats dans le dashboard

## 📄 Licence

À des fins éducatives uniquement.

## 🤝 Support

Pour des problèmes ou questions :
1. Vérifiez la console du navigateur (F12)
2. Consultez les logs du serveur
3. Relancez avec `python web_app.py`

---

**Enjoy ! 🎉**
