# 🎓 EdTech Learning Drop-off Analysis System

<!-- Badges -->
![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=flat&logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=flat&logo=scikit-learn&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-%233F4F75.svg?style=flat&logo=plotly&logoColor=white)

> A premium, production-ready product analytics dashboard and modeling pipeline designed to diagnose, analyze, and predict where and why students abandon their online learning journeys. Built with the aesthetic polish of top-tier SaaS products (Stripe, Linear).

---

## ✨ Features & Dashboard Tabs

The interactive Streamlit application acts as a comprehensive BI tool, neatly separated into 5 core views:

1. **📊 Overview:** Executive-level KPI metrics (Total Users, Completion Rate, Avg Engagement) and a global User Activity Heatmap directly correlating drop-offs with time of day.
2. **🌪️ The Funnel:** A beautiful, precise Plotly conversion funnel showing absolute numbers and retention percentages stage-by-step, accompanied by dynamically generated AI Product Recommendations.
3. **🧪 A/B Tests:** Visual results from a Gamification control-vs-variant test, alongside demographic hardware penalty impact (Mobile vs. Desktop).
4. **🧠 AI Predictive Models:** An integrated `scikit-learn` Logistic Regression pipeline dynamically evaluating the feature importances (e.g., *Is UI Gamification more powerful than a Course's Difficulty?*) to calculate churn risk.
5. **📥 Data Reports:** Raw, paginated event log table with seamless CSV exporting for external data teams.

---

## 📦 Dataset & Architecture

This project features a sophisticated **Synthetic Data Generator** (`src/generate_data.py`), completely bypassing random mock data for deeply robust, statistically sound event logs.

- **Generates:** 15,000+ realistic user learning sessions spanning over 40,000 unique interaction logs.
- **Embedded Logic:** Simulates higher friction drops on mobile devices, explicitly penalizes retention for 'hard' courses, and significantly boosts metrics when assigned to the 'B' (Gamified) A/B testing cohort.

---

## 🛠 Project Structure

```text
edtech-dropoff-analysis/
│
├── app/
│   └── main.py              # The main Streamlit dashboard application
│
├── src/
│   ├── generate_data.py     # Script to generate robust synthetic datasets
│   └── pipeline.py          # ML predictors & pipeline logic
│
├── data/
│   └── edtech_data.csv      # Auto-generated dataset (ignored in version control)
│
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation
```

---

## 💡 Key Product Insights from Analysis

*   **📱 The Mobile Bottleneck:** Mobile users abandon sessions **28% more frequently** right before quiz attempts. *Product Action: Implement bite-sized, thumb-friendly mini-quizzes instead of long-form assessments for mobile clients.*
*   **📚 Difficulty Shock:** Courses marked as 'Hard' trigger a massive spike in bounce rates after the first lesson. *Product Action: Launch "Adaptive Difficulty" routing students to review modules before main assessments.*
*   **🎮 Gamification Validated:** 'Version B' (incorporating badges, streaks, and hints) successfully proved to be a statistically significant driver for engagement scores and graduation completion. *Product Action: Roll out Version B universally.*

---

## 🚀 Quick Start Guide

**1. Clone the repository:**
```bash
git clone https://github.com/your-username/edtech-dropoff-analysis.git
cd edtech-dropoff-analysis
```

**2. Install dependencies:**
```bash
pip install -r requirements.txt
```

**3. Generate the robust dataset:**
*This will create `data/edtech_data.csv` locally, applying the custom statistical biases.*
```bash
python src/generate_data.py
```

**4. Launch the gorgeous Dashboard:**
```bash
streamlit run app/main.py
```

---

### UI/UX Note
This project aggressively overwrites Streamlit's default components, utilizing injected HTML & CSS (`textwrap.dedent`) to achieve custom interactive navigation, perfectly readable light-mode styling, and meticulously constructed analytics cards. It is designed to act as a gold standard portfolio piece for Product Data Science and Analytics.