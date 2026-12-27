# Unit 3 Tutorials (worked answers)

## Tutorial 7: English to logic
| Sentence | Propositional | Predicate |
|---|---|---|
| If it rains, the ground is wet | R → W | Rains → Wet(Ground) |
| All students study | S | ∀x (Student(x) → Studies(x)) |
| Some birds cannot fly | B | ∃x (Bird(x) ∧ ¬Fly(x)) |
| Ravi is a student and likes AI | P ∧ Q | Student(Ravi) ∧ Likes(Ravi, AI) |
| No cat is a dog | C | ∀x (Cat(x) → ¬Dog(x)) |

Propositional logic cannot express "all" or "some", so those sentences become single symbols.

## Tutorial 8: Resolution refutation
Prove Mortal(Socrates) from ∀x (Man(x) → Mortal(x)) and Man(Socrates).
1. ¬Man(x) ∨ Mortal(x)
2. Man(Socrates)
3. ¬Mortal(Socrates)  (negated goal)
4. From 1 and 3, {x/Socrates}: ¬Man(Socrates)
5. From 4 and 2: empty clause. The theorem is proved.

## Tutorial 9: Car trouble rules
1. IF the engine does not crank AND lights are dim THEN the battery is weak.
2. IF the engine does not crank AND lights are normal THEN check the starter motor.
3. IF the engine cranks AND the fuel gauge is empty THEN refuel.
4. IF the engine cranks AND there is no spark THEN check spark plugs and ignition.
5. IF the engine overheats AND coolant is low THEN check for a coolant leak.
