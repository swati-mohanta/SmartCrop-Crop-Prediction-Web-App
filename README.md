# 🌾 SmartCrop: Crop Prediction Web App

SmartCrop is a Flask-based machine learning web application that predicts the most suitable crop to grow based on soil nutrients and weather conditions.  
The model uses the **Crop Recommendation Dataset** and provides instant predictions through an interactive and user-friendly web interface.

---

## 📁 Project Structure
📦 SmartCrop
├── app.py # Flask main application
├── model.py # Model training and saving script
├── model.pkl # Trained ML model file
├── Crop_recommendation.csv # Dataset used for model training
├── /static
│ ├── style.css
│ └── background.jpg
├── /templates
│ └── index.html
└── README.md

---

## ⚙️ Features
- Predicts the best crop to grow using parameters such as:
  - Nitrogen (N)
  - Phosphorus (P)
  - Potassium (K)
  - Temperature
  - Humidity
  - pH
  - Rainfall
- Simple and responsive web interface
- Deployed locally using **Flask**
- ML model trained on **Crop Recommendation Dataset**

---

## 🧩 Technologies Used
- **Python**
- **Flask**
- **Pandas**
- **NumPy**
- **Scikit-learn**
- **Pickle**
- **HTML / CSS**

---

## 🚀 How to Run

### 1️⃣ Clone the repository
```bash
git clone https://github.com/<swati-mohanta>/SmartCrop.git
cd SmartCrop

2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Run the app
python app.py
Then open your browser and go to 👉 http://127.0.0.1:5000/

🧠 Dataset Information
The dataset Crop_recommendation.csv contains the following features:
| Feature     | Description                |
| ----------- | -------------------------- |
| N           | Nitrogen content in soil   |
| P           | Phosphorus content in soil |
| K           | Potassium content in soil  |
| temperature | Average temperature (°C)   |
| humidity    | Relative humidity (%)      |
| ph          | pH value of the soil       |
| rainfall    | Annual rainfall (mm)       |
| label       | Suitable crop name         |

---

📊 Model Details
Algorithm: Random Forest Classifier (commonly used for this dataset)
Output: Recommended crop name based on input parameters
Trained model saved as model.pkl

🌾 Acknowledgment
Dataset Source: Crop Recommendation Dataset - Kaggle
