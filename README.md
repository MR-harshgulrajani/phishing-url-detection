# Phishing URL Detection using Machine Learning

## 📌 Project Overview
Phishing attacks are one of the most common cyber threats used to steal user credentials and sensitive information.  
This project detects whether a given URL is **Phishing** or **Legitimate** using Machine Learning techniques.

---

## 🛠 Technologies Used
- Python
- Pandas, NumPy
- Scikit-learn
- Random Forest Classifier

---

## ⚙️ How It Works
1. URL is given as input
2. Security-related features are extracted from the URL
3. Machine Learning model classifies the URL
4. Output is shown as **Phishing** or **Legitimate**

---

## 🔍 Features Extracted
- URL length
- Number of dots
- Presence of `@`, `-`, `?`, `%`
- HTTPS availability
- IP address in URL

---

## 📂 Project Structure
phishing-url-detection/
│
├── src/
│ ├── feature_extraction.py
│ └── model.py
│
├── dataset/
│ └── phishing.csv
│
├── README.md
├── requirements.txt
└── venv/


---

## ▶️ How to Run
```bash
pip install -r requirements.txt
cd src
python model.py
