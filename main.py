#!/usr/bin/env python3
"""
Application de réponse automatique aux questions et textes à trou
Détecte automatiquement les questions sur l'écran et y répond
"""

import time
import threading
from typing import Optional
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


class AutoQAApp:
    """Application principale de réponse automatique"""

    def __init__(self):
        self.config = Config()
        self.screen_capture = ScreenCapture()
        self.text_detector = TextDetector()
        self.question_analyzer = QuestionAnalyzer()
        self.answer_generator = AnswerGenerator(self.config)

        self.running = False
        self.monitor_thread: Optional[threading.Thread] = None
        self.last_detected_text = ""

    def process_screen(self):
        """Capture et analyse l'écran pour détecter et répondre aux questions"""
        try:
            # Capture l'écran
            screenshot = self.screen_capture.capture()
            if screenshot is None:
                return

            # Détecte le texte avec OCR
            detected_text = self.text_detector.extract_text(screenshot)
            if not detected_text or detected_text == self.last_detected_text:
                return

            self.last_detected_text = detected_text
            logger.info(f"Texte détecté: {detected_text[:100]}...")

            # Analyse les questions et textes à trou
            questions = self.question_analyzer.find_questions(detected_text)
            fill_blanks = self.question_analyzer.find_fill_blanks(detected_text)

            if questions:
                logger.info(f"Trouvé {len(questions)} question(s)")
                for i, question in enumerate(questions, 1):
                    answer = self.answer_generator.generate_answer(question)
                    logger.info(f"\nQuestion {i}: {question}")
                    logger.info(f"Réponse: {answer}\n")

            if fill_blanks:
                logger.info(f"Trouvé {len(fill_blanks)} texte(s) à trou")
                for i, blank in enumerate(fill_blanks, 1):
                    answer = self.answer_generator.generate_fill_blank_answer(blank)
                    logger.info(f"\nTexte à trou {i}: {blank}")
                    logger.info(f"Réponse: {answer}\n")

        except Exception as e:
            logger.error(f"Erreur lors du traitement: {e}")

    def monitor_loop(self):
        """Boucle de surveillance continue"""
        logger.info("Surveillance de l'écran démarrée...")
        logger.info(f"Intervalle de scan: {self.config.scan_interval} secondes")

        while self.running:
            self.process_screen()
            time.sleep(self.config.scan_interval)

    def start(self):
        """Démarre la surveillance automatique"""
        if self.running:
            logger.warning("L'application est déjà en cours d'exécution")
            return

        self.running = True
        self.monitor_thread = threading.Thread(target=self.monitor_loop, daemon=True)
        self.monitor_thread.start()
        logger.info("Application démarrée - Surveillance automatique activée")

    def stop(self):
        """Arrête la surveillance"""
        self.running = False
        if self.monitor_thread:
            self.monitor_thread.join(timeout=5)
        logger.info("Application arrêtée")

    def process_once(self):
        """Traite l'écran une seule fois (mode manuel)"""
        logger.info("Traitement unique de l'écran...")
        self.process_screen()


def main():
    """Point d'entrée principal"""
    import sys

    app = AutoQAApp()

    # Mode de fonctionnement
    if len(sys.argv) > 1 and sys.argv[1] == "--once":
        # Mode unique: traite l'écran une fois
        app.process_once()
    else:
        # Mode automatique: surveillance continue
        app.start()

        try:
            # Garde l'application en vie
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            logger.info("\nArrêt demandé par l'utilisateur")
            app.stop()


if __name__ == "__main__":
    main()
