# Rock vs Mine Prediction using Machine Learning

This project builds a Machine Learning model that predicts whether an underwater object detected by SONAR signals is a **Rock** or a **Mine**.

The model is trained using the **SONAR dataset** and deployed as an interactive web application using Streamlit.

---

## 📊 Dataset

* Dataset: SONAR Dataset
* Samples: 208
* Features: 60 sonar signal attributes
* Classes:

  * R → Rock
  * M → Mine

---

## ⚙️ Technologies Used

* Python
* NumPy
* Pandas
* Scikit-Learn
* Streamlit

---

## 🧠 Machine Learning Model

Algorithm used:

* Logistic Regression

Model Performance:

* Training Accuracy: **83%**
* Testing Accuracy: **76%**

---

## 📂 Project Structure

```
rock-vs-mine-prediction-ml
│
├── dataset
│   └── sonar_data.csv
│
├── models
│   └── sonar_model.pkl
│
├── src
│   ├── train_model.py
│   ├── predict.py
│   └── app.py
│
├── notebook
│   └── Rock_vs_Mine_Prediction.ipynb
│
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run the Project

### 1️⃣ Clone the repository

```
git clone <https://github.com/meetgupta2274-code/rock-vs-mine-prediction-ml.git>
cd rock-vs-mine-prediction-ml
```

### 2️⃣ Create Virtual Environment

```
python -m venv myenv
```

Activate environment:

```
myenv\Scripts\activate
```

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

### 4️⃣ Run the Application

```
streamlit run src/app.py
```

The application will start at:

```
http://localhost:8501
```

---

## 🖥️ Web Application

The Streamlit web interface allows users to input sonar signal values and get predictions whether the object is a **Rock** or a **Mine**.

---

## 📌 Future Improvements

* Deploy application online
* Add visualization dashboard
* Improve model accuracy using advanced algorithms

---

## 👨‍💻 Author

Meet Gupta
B.Tech AI & ML
