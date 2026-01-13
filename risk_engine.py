def compute_hri(predicted_cases, population_density):
    risk = predicted_cases / (population_density + 1)
    hri = min(risk * 50, 1)
    return round(hri, 2)
