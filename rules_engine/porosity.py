# rules_engine/porosity.py

def analyze_porosity(answers):

    score = 0
    count = 0

    for key in ["q1", "q2", "q3", "q5"]:
        score += int(answers[key])
        count += 1

    # Float test optional
    if answers["q4"] != "4":
        score += int(answers["q4"])
        count += 1

    avg = score / count

    if avg <= 1.5:
        return "Low Porosity"
    elif avg <= 2.3:
        return "Medium Porosity"
    else:
        return "High Porosity"
    
    