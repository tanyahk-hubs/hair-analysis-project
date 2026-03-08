# rules_engine/questionnaire.py

def run_questionnaire():

    answers = {}

    print("\n========== HAIR DIAGNOSTIC ==========\n")

    # ---------------- POROSITY ----------------
    print("\n--- POROSITY SECTION ---")

    print("\nQ1: How does your hair behave when wet?")
    print("1. Water beads up (Low)")
    print("2. Normal absorption (Medium)")
    print("3. Soaks immediately (High)")
    answers["q1"] = input("Select 1/2/3: ")

    print("\nQ2: Air drying time?")
    print("1. 4+ hours (Low)")
    print("2. 2-3 hours (Medium)")
    print("3. Under 1 hour (High)")
    answers["q2"] = input("Select 1/2/3: ")

    print("\nQ3: Product absorption?")
    print("1. Sits on top (Low)")
    print("2. Absorbs normally (Medium)")
    print("3. Absorbs instantly but still dry (High)")
    answers["q3"] = input("Select 1/2/3: ")

    print("\nQ4: Float test result?")
    print("1. Floated long (Low)")
    print("2. Slowly sank (Medium)")
    print("3. Sank quickly (High)")
    print("4. Not done")
    answers["q4"] = input("Select 1/2/3/4: ")

    print("\nQ5: Reaction to humidity?")
    print("1. No change (Low)")
    print("2. Slight frizz (Medium)")
    print("3. Massive frizz (High)")
    answers["q5"] = input("Select 1/2/3: ")

    # ---------------- DAMAGE ----------------
    print("\n--- DAMAGE SECTION ---")

    print("\nQ6: Hair ends condition?")
    print("1. Smooth")
    print("2. Few split ends")
    print("3. Many split ends")
    print("4. Shredded / severe breakage")
    answers["q6"] = input("Select 1/2/3/4: ")

    print("\nQ7: Texture feel?")
    print("1. Smooth")
    print("2. Slight rough ends")
    print("3. Rough / tangly")
    print("4. Straw-like")
    answers["q7"] = input("Select 1/2/3/4: ")

    print("\nQ8: Breakage level?")
    print("1. Very little")
    print("2. Some breakage")
    print("3. Noticeable breakage")
    print("4. Severe breakage")
    answers["q8"] = input("Select 1/2/3/4: ")

    print("\nQ9: Heat styling frequency?")
    print("1. Never")
    print("2. Rarely")
    print("3. 1-2 times/week")
    print("4. Daily")
    answers["q9"] = input("Select 1/2/3/4: ")

    print("\nQ10: Heat protectant usage?")
    print("1. Always")
    print("2. Sometimes")
    print("3. Never")
    print("4. No heat tools")
    answers["q10"] = input("Select 1/2/3/4: ")

    return answers