# AI Fake Review Detection & Product Trust Analyzer

## 📌 Project Overview

AI Fake Review Detection & Product Trust Analyzer is a Machine Learning and Natural Language Processing (NLP) based web application designed to detect whether a product review is **Fake** or **Genuine**.

The system analyzes review text using **TF-IDF (Term Frequency-Inverse Document Frequency)** for feature extraction and **Logistic Regression** for classification.

In addition to detecting fake reviews, the application provides a **Product Trust Score** based on the analyzed reviews.

The project also includes an **OCR-based Screenshot Review Analyzer**, which allows users to upload a screenshot of a review, extract the review text automatically, and analyze it using the trained Machine Learning model.

---

## 🎯 Project Objectives

The main objectives of this project are:

- Detect fake and genuine product reviews.
- Analyze multiple product reviews at once.
- Calculate a Product Trust Score.
- Provide prediction confidence for review classification.
- Allow users to upload review screenshots.
- Extract review text from screenshots using OCR.
- Analyze OCR-extracted reviews using the Machine Learning model.
- Provide an easy-to-use interactive web interface.

---

## ✨ Key Features

### 1. Fake Review Detection

The system analyzes a product review and predicts whether it is:

- **Fake**
- **Genuine**

The prediction is generated using a trained Logistic Regression model.

### 2. Multiple Review Analysis

Users can analyze multiple reviews together.

The application provides:

- Total number of reviews
- Number of Fake reviews
- Number of Genuine reviews
- Fake vs Genuine distribution
- Product Trust Score

### 3. Product Trust Score

The application calculates a **Product Trust Score** based on the proportion of genuine reviews.

A higher trust score indicates that a larger percentage of the analyzed reviews are classified as genuine.

The score provides a simple indication of the reliability of the analyzed product reviews.

### 4. Prediction Confidence

The application displays the model's confidence along with the prediction.

Example:

    Prediction: Genuine
    Confidence: 92%

### 5. Screenshot Review Analysis

The application allows users to upload a screenshot containing a product review.

The system performs the following steps:

1. Uploads the screenshot.
2. Extracts text using OCR.
3. Cleans the extracted text.
4. Processes the text using the preprocessing pipeline.
5. Converts the text into TF-IDF features.
6. Sends the features to the trained Logistic Regression model.
7. Predicts whether the review is Fake or Genuine.
8. Displays the prediction and confidence.

---

## 🧠 Machine Learning Approach

The project uses Natural Language Processing and Machine Learning for text classification.

### Text Preprocessing

Before classification, review text is cleaned and prepared.

The preprocessing includes:

- Converting text to lowercase.
- Removing special characters.
- Removing common English stop words.
- Preparing the text for feature extraction.

### Feature Extraction – TF-IDF

The project uses **TF-IDF (Term Frequency-Inverse Document Frequency)** to convert text reviews into numerical feature vectors.

TF-IDF helps identify words that are useful for distinguishing between fake and genuine reviews.

### Classification Algorithm – Logistic Regression

**Logistic Regression** is used as the classification algorithm.

The model classifies each review into one of two categories:

    Fake Review
          OR
    Genuine Review

---

## 📊 Dataset

The project uses the **Fake Reviews Dataset** containing approximately **40,432 review records**.

The main columns used in the dataset include:

| Column | Description |
|---|---|
| `category` | Product/review category |
| `rating` | Review rating |
| `label` | Review classification label |
| `text_` | Review text |

### Dataset Labels

| Label | Meaning |
|---|---|
| `CG` | Fake Review |
| `OR` | Genuine Review |

The `text_` column is used as the main input for text classification.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| TF-IDF | Text feature extraction |
| Logistic Regression | Fake/Genuine classification |
| Streamlit | Web application |
| Tesseract OCR | Text extraction from screenshots |
| Matplotlib | Data visualization |
| Pillow | Image processing |
| VS Code | Development environment |

---

## 📁 Project Structure

    AI_Fake_Review_Detector/
    │
    ├── app/
    │   ├── pages/
    │   │   └── about.py
    │   │
    │   ├── home.py
    │   ├── main.py
    │   ├── preprocessing.py
    │   └── style.css
    │
    ├── data/
    │   ├── fake reviews dataset.csv
    │   └── reviews_sample.csv
    │
    ├── model/
    │   ├── fake_review_model.pkl
    │   ├── tfidf_vectorizer.pkl
    │   └── train_model.py
    │
    ├── screenshots/
    │
    ├── venv/
    │
    └── README.md

---

## ⚙️ Installation and Setup

### Step 1: Open the Project

Open the project folder in **Visual Studio Code**.

### Step 2: Create Virtual Environment

Open the VS Code terminal and run:

    python -m venv venv

### Step 3: Activate Virtual Environment

For Windows:

    venv\Scripts\activate

### Step 4: Install Required Libraries

Install the required Python packages:

    pip install streamlit pandas numpy scikit-learn matplotlib pillow pytesseract joblib

---

## 📷 Tesseract OCR Setup

The Screenshot Review Analysis feature uses **Tesseract OCR**.

Make sure Tesseract OCR is installed on the computer.

The application is configured to use:

    C:\Program Files\Tesseract-OCR\tesseract.exe

If Tesseract is installed in a different location, update the path in `app/main.py`.

---

## ▶️ Running the Application

After activating the virtual environment, run:

    streamlit run app/main.py

The Streamlit application will open in the browser.

---

## 🔄 System Workflow

The overall review detection workflow is:

    User Review
         ↓
    Text Preprocessing
         ↓
    TF-IDF Vectorizer
         ↓
    Logistic Regression Model
         ↓
    Fake / Genuine Prediction
         ↓
    Prediction Confidence
         ↓
    Product Trust Analysis

---

## 📷 Screenshot/OCR Workflow

For screenshot-based review analysis:

    Review Screenshot
           ↓
       Tesseract OCR
           ↓
    Extracted Review Text
           ↓
     Text Preprocessing
           ↓
      TF-IDF Vectorizer
           ↓
    Logistic Regression Model
           ↓
     Fake / Genuine Result
           ↓
    Prediction Confidence

---

## 📈 Model Evaluation

The Machine Learning model is evaluated using classification metrics such as:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

### Final Model

**Machine Learning Algorithm:** Logistic Regression

**Feature Extraction:** TF-IDF

**Classification Task:** Fake vs Genuine Review Classification

### Evaluation Results

Final evaluation values will be added after completing the final model testing.

    Accuracy:     To be added
    Precision:    To be added
    Recall:       To be added
    F1-Score:     To be added

---

## 🧪 Testing

The application should be tested using different types of inputs.

### Review Text Testing

- Genuine product reviews
- Fake-looking product reviews
- Short reviews
- Long reviews
- Reviews containing punctuation
- Reviews containing special characters
- Multiple reviews

### Screenshot Testing

- Clear review screenshots
- Different text sizes
- Different review layouts
- Screenshots containing unnecessary surrounding text
- Different image qualities

### Application Testing

The following components should be checked:

- Home page
- About page
- Review prediction
- Multiple review analysis
- Product Trust Score
- Prediction confidence
- Screenshot upload
- OCR extraction
- Final prediction
- Navigation
- UI layout

---

## 🔐 Limitations

Although the system is designed to identify potentially fake reviews, Machine Learning predictions are not guaranteed to be perfect.

Some limitations include:

- Predictions depend on the quality and diversity of the training dataset.
- New writing styles may be difficult for the model to classify.
- OCR results depend on screenshot quality.
- Blurry or low-resolution screenshots may produce incorrect text extraction.
- A Genuine prediction does not guarantee that a review is actually authentic.
- The Product Trust Score is based on analyzed reviews and should not be treated as an absolute measure of product authenticity.

---

## 🚀 Future Scope

The project can be improved in the future by adding:

- BERT or other Transformer-based models.
- Advanced Deep Learning techniques.
- Multilingual fake review detection.
- Sentiment analysis.
- Aspect-based review analysis.
- Better OCR preprocessing.
- Product-level historical review analysis.
- Real-time review monitoring.
- Browser extension integration.
- Explainable AI for review predictions.
- Larger and more diverse datasets.
- Integration with e-commerce platforms.

---

## 🎓 Conclusion

The **AI Fake Review Detection & Product Trust Analyzer** demonstrates the practical use of Artificial Intelligence, Natural Language Processing, and Machine Learning for detecting potentially fake product reviews.

The system uses **TF-IDF and Logistic Regression** to classify reviews as Fake or Genuine.

The application also provides a **Product Trust Score**, multiple-review analysis, prediction confidence, and an OCR-based screenshot review analysis feature.

This project demonstrates how Machine Learning can be applied to improve transparency and trust in online product reviews.

---

## 👨‍💻 Project Information

**Project Name:** AI Fake Review Detection & Product Trust Analyzer

**Domain:** Artificial Intelligence / Machine Learning / Natural Language Processing

**Application Type:** Machine Learning Web Application

**Main Technologies:** Python, Scikit-learn, TF-IDF, Logistic Regression, Tesseract OCR, Streamlit

**Development Environment:** Visual Studio Code

**Project Type:** Internship Project

---