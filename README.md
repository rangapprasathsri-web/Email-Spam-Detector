# Email Spam Detector

SMS/email spam classifier trained with TF-IDF + Logistic Regression on the SMS Spam Collection dataset and served through a Streamlit web interface.

---

## Tech Stack

- **Language & ML:** Python, `pandas`, `scikit-learn` (`TfidfVectorizer`, `LogisticRegression`), `pickle`
- **Web UI:** Streamlit

---

## Repository Layout

```text
Email-Spam-Detector/
├── SMSSpamCollection   # Labeled tab-separated dataset (5,574 lines: ham / spam)
├── train.ipynb         # Training & evaluation notebook (80/20 split, random_state=42)
├── spam_model.pkl      # Saved LogisticRegression classifier
├── vectorizer.pkl      # Saved TfidfVectorizer (stop_words='english')
└── app.py              # Streamlit prediction UI
```

---

## Model Summary

From the saved output inside `train.ipynb`:

- **Dataset:** `SMSSpamCollection` (`ham` → `0`, `spam` → `1`)
- **Features:** `TfidfVectorizer(stop_words="english")`
- **Classifier:** `LogisticRegression()`
- **Test Accuracy (recorded notebook run):** `0.9570` (`95.70%` on 20% hold-out split)

---

## How to Run

> **Path note:** `app.py` and `train.ipynb` currently use hardcoded Windows paths (`D:\AI_PROJECTS\Email Spam Detector\...`). Update those paths to local relative paths (`spam_model.pkl`, `vectorizer.pkl`, `SMSSpamCollection`) before running on another machine or OS.

```bash
pip install streamlit pandas scikit-learn
streamlit run app.py
```

To retrain the artifacts, open and run `train.ipynb` after updating the dataset path.
