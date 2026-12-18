# Wafer Fault Detection Using Machine Learning

## 📌 Project Overview

Wafer Fault Detection is an end-to-end Machine Learning project designed to identify potential faults in semiconductor manufacturing using sensor data.

The project analyzes sensor readings collected during the manufacturing process and predicts whether a wafer is functioning normally or contains a fault.

The main objective is to improve manufacturing quality, reduce defective production, and support early fault detection using Machine Learning techniques.

## 🎯 Project Objectives

- Analyze sensor data collected during semiconductor manufacturing.
- Perform data ingestion and preprocessing.
- Handle missing values and transform sensor features.
- Train and evaluate multiple Machine Learning models.
- Select the best-performing classification model.
- Build a Flask web application for predictions.
- Allow users to upload CSV files and download prediction results.
  
🌐 Live Demo
Deployed on Render
Live Application: Wafer Fault Detection – https://sensor-fault-detection-4qc4.onrender.com

You can upload a CSV file containing sensor readings and download the predicted wafer fault results

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Pandas & NumPy | Data Processing |
| Scikit-learn | Machine Learning |
| XGBoost | Classification |
| MongoDB Atlas | Database |
| Flask | Web Framework |
| YAML | Configuration Management |
| Pickle | Model Serialization |
| Git & GitHub | Version Control |
| Docker | Containerization |

## 📂 Project Structure

```text
Sensor-Fault-Detection/
│
├── config/
│   ├── schema.yaml
│   └── model.yaml
│
├── src/
│   ├── components/
│   │   ├── data_ingestion.py
│   │   ├── data_transformation.py
│   │   └── model_trainer.py
│   │
│   ├── pipeline/
│   │   ├── training_pipeline.py
│   │   └── prediction_pipeline.py
│   │
│   ├── constant/
│   ├── utils/
│   ├── exception.py
│   └── logger.py
│
├── templates/
│   └── upload_file.html
│
├── artifact/
├── prediction_artifacts/
├── predictions/
│
├── app.py
├── main.py
├── setup.py
├── requirements.txt
├── Dockerfile
└── README.md
```

## ⚙️ Project Workflow

1. **Data Ingestion:** Fetch sensor data from MongoDB Atlas and store it for further processing.
2. **Data Transformation:** Handle missing values, perform preprocessing, scaling, and split the dataset.
3. **Model Training:** Train different classification algorithms.
4. **Model Evaluation:** Evaluate models using suitable performance metrics.
5. **Model Saving:** Save the trained model and preprocessing object using Pickle.
6. **Prediction Pipeline:** Load the saved model and generate predictions for new sensor data.
7. **Flask Application:** Provide a web interface to upload CSV files and download prediction results.

## 🤖 Machine Learning Algorithms

The project explores the following classification algorithms:

- Random Forest Classifier
- Gradient Boosting Classifier
- Support Vector Classifier (SVC)
- XGBoost Classifier

The best-performing model is selected based on evaluation results.

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/prashant311204/Sensor-Fault-Detection.git
```

### 2. Navigate to Project Directory

```bash
cd Sensor-Fault-Detection
```

### 3. Create Virtual Environment

```bash
conda create -n sensor python=3.8 -y
```

### 4. Activate Environment

```bash
conda activate sensor
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Configure your MongoDB connection string and other required environment variables before running the project.

### 7. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## 🌐 Flask Application

The project provides three main routes:

| Route | Description |
|---|---|
| `/` | Home page |
| `/train` | Starts the model training pipeline |
| `/predict` | Upload CSV and generate predictions |

## 📊 Prediction

Users can upload a CSV file containing sensor readings through the Flask web interface.

The prediction pipeline:
- Loads the trained model.
- Loads the preprocessing object.
- Processes uploaded sensor data.
- Predicts wafer quality.
- Generates a downloadable CSV prediction file.

## 📦 Model Artifacts

- `model.pkl` – Trained Machine Learning model.
- `preprocessor.pkl` – Data preprocessing object.
- `prediction_file.csv` – Generated prediction results.

## 🚀 Future Improvements

- Deploy the application on a cloud platform.
- Improve model performance through hyperparameter tuning.
- Build an interactive monitoring dashboard.
- Implement automated model retraining.
- Add model performance monitoring.


## 👨‍💻 Author

Prashant Kumar Puri

B.Tech – Artificial Intelligence and Machine Learning


GitHub:https://github.com/prashant311204

LinkedIn:https://www.linkedin.com/in/prashant-kumar-puri-4a9172320/

Email:prashantkumarpuri1@gmail.com
