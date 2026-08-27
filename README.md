<<<<<<< HEAD
# 🇵🇰 Pakistani Student Management System — Flask + Machine Learning

A full-stack web application tailored for the **Pakistani school/college system** that manages student records (add / view / search / update / delete) and predicts whether a student is at risk of a **good**, **fair**, or **poor** grade using a trained ML model.

---

## 🎯 Pakistani Grading Scale

Marks are out of **20** (as used in Matric and Intermediate exams):

| Band   | Marks  | Equivalent     |
|--------|--------|----------------|
| Good   | ≥ 14   | 70%+ / A Grade / Distinction |
| Fair   | 9–13   | 45–69% / Pass  |
| Poor   | < 9    | Below 45% / At-Risk / Fail |

---

## 📚 Pakistani Subjects Covered

- Mathematics
- Physics
- Chemistry
- Biology
- English
- Urdu
- Islamiyat
- Pakistan Studies
- Computer Science

---

## 🏫 Grade Levels Supported

- Matric (9th & 10th)
- Intermediate / FSc / FA / ICS / ICom (11th & 12th)
- O-Level
- A-Level

---

## ✨ Features

### Student Records (CRUD)
- Add, view, search (by ID or partial name), edit, and delete students
- Data persisted to `data/students.json`
- Server-side validation with clear error messages

### ML-Powered Grade Risk Assessment
- Fill in a student's academic profile → get predicted grade band
- Shows class probabilities with color-coded progress bars
- Saves result as a badge on the student list view

---

## 🗂️ Project Structure

```
.
├── app.py                   # Flask routes
├── models.py                # Student dataclass
├── manager.py               # Business logic
├── storage.py               # JSON persistence
├── ml/
│   ├── predictor.py         # Loads pipeline, exposes predict_grade_risk()
│   ├── form_fields.py       # Assessment form field definitions
│   ├── student_grade_model.joblib
│   ├── grade_label_encoder.joblib
│   └── model_feature_columns.joblib
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── student_form.html
│   └── assess.html
├── static/css/style.css     # Pakistani green theme
├── data/students.json       # Auto-created
├── notebooks/
│   ├── Student_Performance_Analysis_PK.ipynb
│   ├── train_model.py
│   └── student-pk.csv       # Pakistani student dataset
└── requirements.txt
```

---

## 🚀 Setup & Run

```bash
git clone <this-repo-url>
cd pk-student-mgmt
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Then open **http://127.0.0.1:5000** in your browser.

The trained model files in `ml/` are already committed — no need to retrain.

---

## 🔄 Re-Training the Model (Optional)

```bash
cd notebooks
python train_model.py
```

Or open `Student_Performance_Analysis_PK.ipynb` in Jupyter and run all cells. It will:

1. Load `student-pk.csv`
2. Engineer `final_grade` label using Pakistani grading thresholds
3. Build a `ColumnTransformer` + `Pipeline`
4. Compare Logistic Regression, Decision Tree, Random Forest, Gradient Boosting
5. Save the best pipeline to `ml/`

---

## 🏗️ Architecture

```
notebooks/train_model.py  ──trains──►  ml/*.joblib
                                            │
                                            ▼
app.py  ──calls──►  ml/predictor.py  ──predicts──►  risk badge
   │
   ▼
manager.py  ◄──►  storage.py  ◄──►  data/students.json
```

---

## 🌐 Cities Supported

Lahore, Karachi, Islamabad, Rawalpindi, Faisalabad, Multan, Peshawar, Quetta, Sialkot, Hyderabad, Gujranwala, Bahawalpur, Sargodha

---

## 🛡️ Error Handling

- Required fields validated before submission
- Age range: 5–30 years
- Duplicate student IDs rejected
- Missing model files handled gracefully
- All validation errors shown as flash messages
=======
# Student-performance-risk-detection-system
🇵🇰 Pakistani Student Management System ,Flask + Machine Learning  A full-stack web application tailored for the Pakistani school/college system that manages student records (add / view / search / update / delete) and predicts whether a student is at risk of a good, fair, or poor grade using a trained ML model.
>>>>>>> 5902478354bf31200a00dae84d13987d76fc011e
