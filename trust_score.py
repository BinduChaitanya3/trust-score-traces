import json
import hashlib


# Weights for each AI principle
WEIGHTS = {
    "fairness": 0.30,
    "privacy": 0.25,
    "security": 0.20,
    "reliability": 0.15,
    "transparency": 0.10
}


def calculate_trust_score(scores):
    trust_score = 0

    for key, weight in WEIGHTS.items():
        trust_score += scores[key] * weight

    return round(trust_score, 2)


def generate_risk_flags(scores):
    risks = []

    for key, value in scores.items():
        if value < 50:
            risks.append(f"High {key.capitalize()} Risk")

    return risks


def save_evidence(scores, trust_score, risks):
    evidence = {
        "scores": scores,
        "trust_score": trust_score,
        "risk_flags": risks
    }

    with open("evidence.json", "w") as file:
        json.dump(evidence, file, indent=4)

    return evidence


def generate_hash(filename):
    with open(filename, "rb") as file:
        file_data = file.read()

    hash_value = hashlib.sha256(file_data).hexdigest()

    return hash_value


if __name__ == "__main__":

    scores = {
        "fairness": 80,
        "privacy": 90,
        "security": 95,
        "reliability": 85,
        "transparency": 70
    }

    trust_score = calculate_trust_score(scores)

    risks = generate_risk_flags(scores)

    save_evidence(scores, trust_score, risks)

    hash_value = generate_hash("evidence.json")

    print("Trust Score :", trust_score)
    print("Risk Flags :", risks)
    print("SHA-256 Hash :", hash_value)