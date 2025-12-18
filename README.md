# 🔐 ThreatLens — Security Log Anomaly Detection System

## 📌 Overview

ThreatLens is an **end-to-end security log analysis and anomaly detection system** designed to identify, rank, and explain suspicious activities in system or application logs.

Unlike basic ML projects that only flag anomalies, ThreatLens focuses on **actionable security intelligence**:

* Detects abnormal behavior in logs
* Assigns **risk levels** (High / Medium / Low)
* Provides **human-readable explanations** for each alert
* Presents results through an interactive **Streamlit dashboard**

This project is built for **learning and practice**, following industry-style structure and workflows.

---

## 🚨 Problem Statement

Modern systems generate massive volumes of logs. Manually inspecting them is:

* Time-consuming
* Error-prone
* Not scalable

Security teams need automated systems that:

* Highlight abnormal patterns
* Prioritize the most dangerous events
* Explain *why* something is suspicious

ThreatLens solves this by combining **machine learning + rule-based interpretation + visualization**.

---

## 🧠 How ThreatLens Works (High-Level Flow)

1. **Log Ingestion**
   Raw security logs are loaded from files.

2. **Preprocessing & Feature Engineering**
   Logs are parsed to extract meaningful features such as:

   * Error frequency
   * Message repetition
   * Time gaps between events

3. **Anomaly Detection (Machine Learning)**
   An **Isolation Forest** model is trained to detect unusual log patterns.

4. **Risk Scoring**
   Anomaly scores are converted into clear risk levels:

   * High Risk
   * Medium Risk
   * Low Risk

5. **Explanation Engine**
   Each suspicious event is explained using deterministic rules, e.g.:

   * Multiple recent errors
   * Repeated log messages
   * Unusual activity bursts

6. **Visualization (Dashboard)**
   Results are displayed in an interactive Streamlit dashboard with filters and metrics.

---

## 🖥️ Dashboard Features

* Risk-level filtering (High / Medium / Low)
* Summary metrics for quick assessment
* Tabular view of detected threats
* Human-readable explanations for every alert

---

## 🛠️ Tech Stack

* **Python**
* **Pandas, NumPy** — data processing
* **Scikit-learn** — Isolation Forest model
* **Streamlit** — interactive dashboard
* **Git & GitHub** — version control

---

## 📂 Project Structure

```
ThreatLens/
│
├── dashboard/
│   └── app.py              # Streamlit dashboard
│
├── data/
│   └── threat_report.csv   # Final enriched output
│
├── notebooks/
│   └── log_parsing.ipynb   # Data processing & ML workflow
│
├── assets/
│   └── screenshots         # Dashboard images
│
├── requirements.txt
└── README.md
```

---

## ▶️ How to Run the Project

### 1️⃣ Clone the repository

```bash
git clone https://github.com/<khushichoudhary29>/ThreatLens.git
cd ThreatLens
```

### 2️⃣ Create & activate virtual environment

```bash
python -m venv venv
```

Windows (PowerShell):

```bash
.\venv\Scripts\Activate.ps1
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run the dashboard

```bash
python -m streamlit run dashboard/app.py
```

Open in browser:

```
http://localhost:8501
```

---

## 📊 Output

The system produces a **threat report** containing:

* Timestamp
* Log level
* Message
* Risk level
* Explanation

This allows users to immediately understand **what happened and why it matters**.

---

## 🚀 Future Enhancements

* Support for real-time log streams
* Integration with SIEM tools
* User authentication & role-based access
* Advanced NLP-based log embeddings
* Alert notifications (email / Slack)
* Deployment using Docker & cloud platforms

---

## 🎯 Learning Outcomes

Through this project, I gained hands-on experience with:

* Real-world anomaly detection
* Feature engineering for security logs
* Model explainability
* Dashboard development
* Project structuring & version control

---

## 📎 Disclaimer

This project is built for **learning and demonstration purposes** and does not replace enterprise-grade security systems.

---

⭐ If you find this project useful, feel free to star the repository!
