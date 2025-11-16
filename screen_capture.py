"""
Module de capture d'écran
"""

import logging
from PIL import ImageGrab, Image
from typing import Optional

logger = logging.getLogger(__name__)


class ScreenCapture:
    """Gère la capture d'écran"""

    def __init__(self):
        pass

    def capture(self, bbox: Optional[tuple] = None) -> Optional[Image.Image]:
        """
        Capture l'écran ou une région spécifique

        Args:
            bbox: Tuple (x1, y1, x2, y2) pour capturer une région spécifique
                  None pour capturer tout l'écran

        Returns:
            Image PIL ou None en cas d'erreur
        """
        try:
            screenshot = ImageGrab.grab(bbox=bbox)
            return screenshot
        except Exception as e:
            logger.error(f"Erreur lors de la capture d'écran: {e}")
            return None

    def capture_region(self, x: int, y: int, width: int, height: int) -> Optional[Image.Image]:
        """
        Capture une région spécifique de l'écran

        Args:
            x, y: Coordonnées du coin supérieur gauche
            width, height: Dimensions de la région

        Returns:
            Image PIL ou None en cas d'erreur
        """
        bbox = (x, y, x + width, y + height)
        return self.capture(bbox)

    def save_screenshot(self, image: Image.Image, filename: str) -> bool:
        """
        Sauvegarde une capture d'écran

        Args:
            image: Image PIL à sauvegarder
            filename: Nom du fichier de destination

        Returns:
            True si succès, False sinon
        """
        try:
            image.save(filename)
            logger.info(f"Capture d'écran sauvegardée: {filename}")
            return True
        except Exception as e:
            logger.error(f"Erreur lors de la sauvegarde: {e}")
            return False
