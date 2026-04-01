import json

class Fact:
    def __init__(self, name, value, description=""):
        self.name = name
        self.value = value
        self.description = description

    def __repr__(self):
        return f"Fact({self.name}={self.value})"

class Rule:
    def __init__(self, id, conditions, conclusions, confidence=1.0, description=""):
        """
        :param id: Unique identifier
        :param conditions: Dict of {fact_name: required_value}
        :param conclusions: Dict of {fact_name: new_value} or diagnosis string
        :param confidence: Scoring/Confidence level (0.0 to 1.0)
        """
        self.id = id
        self.conditions = conditions
        self.conclusions = conclusions
        self.confidence = confidence
        self.description = description

    def matches(self, facts):
        for name, value in self.conditions.items():
            if name not in facts or facts[name] != value:
                return False
        return True

    def __repr__(self):
        return f"Rule({self.id}: IF {self.conditions} THEN {self.conclusions})"

def get_base_rules():
    return [
        # Slow Computer Examples
        Rule(
            id="R1",
            conditions={"computer_slow": True, "disk_full": True},
            conclusions={"diagnosis": "Libérer de l'espace disque.", "problem_type": "Matériel/Logiciel"},
            confidence=0.9,
            description="Le disque dur est presque plein, ce qui ralentit le système."
        ),
        Rule(
            id="R2",
            conditions={"computer_slow": True, "many_startup_apps": True},
            conclusions={"diagnosis": "Désactiver les applications au démarrage.", "problem_type": "Logiciel"},
            confidence=0.8,
            description="Trop d'applications se lancent au démarrage."
        ),
        
        # Boot Issues
        Rule(
            id="R3",
            conditions={"no_boot": True, "no_lights": True},
            conclusions={"diagnosis": "Problème d'alimentation. Vérifiez le câble et le bloc d'alim.", "problem_type": "Matériel"},
            confidence=0.95,
            description="L'ordinateur ne reçoit pas de courant."
        ),
        Rule(
            id="R4",
            conditions={"no_boot": True, "strange_noise": True},
            conclusions={"diagnosis": "Panne de disque dur (mécanique) ou ventilateur bloqué.", "problem_type": "Matériel"},
            confidence=0.7,
            description="Bruit anormal lors du démarrage."
        ),

        # Internet Issues
        Rule(
            id="R5",
            conditions={"no_internet": True, "wifi_off": True},
            conclusions={"diagnosis": "Activer le module Wi-Fi.", "problem_type": "Réseau"},
            confidence=1.0,
            description="Le Wi-Fi est désactivé matériellement ou logiciellement."
        ),
        Rule(
            id="R6",
            conditions={"no_internet": True, "dns_error": True},
            conclusions={"diagnosis": "Réinitialiser les paramètres DNS ou le cache réseau.", "problem_type": "Réseau"},
            confidence=0.85,
            description="Erreur de résolution DNS."
        ),

        # Black Screen
        Rule(
            id="R7",
            conditions={"black_screen": True, "external_monitor_works": True},
            conclusions={"diagnosis": "Écran de l'ordinateur portable défectueux ou nappe déconnectée.", "problem_type": "Matériel"},
            confidence=0.9,
            description="L'affichage fonctionne sur un écran externe mais pas en interne."
        ),

        # Overheating
        Rule(
            id="R8",
            conditions={"overheating": True, "loud_fan": True},
            conclusions={"diagnosis": "Nettoyer les ventilateurs et bouches d'aération.", "problem_type": "Matériel"},
            confidence=0.8,
            description="Le système chauffe et les ventilateurs tournent à fond."
        ),

        # Virus / Malware
        Rule(
            id="R9",
            conditions={"strange_popups": True, "performance_drop": True},
            conclusions={"diagnosis": "Infection probable par un malware. Lancer un scan complet.", "problem_type": "Sécurité"},
            confidence=0.9,
            description="Pop-ups publicitaires et ralentissement soudain."
        )
    ]

def get_questions():
    """Returns a list of questions to ask to collect facts."""
    return [
        {"fact": "computer_slow", "text": "L'ordinateur est-il lent ? (oui/non)", "type": "bool"},
        {"fact": "disk_full", "text": "Le disque dur est-il presque plein ? (oui/non)", "type": "bool"},
        {"fact": "many_startup_apps", "text": "Avez-vous beaucoup de programmes qui se lancent au démarrage ? (oui/non)", "type": "bool"},
        {"fact": "no_boot", "text": "L'ordinateur refuse-t-il de s'allumer ? (oui/non)", "type": "bool"},
        {"fact": "no_lights", "text": "Y a-t-il aucun voyant allumé sur l'ordinateur ? (oui/non)", "type": "bool"},
        {"fact": "strange_noise", "text": "Entendez-vous un bruit inhabituel ? (oui/non)", "type": "bool"},
        {"fact": "no_internet", "text": "Avez-vous des problèmes de connexion internet ? (oui/non)", "type": "bool"},
        {"fact": "wifi_off", "text": "Le bouton ou l'option Wi-Fi est-il désactivé ? (oui/non)", "type": "bool"},
        {"fact": "dns_error", "text": "Voyez-vous des erreurs de type 'DNS Server not responding' ? (oui/non)", "type": "bool"},
        {"fact": "black_screen", "text": "L'écran reste-t-il noir ? (oui/non)", "type": "bool"},
        {"fact": "external_monitor_works", "text": "L'affichage fonctionne-t-il sur un écran externe ? (oui/non)", "type": "bool"},
        {"fact": "overheating", "text": "L'ordinateur est-il anormalement chaud ? (oui/non)", "type": "bool"},
        {"fact": "loud_fan", "text": "Le ventilateur fait-il beaucoup de bruit ? (oui/non)", "type": "bool"},
        {"fact": "strange_popups", "text": "Voyez-vous des fenêtres publicitaires suspectes s'ouvrir ? (oui/non)", "type": "bool"},
        {"fact": "performance_drop", "text": "Avez-vous remarqué une chute soudaine de performance ? (oui/non)", "type": "bool"},
    ]
