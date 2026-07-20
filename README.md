# AI-Driven Phishing Email Detection using NLP

## 📌 Project Overview

Phishing emails are one of the most common cyber threats, aiming to steal sensitive information such as passwords, banking credentials, and personal data. This project presents an AI-driven phishing email detection system that uses Natural Language Processing (NLP) and Machine Learning to automatically classify emails as **Phishing** or **Legitimate**.

The system preprocesses email text, extracts meaningful features using TF-IDF vectorization, and applies multiple machine learning algorithms. Among the evaluated models, the Random Forest classifier achieved the highest accuracy and was selected for deployment.

---

## 🚀 Features

- Detects phishing and legitimate emails
- NLP-based text preprocessing
- TF-IDF feature extraction
- Multiple Machine Learning models
- Real-time prediction using Streamlit
- User-friendly web interface
- Model performance evaluation
- ROC Curve and Confusion Matrix visualization

---

## 🛠 Technologies Used

- Python
- Natural Language Processing (NLTK)
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- WordCloud
- Joblib
- Streamlit

---

## 📂 Project Structure

```text
AI-Driven-Phishing-Email-Detection/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   └── phishing_email.csv
│
├── models/
│   ├── phishing_random_forest.pkl
│   └── tfidf_vectorizer.pkl
│
├── notebooks/
│   └── phishing_detection.ipynb
│
├── outputs/
│   ├── confusion_matrix.png
│   ├── roc_curve.png
│   ├── phishing_wordcloud.png
│   └── legitimate_wordcloud.png
│
└── assets/
```

---

## 📊 Dataset

The dataset consists of phishing and legitimate emails.

**Dataset Statistics**

- Total Emails: **82,486**
- Legitimate Emails: **39,595**
- Phishing Emails: **42,891**
- Duplicate Records Removed: **408**
- Missing Values: **0**

---

## ⚙️ Data Preprocessing

The following preprocessing techniques were applied:

- Lowercase conversion
- HTML tag removal
- URL removal
- Email address removal
- Punctuation removal
- Number removal
- Stopword removal
- Lemmatization
- Duplicate removal

---

## 🧠 Machine Learning Models

The following supervised learning algorithms were implemented:

- Logistic Regression
- Multinomial Naïve Bayes
- Random Forest
- Multi-Layer Perceptron (Neural Network)

---

## 📈 Model Performance

| Model | Accuracy | Precision | Recall | F1 Score |
|--------|---------:|----------:|--------:|----------:|
| Logistic Regression | 97.92% | 97.77% | 98.26% | 98.02% |
| Naïve Bayes | 95.44% | 97.87% | 93.29% | 95.52% |
| **Random Forest** | **98.43%** | **98.51%** | **98.48%** | **98.49%** |
| Neural Network | 98.15% | 98.08% | 98.39% | 98.23% |

The Random Forest classifier achieved the best overall performance and was selected as the final model.

---

## 💻 Streamlit Application

The web application allows users to:

- Paste email content
- Predict whether an email is phishing or legitimate
- Display prediction confidence
- Provide a simple and interactive interface

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/AI-Driven-Phishing-Email-Detection.git
```

Move to the project directory:

```bash
cd AI-Driven-Phishing-Email-Detection
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

---

## 📊 Evaluation Metrics

The models were evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- ROC Curve

---

## 🔮 Future Enhancements

- Deep Learning (LSTM/BERT) models
- URL and attachment analysis
- Real-time email scanning
- Browser extension integration
- API-based deployment
- Explainable AI (XAI) for prediction interpretation

---

## 📚 References

1. I. Goodfellow, Y. Bengio, and A. Courville, *Deep Learning*. MIT Press, 2016.
2. C. M. Bishop, *Pattern Recognition and Machine Learning*. Springer, 2006.
3. Scikit-learn Documentation: https://scikit-learn.org/
4. NLTK Documentation: https://www.nltk.org/
5. Streamlit Documentation: https://docs.streamlit.io/

---

## 👨‍💻 Author

**Rishabh Mittal**

M.Tech (Engineering Systems)

Dayalbagh Educational Institute, Agra

---

## 📜 License

This project is intended for educational and research purposes.
