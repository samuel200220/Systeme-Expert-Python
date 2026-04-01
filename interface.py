from rules import get_questions
from inference import InferenceEngine
from database import Database

class ConsoleInterface:
    def __init__(self, engine, db):
        self.engine = engine
        self.db = db

    def start(self):
        print("="*60)
        print("SYSTÈME EXPERT : DIAGNOSTIC DE MAINTENANCE INFORMATIQUE")
        print("="*60)
        print("Veuillez répondre par 'oui' (o/y) or 'non' (n).")
        
        questions = get_questions()
        user_answers = {}

        for q in questions:
            while True:
                response = input(f"{q['text']} ").lower().strip()
                if response in ['oui', 'o', 'y', 'yes']:
                    val = True
                    break
                elif response in ['non', 'n', 'no']:
                    val = False
                    break
                else:
                    print("Réponse invalide. Veuillez répondre par 'oui' ou 'non'.")
            
            user_answers[q['fact']] = val
            self.engine.add_fact(q['fact'], val)

        print("\nAnalyse en cours...")
        results = self.engine.infer()

        if not results:
            print("\nAucun diagnostic précis trouvé avec ces informations.")
            print("Essayez d'être plus spécifique ou contactez un technicien.")
        else:
            print(f"\n{len(results)} solution(s) trouvée(s) :\n")
            for i, rule in enumerate(results, 1):
                diagnosis = rule.conclusions.get("diagnosis", "Solution inconnue")
                p_type = rule.conclusions.get("problem_type", "Général")
                print(f"{i}. [{p_type}] {diagnosis}")
                print(f"   Confiance : {rule.confidence*100}%")
                print(f"   Description : {rule.description}\n")

                # Save the primary result to history
                if i == 1:
                    self.db.save_diagnostic(user_answers, diagnosis, rule.confidence, p_type)

        print("="*60)
        print("Merci d'avoir utilisé le système expert.")
        print("="*60)
