def get_recommendations(hair_type, porosity, damage):

    recommendations = []
    avoid = []

    # --------------------------------
    # HAIR TYPE BASED RECOMMENDATION
    # --------------------------------
    if hair_type == "straight":
        recommendations.append("Use lightweight volumizing shampoo")
        recommendations.append("Apply light conditioner on ends only")
        avoid.append("Heavy butters and thick creams")

    elif hair_type == "wavy":
        recommendations.append("Use curl-enhancing mousse")
        recommendations.append("Apply leave-in conditioner")
        avoid.append("Heavy oil layering")

    elif hair_type == "curly":
        recommendations.append("Use sulfate-free moisturizing shampoo")
        recommendations.append("Deep condition weekly")
        recommendations.append("Use curl-defining cream")
        avoid.append("Frequent brushing on dry hair")

    elif hair_type == "coily":
        recommendations.append("Use creamy moisturizing shampoo")
        recommendations.append("Deep condition twice weekly")
        recommendations.append("Seal moisture with oil (LOC method)")
        avoid.append("Skipping conditioning")
        avoid.append("Heat styling frequently")

    # --------------------------------
    # POROSITY BASED RECOMMENDATION
    # --------------------------------
    if porosity == "low":
        recommendations.append("Use heat cap while conditioning")
        recommendations.append("Use lightweight water-based products")
        avoid.append("Heavy oils that sit on hair")

    elif porosity == "medium":
        recommendations.append("Maintain protein-moisture balance")

    elif porosity == "high":
        recommendations.append("Use protein treatments bi-weekly")
        recommendations.append("Use thicker creams and butters")
        avoid.append("Frequent chemical treatments")

    # --------------------------------
    # DAMAGE BASED RECOMMENDATION
    # --------------------------------
    if damage == "low":
        recommendations.append("Maintain protective styling")

    elif damage == "moderate":
        recommendations.append("Use repairing hair mask weekly")
        recommendations.append("Reduce heat styling")

    elif damage == "high":
        recommendations.append("Trim split ends immediately")
        recommendations.append("Avoid all heat tools")
        recommendations.append("Use bond-repair treatments")
        avoid.append("Bleaching or coloring")

    return recommendations, avoid