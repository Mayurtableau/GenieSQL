# 🧞 GeniSQL — Natural Language SQL Assistant

**GeniSQL** is a Streamlit web app that turns plain-English questions into SQL queries, runs them against a SQLite database, and visualises the results — all powered by **Google Gemini 2.5 Flash**.

---

## 🚀 Features

| Feature | Status |
|---|---|
| Natural Language → SQL (Google Gemini 2.5 Flash) | ✅ Working |
| User Registration & Login (SHA-256 hashed passwords) | ✅ Working |
| Per-user query history (saved to SQLite) | ✅ Working |
| Table schema auto-detection | ✅ Working |
| Multi-table selection before querying | ✅ Working |
| Result table display (`st.dataframe`) | ✅ Working |
| Bar / Line / Area / Donut chart visualisation (Altair) | ✅ Working |
| Demo SQLite database with seeded data | ✅ Working |
| Dark-theme custom UI | ✅ Working |
| Query dashboard (favorites, delete, CSV export) | 🔧 In progress (`dashboard.py`) |

---

## 🗂️ Project Structure

```
GeniSQL/
├── app.py              # Main Streamlit app (login, NL→SQL, charts, history)
├── user_auth.py        # User registration, login, query-history persistence
├── query_runner.py     # Executes raw SQL against demo.db
├── test_db.py          # Reads and returns the live table schema
├── db_config.py        # Central DB path config
├── db_utils.py         # Dashboard helpers (favorites, delete, CSV export)
├── dashboard.py        # User query-dashboard UI (WIP)
├── setup_demo_db.py    # One-time script to create & seed demo.db
├── .env                # API keys (not committed)
└── README.md
```

---

## 🧱 Tech Stack

- **Python 3.12**
- **Streamlit** — UI framework
- **Google Gemini 2.5 Flash** (`google-genai`) — NL → SQL generation
- **SQLite** — local database (demo data + user/history store)
- **Altair** — interactive charts
- **python-dotenv** — environment variable management

---

## ⚡ Getting Started

### 1. Prerequisites

- Python 3.9+
- A [Google AI Studio](https://aistudio.google.com/) API key

### 2. Clone & install

```bash
git clone https://github.com/Mayurtableau/GeniSQL.git
cd GeniSQL
python -m venv venv
.\venv\Scripts\activate       # Windows
# source venv/bin/activate    # Linux / Mac
pip install -r requirements.txt
```

### 3. Configure environment

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_google_gemini_api_key_here
```

### 4. Create the demo database

```bash
python setup_demo_db.py
```

This creates `demo.db` with three seeded tables:

| Table | Rows | Key columns |
|---|---|---|
| `customers` | 10 | customer_id, name, region, signup_date |
| `products` | 10 | product_id, product_name, category, price |
| `orders` | 20 | order_id, customer_id, product_id, quantity, order_date, total_amount |

### 5. Run the app

```bash
streamlit run app.py
```

Open **http://localhost:8501** in your browser.

---

## 🖥️ Usage

1. **Register** a new account or **Login** with existing credentials.
2. **Select tables** from the multi-select dropdown.
3. **Type your question** in plain English — e.g. *"Show total sales by region"*.
4. **Choose a chart type** (Bar, Line, Area, Donut) or leave as *None*.
5. GeniSQL generates the SQL, runs it, and shows the result table + chart.
6. Your query history is saved and shown below the main interface.

---

## 🔒 Security Notes

- Passwords are stored as SHA-256 hashes — never in plain text.
- The `.env` file (containing your API key) is excluded from version control via `.gitignore`.
- `demo.db` and `query_history.db` are excluded from the repository.

---

## 🤝 Contributing

1. Fork this repository.
2. Create a feature branch: `git checkout -b feature/your-feature`.
3. Commit your changes: `git commit -m "Add your feature"`.
4. Push: `git push origin feature/your-feature`.
5. Open a Pull Request.

---

## 📬 Contact

- **Email**: Mayurrr2019@outlook.com
- **GitHub**: [@Mayurtableau](https://github.com/Mayurtableau)

---

## 📄 License

This project is licensed under the **MIT License**.
