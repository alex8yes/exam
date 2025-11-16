"""
Module d'analyse de questions et textes à trou
"""

import re
import logging
from typing import List, Dict

logger = logging.getLogger(__name__)


class QuestionAnalyzer:
    """Analyse le texte pour identifier les questions et textes à trou"""

    def __init__(self):
        # Patterns pour détecter les questions
        self.question_patterns = [
            r'[^.!?]*\?',  # Phrases se terminant par ?
            r'(?:Quelle?|Qui|Quand|Où|Comment|Pourquoi|Combien)[^.!?]*\?',
            r'(?:What|Who|When|Where|How|Why|Which)[^.!?]*\?',
            r'\d+[\.)]\s*[A-ZÀ-Ü][^.!?]*\?',  # Questions numérotées
        ]

        # Patterns pour les textes à trou
        self.fill_blank_patterns = [
            r'[^.!?]*_{2,}[^.!?]*',  # Texte avec ___
            r'[^.!?]*\[[^\]]*\][^.!?]*',  # Texte avec [...]
            r'[^.!?]*\([^)]*\.\.\.[^)]*\)[^.!?]*',  # Texte avec (...)
            r'[^.!?]*\{[^}]*\}[^.!?]*',  # Texte avec {...}
        ]

    def find_questions(self, text: str) -> List[str]:
        """
        Trouve toutes les questions dans le texte

        Args:
            text: Texte à analyser

        Returns:
            Liste des questions trouvées
        """
        questions = []

        for pattern in self.question_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE | re.MULTILINE)
            for match in matches:
                question = match.strip()
                if question and len(question) > 5:  # Filtre les faux positifs
                    if question not in questions:
                        questions.append(question)

        return questions

    def find_fill_blanks(self, text: str) -> List[Dict[str, str]]:
        """
        Trouve tous les textes à trou dans le texte

        Args:
            text: Texte à analyser

        Returns:
            Liste de dictionnaires avec le contexte et l'emplacement du trou
        """
        fill_blanks = []

        for pattern in self.fill_blank_patterns:
            matches = re.finditer(pattern, text, re.MULTILINE)
            for match in matches:
                blank_text = match.group().strip()
                if blank_text and len(blank_text) > 3:
                    # Identifie le type de marqueur
                    blank_type = self._identify_blank_type(blank_text)

                    fill_blanks.append({
                        'text': blank_text,
                        'type': blank_type,
                        'context': self._extract_context(text, match.start(), match.end())
                    })

        return fill_blanks

    def _identify_blank_type(self, text: str) -> str:
        """Identifie le type de marqueur de trou"""
        if '___' in text or '__' in text:
            return 'underscore'
        elif '[' in text and ']' in text:
            return 'bracket'
        elif '...' in text:
            return 'ellipsis'
        elif '{' in text and '}' in text:
            return 'brace'
        return 'unknown'

    def _extract_context(self, text: str, start: int, end: int, window: int = 50) -> str:
        """Extrait le contexte autour d'un texte à trou"""
        context_start = max(0, start - window)
        context_end = min(len(text), end + window)
        return text[context_start:context_end].strip()

    def is_multiple_choice(self, text: str) -> bool:
        """
        Détecte si une question est à choix multiples

        Args:
            text: Texte de la question

        Returns:
            True si c'est un QCM
        """
        # Cherche des patterns de choix multiples
        patterns = [
            r'[A-D][\.)]\s*[^.!?]+',  # A) réponse
            r'\([A-D]\)\s*[^.!?]+',   # (A) réponse
            r'[①-④]\s*[^.!?]+',       # ① réponse
        ]

        for pattern in patterns:
            if re.search(pattern, text):
                return True

        return False

    def extract_choices(self, text: str) -> List[str]:
        """
        Extrait les choix d'une question à choix multiples

        Args:
            text: Texte contenant les choix

        Returns:
            Liste des choix
        """
        choices = []

        # Pattern pour A) B) C) D)
        pattern1 = r'([A-D][\.)]\s*[^A-D]+?)(?=[A-D][\.)]|$)'
        matches1 = re.findall(pattern1, text)
        if matches1:
            return [m.strip() for m in matches1]

        # Pattern pour (A) (B) (C) (D)
        pattern2 = r'(\([A-D]\)\s*[^(]+?)(?=\([A-D]\)|$)'
        matches2 = re.findall(pattern2, text)
        if matches2:
            return [m.strip() for m in matches2]

        return choices
