# 📱 SMS Spam Detector

A machine-learning based SMS spam detection application that classifies messages as **Spam** or **Legitimate (Ham)** using character-level TF-IDF features and Logistic Regression.

The project includes a complete machine learning pipeline, dataset preprocessing, model evaluation, an interactive Tkinter GUI, and a standalone Windows executable built with PyInstaller.

---

## 🚀 Project Overview

SMS spam is a common form of unwanted communication that can contain advertisements, fraudulent offers, malicious links, and other unsolicited content.

This project builds an end-to-end SMS spam classification system that:

- Cleans and combines multiple SMS datasets
- Removes duplicate messages
- Handles class imbalance
- Converts SMS messages into numerical features using **Character-level TF-IDF**
- Trains a **Logistic Regression** classifier
- Evaluates the model using standard classification metrics
- Provides an interactive desktop GUI
- Displays spam probability and classification confidence
- Packages the application into a standalone Windows `.exe`

---

## ✨ Features

### 🧠 Machine Learning

- Character-level TF-IDF feature extraction
- Character n-grams from **3 to 5 characters**
- Logistic Regression classifier
- Balanced class weights
- Probability-based prediction
- Confusion matrix and classification report
- Duplicate detection and removal

### 🖥️ Desktop Application

The project includes a Tkinter-based graphical interface with:

- Message input area
- Character counter
- Animated analysis pipeline
- Input → Vectorizing → Classifying visualization
- Animated progress indicator
- Spam probability display
- Confidence classification
- Spam / legitimate result visualization
- Clear button
- Keyboard shortcuts
- Responsive animation handling

### 📦 Windows Executable

The application can be packaged into a standalone Windows application using **PyInstaller**.

The packaged application does not require the user to open PyCharm or manually run Python code.

---

# 🧠 Machine Learning Pipeline

```text
Raw SMS Datasets
       │
       ▼
Data Cleaning
       │
       ▼
Label Normalization
       │
       ▼
Duplicate Removal
       │
       ▼
Final Dataset
       │
       ▼
Train / Test Split
       │
       ▼
Character-level TF-IDF
       │
       ▼
Logistic Regression
       │
       ▼
Model Evaluation
       │
       ▼
Final Model + Vectorizer
       │
       ▼
Tkinter Application
```


🧪 Testing

The application was tested against several categories of input, including:

- Empty messages
- Whitespace-only input
- Very short messages
- Long messages
- Very long messages
- Emoji-heavy messages
- URLs
- Phone numbers
- Special characters
- Promotional messages
- Indian-style SMS
- WhatsApp-style messages
- Hinglish messages
- Rapid button clicking
- Clearing during analysis
- Keyboard shortcuts
- Standalone Windows executable

The packaged executable was also tested independently from the development environment.

⚠️ Limitations

Although the model achieved 98.54% accuracy on the held-out test set, accuracy alone does not guarantee perfect real-world spam detection.

Potential limitations include:

Very short messages provide limited information.
New spam patterns may not resemble the training data.
Some legitimate promotional messages may resemble spam.
Some spam messages may resemble ordinary conversations.
Probability values are model estimates, not guaranteed certainty.
The model is trained specifically for SMS-style text and may not generalize to every type of communication.

This application should therefore be treated as a classification tool rather than a guaranteed spam filter.


🔮 Future Improvements

Possible future improvements include:

Larger and more diverse datasets
More recent spam samples
Hyperparameter optimization
Comparison with Linear SVM and Naive Bayes
Ensemble models
Better probability calibration
Multilingual SMS support
Improved GUI themes
Model versioning
Automated unit testing
Cross-platform packaging
Model explainability
Real-time dataset updates


🛠️ Technologies Used:
Python
Pandas
NumPy
Scikit-learn
SciPy
Joblib
Tkinter
PyInstaller

🤖 Machine Learning:
TF-IDF
Logistic Regression
Classification Metrics
Confusion Matrix

👨‍💻 Developer

Raunak Jaiswal

Built as a machine-learning and Python project focusing on:

Data preprocessing
Feature engineering
Classification
Model evaluation
Desktop application development
Application packaging


📄 License

This project is released under the license included in the repository.

Dataset licenses and attribution requirements remain subject to their respective original sources.

⭐ Project Summary

A complete end-to-end SMS spam classification project:
6,156 final unique messages
        ↓
Character TF-IDF (3–5)
        ↓
Logistic Regression
        ↓
98.54% test accuracy
        ↓
Animated Tkinter GUI
        ↓
Standalone Windows EXE

Developed by Raunak Jaiswal
