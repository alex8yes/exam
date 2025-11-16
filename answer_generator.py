"""
Module de génération de réponses avec IA
"""

import logging
import os
from typing import Optional
import anthropic

logger = logging.getLogger(__name__)


class AnswerGenerator:
    """Génère des réponses aux questions en utilisant Claude AI"""

    def __init__(self, config):
        """
        Initialise le générateur de réponses

        Args:
            config: Configuration de l'application
        """
        self.config = config
        self.api_key = os.getenv('ANTHROPIC_API_KEY', '')

        if not self.api_key:
            logger.warning("ANTHROPIC_API_KEY non définie - mode simulation activé")
            self.client = None
        else:
            try:
                self.client = anthropic.Anthropic(api_key=self.api_key)
                logger.info("Client Claude AI initialisé")
            except Exception as e:
                logger.error(f"Erreur lors de l'initialisation de Claude AI: {e}")
                self.client = None

    def generate_answer(self, question: str) -> str:
        """
        Génère une réponse à une question

        Args:
            question: Question à répondre

        Returns:
            Réponse générée
        """
        if not self.client:
            return self._simulate_answer(question)

        try:
            message = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=500,
                temperature=0.7,
                messages=[
                    {
                        "role": "user",
                        "content": f"""Réponds à cette question de manière concise et précise:

{question}

Donne uniquement la réponse, sans explications supplémentaires sauf si nécessaire."""
                    }
                ]
            )

            answer = message.content[0].text.strip()
            return answer

        except Exception as e:
            logger.error(f"Erreur lors de la génération de réponse: {e}")
            return f"Erreur: {str(e)}"

    def generate_fill_blank_answer(self, blank_info: dict) -> str:
        """
        Génère une réponse pour un texte à trou

        Args:
            blank_info: Dictionnaire avec les infos du texte à trou

        Returns:
            Réponse pour remplir le trou
        """
        if not self.client:
            return self._simulate_fill_blank(blank_info)

        try:
            text = blank_info.get('text', '')
            context = blank_info.get('context', '')

            message = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=200,
                temperature=0.7,
                messages=[
                    {
                        "role": "user",
                        "content": f"""Complète le texte à trou suivant:

{text}

Contexte: {context}

Donne uniquement le(s) mot(s) manquant(s), sans explications."""
                    }
                ]
            )

            answer = message.content[0].text.strip()
            return answer

        except Exception as e:
            logger.error(f"Erreur lors de la génération de réponse: {e}")
            return f"Erreur: {str(e)}"

    def generate_multiple_choice_answer(self, question: str, choices: list) -> str:
        """
        Génère une réponse pour une question à choix multiples

        Args:
            question: Question posée
            choices: Liste des choix possibles

        Returns:
            Meilleur choix avec explication
        """
        if not self.client:
            return self._simulate_mcq_answer(question, choices)

        try:
            choices_text = "\n".join(choices)

            message = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=300,
                temperature=0.7,
                messages=[
                    {
                        "role": "user",
                        "content": f"""Question à choix multiples:

{question}

Choix:
{choices_text}

Quelle est la meilleure réponse ? Indique la lettre et explique brièvement pourquoi."""
                    }
                ]
            )

            answer = message.content[0].text.strip()
            return answer

        except Exception as e:
            logger.error(f"Erreur lors de la génération de réponse: {e}")
            return f"Erreur: {str(e)}"

    def _simulate_answer(self, question: str) -> str:
        """Simule une réponse (mode sans API)"""
        return f"[MODE SIMULATION] Réponse à: {question[:50]}..."

    def _simulate_fill_blank(self, blank_info: dict) -> str:
        """Simule une réponse pour texte à trou (mode sans API)"""
        return f"[MODE SIMULATION] Mot(s) manquant(s) pour: {blank_info.get('text', '')[:50]}..."

    def _simulate_mcq_answer(self, question: str, choices: list) -> str:
        """Simule une réponse QCM (mode sans API)"""
        return f"[MODE SIMULATION] Choix suggéré pour: {question[:50]}..."
