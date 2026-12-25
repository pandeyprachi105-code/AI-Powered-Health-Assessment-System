# 🩺 AI-Powered Health Assessment & Information System

An educational web-based application that combines Machine Learning and Flask to provide health-related educational information through an interactive interface.

The application allows users to enter general health-related information, explore educational topic classifications, and download assessment summaries in PDF and TXT formats.

> **Disclaimer:** This application is for educational purposes only. It does not diagnose diseases, predict medical conditions, prescribe treatments, or replace professional medical advice.

---

## 🌟 Project Overview

The AI-Powered Health Assessment & Information System demonstrates how machine learning and web technologies can be integrated into an interactive health-information application.

It uses a demonstration machine-learning model to classify selected input features into broad educational information categories.

The project also includes a rule-based educational assistant and downloadable assessment reports.

## ✨ Features

- **Interactive Health Assessment:** Enter a description and select available input options.
- **Machine Learning Classification:** Classifies selected inputs into educational information categories.
- **Educational Health Assistant:** Provides general information about supported health topics.
- **Urgent Language Warning:** Identifies certain predefined urgent phrases and displays a safety message.
- **PDF Report Generation:** Download assessment summaries as formatted PDF documents.
- **TXT Report Generation:** Download assessment summaries as text files.
- **Responsive Interface:** User-friendly interface designed for different screen sizes.
- **Input Validation:** Basic validation of submitted information.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML5 | Page structure |
| CSS3 | Interface styling |
| JavaScript | Client-side interactions |
| Pandas | Dataset processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning |
| Joblib | Model serialization |
| ReportLab | PDF report generation |

## 🧠 Machine Learning

The project uses a Random Forest classifier trained on a small synthetic illustrative dataset.

### Educational Categories

- Allergy Information
- General Health Information
- Respiratory Information

### Model Features

- Fever
- Cough
- Sneezing
- Headache
- Runny Nose
- Itchy Eyes

The model is designed to demonstrate a machine-learning classification workflow.

**Important:** The dataset is synthetic, contains only 15 records, and has not been clinically validated. Its reported validation accuracy must not be interpreted as medical accuracy or real-world predictive performance.

## 📂 Project Structure

```text
AI-Powered-Health-Assessment/
│
├── app.py
├── train_model.py
├── requirements.txt
│
├── dataset/
│   └── disease_symptoms.csv
│
├── model/
│   └── disease_model.pkl
│
├── modules/
│   ├── __init__.py
│   ├── safety.py
│   └── report_generator.py
│
├── templates/
│   ├── index.html
│   ├── result.html
│   └── assistant.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── reports/
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd AI-Powered-Health-Assessment
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Train the Machine Learning Model

```bash
python train_model.py
```

### 7. Run the Application

```bash
python app.py
```

### 8. Open in Browser

```text
http://127.0.0.1:5000
```

## 📄 Reports

The application supports two downloadable report formats:

- PDF — formatted assessment summary.
- TXT — plain-text assessment summary.

Both reports contain submitted assessment information and an educational disclaimer.

## 🔒 Safety and Limitations

- This is an educational demonstration, not a medical device.
- The machine-learning model does not diagnose diseases.
- The training dataset is synthetic and very small.
- The urgent-language feature checks predefined phrases only and can miss emergencies.
- The educational assistant covers a limited collection of topics.
- Users should seek appropriate professional medical care for health concerns.

## 🚀 Future Improvements

- Expand the educational knowledge collection.
- Improve accessibility and interface design.
- Add more educational categories.
- Introduce automated software testing.
- Improve report customization.
- Add secure deployment configuration.
- Evaluate the application with larger, appropriately sourced educational datasets.

## 👩‍💻 Author

**Prachi Pandey**

## 📜 License

This project is intended for educational and learning purposes.