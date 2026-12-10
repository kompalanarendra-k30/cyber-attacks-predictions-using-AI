# 🛡️ AI-Based Cyber Attack Prediction Using Machine Learning

## 📌 Project Overview

AI-Based Cyber Attack Prediction is a machine learning project designed to analyze network traffic data and identify potential cyber threats using Artificial Intelligence and Machine Learning techniques.

The system uses the **Random Forest Classification Algorithm** to classify network traffic into different categories, including Benign traffic, Denial of Service (DoS), Port Scanning, Brute Force attacks, and Botnet activity.

The project provides an interactive web dashboard developed using Streamlit, allowing users to enter network traffic parameters and receive predicted attack categories with probability scores.

The main goal of this project is to demonstrate how machine learning can support cybersecurity monitoring and network threat analysis.

## 🎯 Project Objectives

- To analyze network traffic data using machine learning.
- To identify potential cyber attack patterns.
- To classify network traffic into different attack categories.
- To predict suspicious network activities.
- To provide an interactive dashboard for displaying prediction results.
- To demonstrate the application of Artificial Intelligence in cybersecurity.

## 🚀 Key Features

- AI-based cyber attack classification.
- Random Forest machine learning algorithm.
- Network traffic analysis.
- Detection of multiple attack categories.
- Prediction probability visualization.
- Interactive Streamlit dashboard.
- Sample network traffic dataset.
- Model training and evaluation functionality.

## 🧠 Attack Categories

The system classifies network traffic into five categories:

| Attack Type | Description |
|---|---|
| Benign | Normal network traffic |
| DoS | Denial of Service attack pattern |
| Port Scan | Attempts to identify open network ports |
| Brute Force | Repeated login attempts |
| Botnet | Network activity resembling botnet communication |

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Machine Learning | Cyber attack prediction |
| Random Forest | Classification algorithm |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Model training and evaluation |
| Streamlit | Web application interface |
| Joblib | Saving and loading trained models |
| Matplotlib | Confusion matrix visualization |

## 📂 Project Structure

```text
Cyber-Attack-Prediction-AI/
│
├── app.py
│
├── train_model.py
│
├── requirements.txt
│
├── README.md
│
├── LICENSE
│
├── .gitignore
│
├── data/
│   └── network_traffic_sample.csv
│
└── models/
    └── attack_classifier.joblib
```

## ⚙️ How the Project Works

**Step 1: Data Collection**

The project uses a sample network traffic dataset containing different network flow characteristics.

**Step 2: Data Preprocessing**

The dataset is processed and organized into numerical features suitable for machine learning.

**Step 3: Model Training**

A Random Forest Classifier is trained using the network traffic dataset.

**Step 4: Attack Prediction**

The trained model analyzes the input network traffic parameters and predicts the corresponding traffic category.

**Step 5: Result Visualization**

The prediction results and class probabilities are displayed through an interactive Streamlit dashboard.

## 📊 Dataset Description

The project includes a synthetic dataset containing 3,000 sample records.

The dataset includes the following features:

| Feature | Description |
|---|---|
| flow_duration_sec | Duration of network flow |
| packet_rate | Number of packets per second |
| bytes_per_second | Network data transfer rate |
| unique_dst_ports | Number of unique destination ports |
| failed_login_attempts | Number of failed login attempts |
| inbound_ratio | Ratio of incoming traffic |
| connection_failure_rate | Rate of failed connections |
| attack_type | Target classification label |

**Note:** The included dataset is synthetically generated for educational and demonstration purposes. It does not represent actual captured network traffic.

## 🤖 Machine Learning Algorithm

### Random Forest Classifier

Random Forest is a supervised machine learning algorithm that combines multiple decision trees to perform classification.

In this project, the algorithm is used to classify network traffic patterns into benign and potential cyber attack categories.

**Advantages:**
- Handles multiple classification categories.
- Works with numerical network traffic features.
- Reduces overfitting compared with a single decision tree in many settings.
- Provides class probability estimates.
- Suitable for demonstrating network traffic classification.

## 💻 Installation and Execution

### Prerequisites

Install the following before running the project:

- Python 3.10 or above
- Visual Studio Code or PyCharm
- Git (optional)

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Cyber-Attack-Prediction-AI.git
```

### Step 2: Navigate to Project Folder

```bash
cd Cyber-Attack-Prediction-AI
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
streamlit run app.py
```

### Step 6: Open the Dashboard

The application will open in your browser, usually at:

```text
http://localhost:8501
```

Enter network traffic parameters and click the **Analyze Traffic** button to view the prediction.

## 🔄 Model Training

To retrain the machine learning model using the included dataset, execute:

```bash
python train_model.py
```

This script:
- Loads the sample dataset.
- Splits the data into training and testing sets.
- Trains the Random Forest model.
- Evaluates classification performance.
- Generates a confusion matrix.
- Saves the trained model.

## 📈 Expected Output

The application displays:

- Predicted traffic category.
- Model confidence score.
- Probability distribution across attack categories.
- Network traffic analysis results.

## 🔮 Future Enhancements

The project can be improved with the following features:

1. Integration with real-world network traffic datasets.
2. Real-time network traffic monitoring.
3. Deep Learning-based attack classification.
4. Email or dashboard alerts for suspicious activity.
5. Improved feature engineering and model evaluation.
6. Integration with intrusion detection systems.
7. Advanced visualization and reporting.
8. Deployment on cloud platforms.

## 🔐 Applications

- Cybersecurity research and education.
- Network traffic analysis.
- Machine learning-based threat classification.
- Intrusion detection research.
- Cybersecurity awareness and demonstration.

## ⚠️ Limitations

This is an educational machine learning prototype, not a production-ready intrusion detection system.

The included dataset is synthetic, and the model's predictions and confidence scores should not be interpreted as proof of a real attack or proof that traffic is safe. Real-world deployment requires validated datasets, independent testing, monitoring, and security review.

## 👨‍💻 Project Information

**Project Name:** AI-Based Cyber Attack Prediction Using Machine Learning

**Domain:** Artificial Intelligence & Cybersecurity

**Programming Language:** Python

**Algorithm:** Random Forest Classifier

**Interface:** Streamlit

**Project Type:** Machine Learning-Based Classification System

## 📜 License

This project is licensed under the MIT License.

## ⭐ Support

If you find this project useful, please give this repository a ⭐ on GitHub!

---
**Developed as an educational project to demonstrate the use of Artificial Intelligence and Machine Learning in Cybersecurity.**
