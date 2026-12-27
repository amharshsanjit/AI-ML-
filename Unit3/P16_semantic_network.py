"""Practical 16: Semantic network with forward chaining."""
FACTS = {("canary", "is_a", "bird"), ("bird", "is_a", "animal"),
         ("bird", "can", "fly"), ("bird", "has", "wings"),
         ("animal", "can", "breathe"), ("tweety", "is_a", "canary")}

def forward_chain(facts):
    facts = set(facts)
    while True:
        new = {(x, r2, b) for x, r1, y in facts if r1 == "is_a"
               for a, r2, b in facts if a == y} - facts
        if not new:
            return facts
        for f in sorted(new):
            print("Inferred:", *f)
        facts |= new

if __name__ == "__main__":
    all_facts = forward_chain(FACTS)
    print("\nAll facts about tweety:")
    for s, r, o in sorted(all_facts):
        if s == "tweety":
            print(" ", s, r, o)
