"""
Module de détection de texte avec OCR
"""

import logging
from PIL import Image
from typing import Optional
import pytesseract

logger = logging.getLogger(__name__)


class TextDetector:
    """Détecte et extrait le texte des images avec OCR"""

    def __init__(self, lang: str = 'fra'):
        """
        Initialise le détecteur de texte

        Args:
            lang: Langue pour l'OCR ('fra' pour français, 'eng' pour anglais)
        """
        self.lang = lang

    def extract_text(self, image: Image.Image) -> str:
        """
        Extrait le texte d'une image

        Args:
            image: Image PIL

        Returns:
            Texte extrait
        """
        try:
            # Configuration pour améliorer la détection
            custom_config = r'--oem 3 --psm 6'

            # Extrait le texte
            text = pytesseract.image_to_string(
                image,
                lang=self.lang,
                config=custom_config
            )

            return text.strip()
        except Exception as e:
            logger.error(f"Erreur lors de l'extraction du texte: {e}")
            return ""

    def extract_text_with_confidence(self, image: Image.Image) -> list:
        """
        Extrait le texte avec les scores de confiance

        Args:
            image: Image PIL

        Returns:
            Liste de dictionnaires avec le texte et la confiance
        """
        try:
            data = pytesseract.image_to_data(
                image,
                lang=self.lang,
                output_type=pytesseract.Output.DICT
            )

            results = []
            n_boxes = len(data['text'])
            for i in range(n_boxes):
                if int(data['conf'][i]) > 0:
                    results.append({
                        'text': data['text'][i],
                        'confidence': int(data['conf'][i]),
                        'x': data['left'][i],
                        'y': data['top'][i],
                        'width': data['width'][i],
                        'height': data['height'][i]
                    })

            return results
        except Exception as e:
            logger.error(f"Erreur lors de l'extraction avec confiance: {e}")
            return []

    def set_language(self, lang: str):
        """Change la langue de l'OCR"""
        self.lang = lang
        logger.info(f"Langue OCR changée en: {lang}")
