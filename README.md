# 📩 Email AI System

An end-to-end **Email Intelligence System** that automatically **fetches emails, classifies them using NLP rules, extracts key information, stores everything in a database, and visualizes results in an interactive dashboard**.

This project demonstrates a clean, modular, production-style Python pipeline combining **email ingestion, text classification, information extraction, persistence, and analytics UI**.

---

## 🚀 Features

* 📥 **Email Ingestion** via IMAP (Gmail / Outlook supported)
* 🧠 **Rule-based Email Classification** (Interview, Offer, Rejection, Work, etc.)
* 🗓️ **Information Extraction** (Interview dates from email body)
* 🗄️ **SQLite Database Storage** using SQLAlchemy
* 📊 **Streamlit Dashboard** for real-time email monitoring
* 🔁 **Idempotent Inserts** using unique email IDs

---

## 🧱 Project Architecture

```
EMAIL_AI_SYSTEM/
│
├── main.py              # Orchestrates the full pipeline
├── email_reader.py      # Fetches emails via IMAP
├── classifier.py        # Categorizes emails
├── extractor.py         # Extracts interview dates
├── database.py          # Database schema & engine
├── dashboard.py         # Streamlit analytics dashboard
├── emails.db            # SQLite database (auto-created)
├── config.env           # Email credentials (not committed)
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone <repo-url>
cd EMAIL_AI_SYSTEM
```

### 2️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

**Key Libraries Used**

* streamlit
* sqlalchemy
* pandas
* dateparser
* python-dotenv

---

## 🔐 Environment Configuration

Create a `config.env` file in the root directory:

```
EMAIL_HOST=imap.gmail.com
EMAIL_USER=your_email@gmail.com
EMAIL_PASS=your_app_password
```

⚠️ Use **App Passwords** for Gmail / Outlook.

---

## ▶️ Running the Pipeline

### Step 1: Fetch, Classify & Store Emails

```bash
python main.py
```

This will:

* Fetch recent emails
* Classify each email
* Extract interview dates
* Store everything into `emails.db`

---

### Step 2: Launch the Dashboard

```bash
streamlit run dashboard.py
```

Dashboard displays:

* Received date
* Sender
* Subject
* Email body
* Classified category

---

## 🧠 Email Classification Logic

Categories include:

* `INTERVIEW`
* `JOB_APPLICATION`
* `OFFER`
* `REJECTION`
* `WORK`
* `OTHER`

Classification is currently **rule-based**, making it:

* Transparent
* Fast
* Easy to upgrade to ML / LLM-based models

---

## 🗄️ Database Schema

| Column         | Description       |
| -------------- | ----------------- |
| email_id       | Unique identifier |
| from_email     | Sender address    |
| subject        | Email subject     |
| category       | Classified label  |
| body           | Email content     |
| received_date  | Timestamp         |
| interview_date | Extracted date    |

---

## 🔮 Future Enhancements

* 🤖 Replace rules with **ML / Transformer models**
* 📬 Auto-reply suggestions using LLMs
* 🔔 Smart notifications for interviews/offers
* ☁️ Cloud deployment (AWS / GCP)
* 🔍 Semantic search over emails

---

## 👨‍💻 Author

**Swapnil**
Data Scientist | Generative AI | Agentic AI | ML Systems

---

## ⭐ If you find this useful

Give it a ⭐ and feel free to fork or extend it!
