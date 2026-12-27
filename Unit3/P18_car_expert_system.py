"""Practical 18: Car fault diagnosis with IF-THEN production rules."""
RULES = [
    ({"engine_no_crank", "lights_dim"}, "Battery is weak or dead"),
    ({"engine_no_crank", "lights_ok"}, "Starter motor fault"),
    ({"engine_cranks", "no_fuel"}, "Fuel tank is empty"),
    ({"engine_cranks", "no_spark"}, "Spark plug or ignition fault"),
    ({"overheating", "low_coolant"}, "Coolant leak"),
]

def diagnose(symptoms):
    return [fault for cond, fault in RULES if cond <= symptoms]

if __name__ == "__main__":
    symptoms = set()
    for s in sorted(set().union(*(c for c, _ in RULES))):
        if input(f"{s.replace('_', ' ')}? (y/n): ").strip().lower() == "y":
            symptoms.add(s)
    print("\nDiagnosis:", ", ".join(diagnose(symptoms)) or "Unknown - see a mechanic")
