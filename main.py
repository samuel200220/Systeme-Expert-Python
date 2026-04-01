import sys
import argparse
import logging
from rules import get_base_rules
from inference import InferenceEngine
from database import Database
from interface import ConsoleInterface

# Configure Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("expert_system.log"),
        logging.StreamHandler(sys.stdout)
    ]
)

def main():
    parser = argparse.ArgumentParser(description="Système Expert de Maintenance Informatique")
    parser.add_argument("--gui", action="store_true", help="Lancer l'interface graphique Tkinter")
    parser.add_argument("--history", action="store_true", help="Afficher l'historique des diagnostics")
    args = parser.parse_args()

    # Initialize components
    db = Database()
    rules = get_base_rules()
    engine = InferenceEngine(rules)

    if args.history:
        history = db.get_history()
        print("\n--- Historique des Diagnostics ---")
        for h in history:
            print(f"[{h[1]}] {h[5]}: {h[3]} (Score: {h[4]})")
        return

    if args.gui:
        try:
            from gui import ModernGUI
            logging.info("Démarrage de l'interface graphique...")
            app = ModernGUI(engine, db)
            app.run()
        except Exception as e:
            logging.error(f"Erreur lors du lancement de la GUI : {e}")
            print("Impossible de lancer la GUI. Passage en mode console.")
            ui = ConsoleInterface(engine, db)
            ui.start()
    else:
        logging.info("Démarrage de l'interface console...")
        ui = ConsoleInterface(engine, db)
        ui.start()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgramme arrêté par l'utilisateur.")
    except Exception as e:
        logging.critical(f"Erreur fatale : {e}")
        print(f"Une erreur critique est survenue. Consultez expert_system.log.")
