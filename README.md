# Trust Score Calculator

## Overview

The Trust Score Calculator is a Python application that calculates an overall trust score using five AI trust attributes: fairness, privacy, security, reliability, and transparency. It also generates risk flags, saves the results in a JSON file, creates a SHA-256 hash, and uses OpenTelemetry tracing to monitor the workflow. The traces are exported to Jaeger for visualization.

---

## Features

- Calculate trust score
- Generate risk flags
- Save evidence in JSON format
- Generate SHA-256 hash
- OpenTelemetry tracing
- Export traces to Jaeger
- Unit testing with Python `unittest`

---

## Technologies Used

- Python
- OpenTelemetry
- Jaeger
- Docker
- unittest

---

## Project Structure

```
TrustScoreCalculator/
│── trust_score.py
│── test_trust_score.py
│── evidence.json
│── docker-compose.yml
│── requirements.txt
│── README.md
```

---

## Installation

1. Clone the repository.

```bash
git clone https://github.com/BinduChaitanya3/trust-score-traces.git
```

2. Go to the project folder.

```bash
cd trust-score-traces
```

3. Install the required packages.

```bash
pip install -r requirements.txt
```

---

## Run the Project

Start Jaeger using Docker.

```bash
docker compose up -d
```

Run the application.

```bash
python trust_score.py
```

---

## Run Unit Tests

```bash
python -m unittest test_trust_score.py
```

---

## OpenTelemetry Trace Design

The Trust Score Calculator is instrumented with OpenTelemetry to trace the complete execution flow.

### Parent Span

- Trust Score Workflow

### Child Spans

- Calculate Trust Score
- Generate Risk Flags
- Save Evidence JSON
- Generate SHA256 Hash
- Display Results

Each span records useful attributes such as:

- Trust Score
- Risk Count
- File Name
- Hash Algorithm
- Execution Status

The traces are exported to Jaeger and can be viewed at:

```
http://localhost:16686
```

---

## Sample Output

```
Trust Score : 85.25
Risk Flags : []
SHA-256 Hash : cbdde164c05bd6b5e731885726b83dc17e9e15a907f7513b56321d7d63d99745
```

---

## Test Cases

The project contains unit tests for:

- Full trust score calculation
- Zero trust score calculation
- Risk flag generation
- Evidence JSON creation
- SHA-256 hash generation
- Multiple risk detection

Developed by Bindu Chaitanya Ganta