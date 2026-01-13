from risk_engine import compute_hri

def map_diseases(hri):
    if hri < 0.3:
        return "Low", ["No major risk"]
    elif hri < 0.6:
        return "Medium", ["Seasonal Allergy", "Mild Asthma"]
    elif hri < 0.8:
        return "High", ["Asthma", "Bronchitis", "Influenza"]
    else:
        return "Severe", ["COPD", "Pneumonia", "Lung Infection"]

def predict_disease_risk(predicted_cases, population_density, aqi):
    hri = compute_hri(predicted_cases, population_density)

    # Safety override for extreme pollution
    if aqi > 200 and hri < 0.4:
        hri = 0.5

    risk, diseases = map_diseases(hri)

    return {
        "risk_level": risk,
        "predicted_diseases": diseases,
        "hri": round(hri, 2)
    }
