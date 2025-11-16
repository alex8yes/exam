#!/usr/bin/env python3
"""
Script de démonstration pour tester les composants
"""

from screen_capture import ScreenCapture
from text_detector import TextDetector
from question_analyzer import QuestionAnalyzer
from answer_generator import AnswerGenerator
from config import Config


def test_question_analyzer():
    """Teste l'analyseur de questions"""
    print("=== Test Analyseur de Questions ===\n")

    analyzer = QuestionAnalyzer()

    # Test avec questions
    test_text = """
    1. Quelle est la capitale de la France ?
    2. Comment fonctionne la photosynthèse ?

    What is the meaning of life?

    La __________ est essentielle à la vie.
    Le processus de [...] permet aux plantes de produire de l'énergie.
    """

    print("Texte de test:")
    print(test_text)
    print("\n" + "="*50 + "\n")

    # Détection de questions
    questions = analyzer.find_questions(test_text)
    print(f"Questions trouvées: {len(questions)}")
    for i, q in enumerate(questions, 1):
        print(f"  {i}. {q}")

    print("\n" + "="*50 + "\n")

    # Détection de textes à trou
    fill_blanks = analyzer.find_fill_blanks(test_text)
    print(f"Textes à trou trouvés: {len(fill_blanks)}")
    for i, fb in enumerate(fill_blanks, 1):
        print(f"  {i}. {fb['text']} (type: {fb['type']})")

    print("\n" + "="*50 + "\n")


def test_multiple_choice():
    """Teste la détection de QCM"""
    print("=== Test Questions à Choix Multiples ===\n")

    analyzer = QuestionAnalyzer()

    qcm_text = """
    Quel est le plus grand océan du monde ?
    A) Océan Atlantique
    B) Océan Pacifique
    C) Océan Indien
    D) Océan Arctique
    """

    print("QCM de test:")
    print(qcm_text)
    print("\n" + "="*50 + "\n")

    is_mcq = analyzer.is_multiple_choice(qcm_text)
    print(f"Est un QCM: {is_mcq}")

    if is_mcq:
        choices = analyzer.extract_choices(qcm_text)
        print(f"\nChoix trouvés: {len(choices)}")
        for choice in choices:
            print(f"  - {choice}")

    print("\n" + "="*50 + "\n")


def test_answer_generator():
    """Teste le générateur de réponses"""
    print("=== Test Générateur de Réponses ===\n")

    config = Config()
    generator = AnswerGenerator(config)

    # Test question simple
    question = "Quelle est la capitale de la France ?"
    print(f"Question: {question}")
    answer = generator.generate_answer(question)
    print(f"Réponse: {answer}")

    print("\n" + "="*50 + "\n")

    # Test texte à trou
    blank_info = {
        'text': 'La __________ est essentielle à la vie.',
        'type': 'underscore',
        'context': 'Dans le corps humain, la __________ est essentielle à la vie.'
    }
    print(f"Texte à trou: {blank_info['text']}")
    answer = generator.generate_fill_blank_answer(blank_info)
    print(f"Réponse: {answer}")

    print("\n" + "="*50 + "\n")


def main():
    """Point d'entrée"""
    print("\n" + "="*60)
    print(" "*15 + "DÉMONSTRATION AUTO-QA")
    print("="*60 + "\n")

    try:
        test_question_analyzer()
        test_multiple_choice()
        test_answer_generator()

        print("✅ Tous les tests sont terminés !\n")

    except Exception as e:
        print(f"❌ Erreur: {e}\n")


if __name__ == "__main__":
    main()
