"""Trust Score Calculator with OpenTelemetry tracing."""

import json
import hashlib

from opentelemetry import trace
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter


resource = Resource.create(
    {
        "service.name": "TrustScoreCalculator"
    }
)

provider = TracerProvider(resource=resource)
trace.set_tracer_provider(provider)

otlp_exporter = OTLPSpanExporter(
    endpoint="localhost:4317",
    insecure=True
)

provider.add_span_processor(
    BatchSpanProcessor(otlp_exporter)
)

tracer = trace.get_tracer("TrustScoreCalculator")


WEIGHTS = {
    "fairness": 0.30,
    "privacy": 0.25,
    "security": 0.20,
    "reliability": 0.15,
    "transparency": 0.10
}


def calculate_trust_score(scores):
    """Calculate the overall trust score."""
    score = 0

    for key, weight in WEIGHTS.items():
        score += scores[key] * weight

    return round(score, 2)


def generate_risk_flags(scores):
    """Generate risk flags for low scores."""

    risks = []

    for key, value in scores.items():

        if value < 50:
            risks.append(f"High {key.capitalize()} Risk")

    return risks


def save_evidence(scores, trust_score, risks):
    """Save the results to a JSON file."""

    evidence = {
        "scores": scores,
        "trust_score": trust_score,
        "risk_flags": risks
    }

    with open("evidence.json", "w") as file:
        json.dump(evidence, file, indent=4)


def generate_hash(filename):
    """Generate a SHA-256 hash."""

    with open(filename, "rb") as file:
        data = file.read()

    return hashlib.sha256(data).hexdigest()


if __name__ == "__main__":

    scores = {
        "fairness": 80,
        "privacy": 90,
        "security": 95,
        "reliability": 85,
        "transparency": 70
    }

    with tracer.start_as_current_span("Trust Score Workflow"):

        # Span 1
        with tracer.start_as_current_span("Calculate Trust Score") as span:

            trust_score = calculate_trust_score(scores)

            span.set_attribute("trust.score", trust_score)

        # Span 2
        with tracer.start_as_current_span("Generate Risk Flags") as span:

            risks = generate_risk_flags(scores)

            span.set_attribute("risk.count", len(risks))

        # Span 3
        with tracer.start_as_current_span("Save Evidence JSON") as span:

            save_evidence(scores, trust_score, risks)

            span.set_attribute("file.name", "evidence.json")

        # Span 4
        with tracer.start_as_current_span("Generate SHA256 Hash") as span:

            hash_value = generate_hash("evidence.json")

            span.set_attribute("hash.algorithm", "SHA-256")

        # Span 5
        with tracer.start_as_current_span("Display Results") as span:

            print("Trust Score :", trust_score)
            print("Risk Flags :", risks)
            print("SHA-256 Hash :", hash_value)

            span.set_attribute("status", "completed")

provider.shutdown()