from dataclasses import dataclass

@dataclass
class Rule:
    name: str
    conditions: set
    conclusion: str
    explanation: str = ""

    def is_satisfied(self, known_facts: set) -> bool:
        return self.conditions.issubset(known_facts)

RULES = [
    Rule("R1", {"fever", "cough"}, "flu_suspected",
         "Fever and cough together suggest a possible flu."),
    Rule("R2", {"flu_suspected", "body_ache"}, "flu_likely",
         "Flu suspicion combined with body ache raises confidence."),
    Rule("R3", {"cough", "shortness_of_breath"}, "respiratory_concern",
         "Cough with shortness of breath indicates a respiratory concern."),
    Rule("R4", {"respiratory_concern", "chest_pain"}, "see_doctor_urgent",
         "Respiratory concern plus chest pain is urgent."),
]
GOAL_FACTS = {
    "flu_suspected", "flu_likely",
    "respiratory_concern", "see_doctor_urgent",
}
ALL_SYMPTOMS = sorted({
    "fever", "cough", "body_ache", "shortness_of_breath", "chest_pain"
})

def get_user_facts() -> set:
    print("Avaible symptoms:")
    for i, symptom in enumerate(ALL_SYMPTOMS, 1):
        print(f'{i}. {symptom}')

    raw = input("Enter symptom numbers separated by commas (e.g. 1,3): ")
    chosen = set()
    for token in raw.split(","):
        token = token.strip()
        if token.isdigit():
            index = int(token) - 1
            if 0 <= index < len(ALL_SYMPTOMS):
                chosen.add(ALL_SYMPTOMS[index])
    return chosen
def run_forward_chaining(initial_facts: set, rules: list) -> set:
    known_facts = set(initial_facts)
    changed = True
    while changed:
        changed = False
        for rule in rules:
            if rule.conclusion in known_facts:
                continue
            if rule.is_satisfied(known_facts):
                known_facts.add(rule.conclusion)
                print(f'{rule.name} fired -> {rule.conclusion} ({rule.explanation})')
                changed = True
    return known_facts

def get_diagnoses(known_facts: set) -> set:
    return known_facts.intersection(GOAL_FACTS)


def main():
    print("Rule-Based Expert System: Symptom Checker")

    facts = get_user_facts()
    if not facts:
        print("No symptoms selected")
        return
    print("\n Reasoning steps")
    result = run_forward_chaining(facts, RULES)

    diagnoses = get_diagnoses(result)

    print("\n Result")
    if diagnoses:
        print("Possible diagnoses:")
        for d in sorted(diagnoses):
            print(d)
    else:
        print("No matching rule found")
if __name__ == "__main__":
    main()