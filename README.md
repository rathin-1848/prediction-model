
# 🎓 Student Marks Predictor

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-FF6F00?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/Status-Deployed-success?style=for-the-badge)

## 📌 Project Overview

Student Marks Predictor is a Machine Learning project designed to predict a student's final examination marks based on their academic performance and study habits.

The core prediction model is built from scratch using Python and the Gradient Descent algorithm, with AI-assisted development and learning.

This project focuses on understanding the mathematical foundations of Machine Learning, model training, and real-world application deployment.

## 🌐 Live Demo

[🚀 Launch Student Marks Predictor](https://prediction-model-t2uapprxdvz2lbtwgrfm8gb.streamlit.app)

## 📸 Application Preview

<p align="center">
  <img src="assets/preview.png" width="900" alt="Student Marks Predictor Interface">
</p>

## ✨ Key Features

- Predicts final examination marks.
- Accepts multiple academic input parameters.
- Custom Machine Learning prediction model.
- Gradient Descent-based model training.
- Uses saved model parameters for prediction.
- Clean and user-friendly web interface.
- Online deployment using Streamlit.
- Accessible through a web browser.

## 📊 Input Parameters

| Parameter | Description |
|---|---|
| Study Hours | Daily study duration |
| Attendance | Student attendance percentage |
| Previous Marks | Previous examination score out of 100 |

## 🧠 How the Model Works

The model uses Multiple Linear Regression and Gradient Descent to learn the relationship between student information and examination performance.

### Mathematical Formula

$$
\hat{y} = w_1x_1 + w_2x_2 + w_3x_3 + b
$$

Where:

- `x1` = Study hours
- `x2` = Attendance
- `x3` = Previous marks
- `w1, w2, w3` = Learned weights
- `b` = Bias
- `ŷ` = Predicted marks

During training, Gradient Descent gradually updates the weights and bias to minimize prediction error.

## ⚙️ System Workflow

```mermaid
graph TD
    A[Student Input] --> B[Data Processing]
    B --> C[Trained ML Model]
    C --> D[Prediction Calculation]
    D --> E[Predicted Final Marks]
    E --> F[Streamlit Web Interface]
```

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Machine Learning | Predictive analysis |
| Linear Regression | Prediction algorithm |
| Gradient Descent | Model optimization |
| Streamlit | Web interface and deployment |
| GitHub | Version control |

## 🔍 Example Prediction

| Input | Value |
|---|---:|
| Study Hours | 5 hours/day |
| Attendance | 70% |
| Previous Marks | 60/100 |
| Predicted Marks | 61.08/100 |

## 🎯 Learning Objectives

Through this project, I explored:

- Machine Learning fundamentals
- Mathematical foundations of prediction models
- Training models from scratch
- Weight and bias optimization
- Model inference
- Web application development
- Machine Learning model deployment

## 🚀 Future Improvements

- Larger and more diverse training datasets
- Model accuracy evaluation
- Training loss visualization
- Personalized study recommendations
- Subject-wise marks prediction
- Student performance analytics
- Comparison with other ML algorithms

## ⚠️ Disclaimer

This project is developed for educational and experimental purposes. Predicted marks are estimates and do not guarantee actual examination results.

## 👨‍💻 Developer

**Rathin Baidya**

B.Tech CSE (Artificial Intelligence & Machine Learning)  
Brainware University  
Founder of Paradox Orbit

---

<p align="center">
  Built with Python, Mathematics and Machine Learning.
</p>

<p align="center">
  ⭐ Star this repository if you find this project interesting!
</p>
