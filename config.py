"""
Configuration de l'application
"""

import os


class Config:
    """Configuration centralisée de l'application"""

    def __init__(self):
        # Intervalle de scan en secondes
        self.scan_interval = float(os.getenv('SCAN_INTERVAL', '3.0'))

        # Langue OCR
        self.ocr_language = os.getenv('OCR_LANGUAGE', 'fra')

        # Modèle Claude à utiliser
        self.claude_model = os.getenv('CLAUDE_MODEL', 'claude-3-5-sonnet-20241022')

        # Niveau de log
        self.log_level = os.getenv('LOG_LEVEL', 'INFO')

        # Sauvegarde des captures d'écran
        self.save_screenshots = os.getenv('SAVE_SCREENSHOTS', 'false').lower() == 'true'
        self.screenshot_dir = os.getenv('SCREENSHOT_DIR', './screenshots')

        # Confiance minimum OCR (0-100)
        self.min_ocr_confidence = int(os.getenv('MIN_OCR_CONFIDENCE', '60'))

        # Région de capture (optionnel)
        # Format: "x,y,width,height" ou vide pour tout l'écran
        region = os.getenv('CAPTURE_REGION', '')
        if region:
            try:
                parts = [int(x) for x in region.split(',')]
                if len(parts) == 4:
                    self.capture_region = tuple(parts)
                else:
                    self.capture_region = None
            except:
                self.capture_region = None
        else:
            self.capture_region = None

    def __repr__(self):
        return f"""Config(
    scan_interval={self.scan_interval},
    ocr_language={self.ocr_language},
    claude_model={self.claude_model},
    log_level={self.log_level},
    save_screenshots={self.save_screenshots},
    min_ocr_confidence={self.min_ocr_confidence}
)"""
