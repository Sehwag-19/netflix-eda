# 🎬 Netflix Content EDA + Interactive Dashboard

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red?logo=streamlit)
![Plotly](https://img.shields.io/badge/Plotly-5.14+-3F4F75?logo=plotly)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-150458?logo=pandas)
![License](https://img.shields.io/badge/License-MIT-green)

An end-to-end **Exploratory Data Analysis** project on Netflix's content catalogue, featuring a fully interactive Streamlit dashboard deployed on Render. Built as **Project 1/5** of my Data Science portfolio.

---

## 🚀 Live Demo

> **[View Live Dashboard →](https://your-app-name.onrender.com)**  
> *(Deploy instructions below)*

---

## 📸 Preview

| EDA Notebook | Streamlit Dashboard |
|---|---|
| ![notebook](assets/preview_notebook.png) | ![dashboard](assets/preview_dashboard.png) |

---

## 📊 Key Insights Uncovered

- **70% of Netflix content is Movies**, TV Shows make up the remaining 30%
- **United States, India, and United Kingdom** are the top 3 content-producing countries
- Netflix content additions peaked in **2019–2020** before a slight dip
- **TV-MA** is the most common rating — Netflix skews toward mature content
- Average movie duration is approximately **100 minutes**
- Most content is added in **July and December** (holiday & mid-year strategy)

---

## 🗂️ Project Structure

```
netflix-eda/
│
├── app.py                    # Streamlit dashboard (main entry point)
│
├── notebooks/
│   └── eda_analysis.ipynb    # Step-by-step EDA notebook
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py        # Dataset loading (local / Kaggle / demo)
│   ├── preprocessing.py      # Cleaning & feature engineering
│   └── analysis.py           # Summary stats & helper functions
│
├── data/                     # Raw data (gitignored — see Data section)
│   └── netflix_titles.csv    # Place the Kaggle CSV here
│
├── assets/                   # Saved chart images
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Setup & Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/netflix-eda.git
cd netflix-eda
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Get the dataset

**Option A — Kaggle CLI (recommended)**
```bash
pip install kaggle
# Place your kaggle.json API key at ~/.kaggle/kaggle.json
kaggle datasets download -d shivamb/netflix-shows --unzip -p data/
```

**Option B — Manual download**  
Download from [Kaggle: Netflix Movies and TV Shows](https://www.kaggle.com/datasets/shivamb/netflix-shows)  
Place `netflix_titles.csv` inside the `data/` folder.

**Option C — No download needed**  
The app auto-generates a realistic synthetic dataset if no CSV is found — great for a quick demo!

### 5. Run the Streamlit dashboard
```bash
streamlit run app.py
```
Open [http://localhost:8501](http://localhost:8501) in your browser.

### 6. Run the Jupyter notebook (optional)
```bash
jupyter notebook notebooks/eda_analysis.ipynb
```

---

## ☁️ Deploy to Render (Free)

1. Push this repo to GitHub
2. Go to [render.com](https://render.com) → **New Web Service**
3. Connect your GitHub repo
4. Set the following:

| Field | Value |
|---|---|
| Build Command | `pip install -r requirements.txt` |
| Start Command | `streamlit run app.py --server.port $PORT --server.address 0.0.0.0` |
| Environment | Python 3 |

5. Click **Deploy** — your dashboard will be live in ~2 minutes!

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| **Pandas** | Data loading, cleaning, transformation |
| **NumPy** | Numerical operations |
| **Matplotlib / Seaborn** | Static visualisations in notebook |
| **Plotly** | Interactive charts in dashboard |
| **Streamlit** | Dashboard framework |
| **Kaggle API** | Dataset download |

---

## 📈 Features

- [x] Automated data cleaning pipeline (duplicates, nulls, type parsing)
- [x] Feature engineering (decade, month added, duration in minutes)
- [x] 10+ interactive Plotly visualisations
- [x] Sidebar filters (type, year range, country)
- [x] KPI metric cards
- [x] Raw data explorer with live search
- [x] Synthetic fallback data (works without any download)
- [x] Deployable on Render for free

---

## 📚 Dataset

- **Source:** [Netflix Movies and TV Shows — Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows)
- **Records:** ~8,800 titles
- **Columns:** show_id, type, title, director, cast, country, date_added, release_year, rating, duration, listed_in, description

---

## 🤝 Connect

**[LinkedIn](https://linkedin.com/in/YOUR_PROFILE)** · **[GitHub](https://github.com/YOUR_USERNAME)**

---

*Part of a 5-project Data Science Portfolio — built to demonstrate end-to-end data skills from EDA to ML to deployment.*
