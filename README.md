# AI-Based Cyber Attack Prediction

A beginner-friendly cybersecurity + machine-learning portfolio project. It uses a **Random Forest classifier** to categorize aggregate network-flow indicators as:

- Benign
- DoS
- Port Scan
- Brute Force
- Botnet

The project includes a synthetic sample dataset, a pre-trained model, a Streamlit dashboard, and a training/evaluation script.

## Important limitation

The included dataset is **synthetic** and created for learning/demo purposes. This is not a production intrusion-detection system. Model confidence is not proof that traffic is safe or malicious. Do not use predictions alone to block users, hosts, or services. For real research, replace the sample data with a properly licensed and documented dataset (for example, CIC-IDS2017 or CSE-CIC-IDS2018), then map its labels and features carefully.

## Features

- Predicts a traffic category from seven numeric network-flow features
- Displays class probabilities
- Includes sample CSV data
- Retrainable Random Forest pipeline
- Confusion-matrix output during training
- Simple browser-based Streamlit UI

## Project structure

```text
cyber-attack-prediction-ai/
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   └── network_traffic_sample.csv
└── models/
    └── attack_classifier.joblib
```

## Run locally (Windows)

1. Install Python 3.10 or newer.
2. Extract this project folder.
3. Open Command Prompt in the project folder.
4. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Start the dashboard:

   ```bash
   streamlit run app.py
   ```

The app opens in your browser. Enter flow values in the sidebar and click **Analyze traffic**.

## Retrain the model

```bash
python train_model.py
```

This retrains the model from `data/network_traffic_sample.csv`, prints evaluation metrics, updates `models/attack_classifier.joblib`, and creates `confusion_matrix.png`.

## Feature descriptions

| Feature | Meaning |
|---|---|
| `flow_duration_sec` | Duration of an observed network flow |
| `packet_rate` | Approximate packets per second |
| `bytes_per_second` | Approximate throughput |
| `unique_dst_ports` | Number of distinct destination ports in the flow/window |
| `failed_login_attempts` | Failed authentication attempts in the observation window |
| `inbound_ratio` | Fraction of traffic that is inbound (0–1) |
| `connection_failure_rate` | Fraction of failed connection attempts (0–1) |

These are simplified demonstration features, not a standardized production schema.

## Suggested GitHub description

`Machine-learning demo that classifies network traffic patterns into benign and common cyber-attack categories using Random Forest and Streamlit.`

## Suggested topics

`cybersecurity` `machine-learning` `python` `streamlit` `random-forest` `intrusion-detection` `network-security`

## License

MIT. See `LICENSE`.
