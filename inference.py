from rules import Rule, Fact

class InferenceEngine:
    def __init__(self, rules):
        self.rules = rules
        self.facts = {}

    def add_fact(self, name, value):
        self.facts[name] = value

    def clear_facts(self):
        self.facts = {}

    def infer(self):
        """
        Performs forward chaining to find matching rules.
        Returns a list of matching rules sorted by confidence.
        """
        matched_rules = []
        for rule in self.rules:
            if rule.matches(self.facts):
                matched_rules.append(rule)
        
        # Sort by confidence descending
        matched_rules.sort(key=lambda x: x.confidence, reverse=True)
        return matched_rules

    def get_missing_facts(self, questions):
        """
        Identifies which facts are still needed to evaluate rules.
        In a real expert system, this could be more dynamic.
        Here we just return questions for facts we don't have yet.
        """
        needed = []
        for q in questions:
            if q['fact'] not in self.facts:
                needed.append(q)
        return needed
