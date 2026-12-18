# Energy Efficiency Prediction System Using Artificial Neural Network (ANN)

## Project Overview
This project focuses on predicting building energy efficiency using an Artificial Neural Network (ANN). It uses the Energy Efficiency Dataset to predict the Heating Load of buildings based on different building design features.

The trained ANN model is integrated with a Flask web application that allows users to enter building parameters and receive heating load predictions through an interactive website.

## Objectives
- Understand and implement Artificial Neural Networks.
- Perform data preprocessing and feature transformation.
- Train and evaluate an ANN model.
- Predict building Heating Load.
- Deploy the trained model using Flask.
- Develop a user-friendly prediction website.

## Dataset Description
**Dataset:** Energy Efficiency Dataset

The dataset contains building design features and their corresponding heating and cooling loads.

### Input Features
1. Relative Compactness
2. Surface Area
3. Wall Area
4. Roof Area
5. Overall Height
6. Orientation
7. Glazing Area
8. Glazing Area Distribution

### Target Variable
- Heating Load (Y1)

**Dataset Source:**  
https://archive.ics.uci.edu/dataset/242/energy+efficiency

## Technologies Used
- Python
- TensorFlow / Keras
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- Flask
- HTML
- CSS
- Google Colab

## Project Structure

```text
Energy-Efficiency-Prediction-ANN/
│
├── app.py
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── artifacts/
│   ├── ann_heating_load_model.keras
│   └── preprocessor.pkl
│
├── screenshots/
│
├── requirements.txt
└── README.md
```

## Project Workflow

### 1. Data Loading
The Energy Efficiency Dataset is loaded using Pandas.

### 2. Data Preprocessing
The input features are prepared and transformed using Scikit-learn preprocessing techniques.

### 3. ANN Model Development
An Artificial Neural Network is developed using TensorFlow and Keras.

### 4. Model Training
The ANN model is trained using the prepared dataset.

### 5. Model Evaluation
The model's performance is evaluated using regression evaluation metrics such as RMSE and MAE.

### 6. Model Saving
The trained ANN model and preprocessing object are saved for future predictions.

### 7. Flask Web Application
Flask is used to connect the trained ANN model with a web-based prediction interface.

### 8. Prediction
Users enter building design features into the website and receive the predicted Heating Load.

## How to Run the Project

### Step 1: Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open Project Folder

```bash
cd Energy-Efficiency-Prediction-ANN
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run Flask Application

```bash
python app.py
```

### Step 5: Open Website

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

## Screenshots

Project screenshots can be found in the `screenshots/` folder.

- Dataset and preprocessing
- ANN model training
- Model evaluation
- Flask web application
- Prediction interface
- Prediction results

## Conclusion

This project demonstrates how Artificial Neural Networks can be used for predicting building Heating Load. It combines machine learning, data preprocessing, model evaluation, and Flask web development into a practical Energy Efficiency Prediction System.

## Author

**Faisal Mustafa Sheikh**

BS Artificial Intelligence Student

## License

This project is developed for educational and academic purposes.
