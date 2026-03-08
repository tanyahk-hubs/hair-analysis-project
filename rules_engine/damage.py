# rules_engine/damage.py

def analyze_damage(answers):

    base_score = 0

    # Core damage indicators
    for key in ["q6", "q7", "q8"]:
        base_score += int(answers[key])

    # Heat damage influence
    heat_score = int(answers["q9"])

    # If never uses heat, reduce risk
    if heat_score == 1:
        heat_score = 0

    total = base_score + heat_score

    if total <= 5:
        return "Healthy"
    elif total <= 8:
        return "Mild Damage"
    elif total <= 11:
        return "Moderate Damage"
    else:
        return "Severe Damage"