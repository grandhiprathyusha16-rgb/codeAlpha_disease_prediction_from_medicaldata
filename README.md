# ❤️ Disease Prediction from Medical Data

## 📌 Overview

Disease Prediction from Medical Data is a Machine Learning-based web application developed using **Python**, **Flask**, and **Scikit-learn**. The application predicts whether a patient is likely to have heart disease based on medical parameters entered by the user.

This project was developed as part of the **CodeAlpha Machine Learning Internship**.

---

## 🚀 Features

* Predicts heart disease using Machine Learning.
* User-friendly web interface built with Flask.
* Fast and accurate predictions using a Random Forest Classifier.
* Takes multiple medical parameters as input.
* Displays the prediction result instantly.
* Simple and responsive interface.

---

## 🛠️ Technologies Used

* Python
* Flask
* Pandas
* NumPy
* Scikit-learn
* Joblib
* HTML
* CSS

---

## 📂 Project Structure

```text
Disease-Prediction-From-Medical-Data/
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
│
├── dataset/
│   └── heart-disease.csv
│
├── model/
│   └── heart_model.pkl
│
├── static/
│   └── style.css
│
└── templates/
    ├── index.html
    └── result.html
```

---

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/Disease-Prediction-From-Medical-Data.git
```

2. Navigate to the project directory:

```bash
cd Disease-Prediction-From-Medical-Data
```

3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Run the Flask application:

```bash
python app.py
```

5. Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## 📊 Machine Learning Algorithm

* Random Forest Classifier

---

## 📋 Input Parameters

* Age
* Sex
* Chest Pain Type
* Resting Blood Pressure
* Cholesterol
* Fasting Blood Sugar
* Resting ECG
* Maximum Heart Rate
* Exercise-Induced Angina
* Oldpeak
* Slope
* Number of Major Vessels (CA)
* Thal

---

## 🎯 Output

The application predicts:

* ✅ No Heart Disease
* ⚠️ Heart Disease Detected

---

## 📸 Screenshots

You can add screenshots of the Home Page and Prediction Result here after running the application.

---

## 📜 License

This project is created for educational purposes as part of the **CodeAlpha Machine Learning Internship**.

---

## 👩‍💻 Author

**Prathyusha Grandhi**
