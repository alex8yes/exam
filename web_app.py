#!/usr/bin/env python3
"""
Interface web pour Auto-QA - Style Cluely
Application Flask avec overlay transparent et temps réel
"""

from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO, emit
import threading
import time
import base64
from io import BytesIO
from screen_capture import ScreenCapture
from text_detector import TextDetector
from question_analyzer import QuestionAnalyzer
from answer_generator import AnswerGenerator
from config import Config
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.config['SECRET_KEY'] = 'auto-qa-secret-key-2024'
socketio = SocketIO(app, cors_allowed_origins="*")

# Instances globales
config = Config()
screen_capture = ScreenCapture()
text_detector = TextDetector()
question_analyzer = QuestionAnalyzer()
answer_generator = AnswerGenerator(config)

# État de l'application
app_state = {
    'running': False,
    'last_screenshot': None,
    'last_text': '',
    'current_questions': [],
    'current_answers': []
}


def process_screen_continuous():
    """Boucle de traitement continu pour la détection"""
    logger.info("Démarrage de la surveillance automatique...")

    while app_state['running']:
        try:
            # Capture d'écran
            screenshot = screen_capture.capture()
            if screenshot is None:
                time.sleep(config.scan_interval)
                continue

            # Convertir en base64 pour affichage web
            buffered = BytesIO()
            screenshot.save(buffered, format="PNG")
            img_str = base64.b64encode(buffered.getvalue()).decode()
            app_state['last_screenshot'] = img_str

            # Détection de texte
            detected_text = text_detector.extract_text(screenshot)

            if detected_text and detected_text != app_state['last_text']:
                app_state['last_text'] = detected_text

                # Analyse des questions et textes à trou
                questions = question_analyzer.find_questions(detected_text)
                fill_blanks = question_analyzer.find_fill_blanks(detected_text)

                results = []

                # Traiter les questions
                for question in questions:
                    answer = answer_generator.generate_answer(question)
                    results.append({
                        'type': 'question',
                        'content': question,
                        'answer': answer,
                        'timestamp': time.time()
                    })

                # Traiter les textes à trou
                for blank in fill_blanks:
                    answer = answer_generator.generate_fill_blank_answer(blank)
                    results.append({
                        'type': 'fill_blank',
                        'content': blank['text'],
                        'answer': answer,
                        'timestamp': time.time()
                    })

                if results:
                    app_state['current_questions'] = questions + [b['text'] for b in fill_blanks]
                    app_state['current_answers'] = results

                    # Envoyer via WebSocket
                    socketio.emit('new_results', {
                        'results': results,
                        'screenshot': img_str
                    })

                    logger.info(f"Trouvé {len(results)} question(s)/texte(s) à trou")

            time.sleep(config.scan_interval)

        except Exception as e:
            logger.error(f"Erreur dans le traitement: {e}")
            time.sleep(config.scan_interval)


@app.route('/')
def index():
    """Page d'accueil avec l'overlay"""
    return render_template('index.html')


@app.route('/overlay')
def overlay():
    """Page overlay transparente"""
    return render_template('overlay.html')


@app.route('/api/status')
def get_status():
    """Obtenir le statut de l'application"""
    return jsonify({
        'running': app_state['running'],
        'last_text': app_state['last_text'][:100] if app_state['last_text'] else '',
        'questions_count': len(app_state['current_questions']),
        'scan_interval': config.scan_interval
    })


@app.route('/api/results')
def get_results():
    """Obtenir les derniers résultats"""
    return jsonify({
        'results': app_state['current_answers'],
        'screenshot': app_state['last_screenshot']
    })


@app.route('/api/start', methods=['POST'])
def start_monitoring():
    """Démarrer la surveillance"""
    if not app_state['running']:
        app_state['running'] = True
        thread = threading.Thread(target=process_screen_continuous, daemon=True)
        thread.start()
        return jsonify({'status': 'started', 'message': 'Surveillance démarrée'})
    return jsonify({'status': 'already_running', 'message': 'Déjà en cours'})


@app.route('/api/stop', methods=['POST'])
def stop_monitoring():
    """Arrêter la surveillance"""
    app_state['running'] = False
    return jsonify({'status': 'stopped', 'message': 'Surveillance arrêtée'})


@app.route('/api/process_once', methods=['POST'])
def process_once():
    """Traiter l'écran une seule fois"""
    try:
        screenshot = screen_capture.capture()
        if screenshot is None:
            return jsonify({'error': 'Impossible de capturer l\'écran'}), 500

        # Convertir en base64
        buffered = BytesIO()
        screenshot.save(buffered, format="PNG")
        img_str = base64.b64encode(buffered.getvalue()).decode()

        # Détection de texte
        detected_text = text_detector.extract_text(screenshot)

        if not detected_text:
            return jsonify({
                'screenshot': img_str,
                'text': '',
                'results': []
            })

        # Analyse
        questions = question_analyzer.find_questions(detected_text)
        fill_blanks = question_analyzer.find_fill_blanks(detected_text)

        results = []

        for question in questions:
            answer = answer_generator.generate_answer(question)
            results.append({
                'type': 'question',
                'content': question,
                'answer': answer
            })

        for blank in fill_blanks:
            answer = answer_generator.generate_fill_blank_answer(blank)
            results.append({
                'type': 'fill_blank',
                'content': blank['text'],
                'answer': answer
            })

        return jsonify({
            'screenshot': img_str,
            'text': detected_text,
            'results': results
        })

    except Exception as e:
        logger.error(f"Erreur: {e}")
        return jsonify({'error': str(e)}), 500


@socketio.on('connect')
def handle_connect():
    """Gestion de la connexion WebSocket"""
    logger.info('Client connecté')
    emit('connected', {'status': 'connected'})


@socketio.on('disconnect')
def handle_disconnect():
    """Gestion de la déconnexion WebSocket"""
    logger.info('Client déconnecté')


def main():
    """Point d'entrée"""
    import sys

    port = 5000
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except:
            pass

    logger.info(f"Démarrage de l'interface web sur http://localhost:{port}")
    logger.info("Ouvrez votre navigateur et accédez à l'URL ci-dessus")

    socketio.run(app, host='0.0.0.0', port=port, debug=False)


if __name__ == '__main__':
    main()
