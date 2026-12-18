# 🔮 NEXUS // 3D Neural Data Studio

An interactive, dark-mode data analytics and AI studio built with **Python**, **Streamlit**, and **Plotly 3D**. Upload any raw CSV dataset to explore multi-dimensional 3D scatter galaxies, auto-clean missing values, inspect correlation matrices, and query your data using an integrated AI analyst.

🌐 **Live App:** [Launch NEXUS Studio]([https://streamlit.app](https://a-app-app-gnjhrz2xyecuqqj7np5hhb.streamlit.app/))

---

### ✨ Key Features

- **🌌 3D Hologram Galaxy:** Interactive 360° rotatable 3D scatter visualization mapping up to four data dimensions (`X`, `Y`, `Z`, and `Color` clustering) using Plotly.
- **🧹 1-Click Auto Data Cleaner:** Automatically strips duplicate rows, imputes missing numeric values with column medians, and sanitizes categorical nulls with instant CSV export.
- **🔥 Correlation & Radar Matrix:** Side-by-side statistical correlation heatmap and normalized multi-metric radar fingerprint.
- **🤖 Autonomous AI Analyst:** Dual-mode data assistant featuring a built-in instant executive report generator and optional **Google Gemini (`gemini-1.5-flash`)** integration for natural-language data querying.

---

### 🛠️ Tech Stack

- **Frontend & UI:** Streamlit, Custom Glassmorphism CSS
- **Data Processing:** Pandas, NumPy
- **Visualizations:** Plotly Express, Plotly Graph Objects
- **AI Integration:** Google Generative AI SDK

---

### 🚀 Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd a-streamlit-app
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the Streamlit server:**
   ```bash
   streamlit run app.py
   ```
