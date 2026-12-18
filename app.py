import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import time

# Optional Gemini AI import
try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="NEXUS AI // 3D Neural Data Studio",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM CYBERPUNK / GLASSMORPHISM CSS ---
st.markdown("""
<style>
    /* Dark futuristic background */
    .stApp {
        background: radial-gradient(circle at 15% 50%, #13112b 0%, #090a11 50%, #050508 100%);
        color: #e2e8f0;
    }
    /* Glowing Hero Title */
    .hero-title {
        font-size: 3rem;
        font-weight: 900;
        background: linear-gradient(90deg, #00f2fe 0%, #4facfe 40%, #f093fb 80%, #f5576c 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0px;
        letter-spacing: -1px;
    }
    .hero-sub {
        color: #94a3b8;
        font-size: 1.1rem;
        margin-bottom: 25px;
    }
    /* Glassmorphism Metric Cards */
    div[data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(0, 242, 254, 0.25);
        box-shadow: 0 8px 32px 0 rgba(0, 242, 254, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 16px;
        padding: 18px;
        transition: transform 0.2s ease;
    }
    div[data-testid="stMetric"]:hover {
        transform: translateY(-4px);
        border-color: #f093fb;
    }
    /* Custom Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        background-color: rgba(255,255,255,0.02);
        padding: 8px;
        border-radius: 14px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 10px 20px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# --- HEADER ---
st.markdown('<p class="hero-title">🔮 NEXUS // 3D Neural Data Studio</p>', unsafe_allow_html=True)
st.markdown('<p class="hero-sub">Autonomous 3D Data Visualization, Auto-Cleaning & AI Intelligence Engine</p>', unsafe_allow_html=True)

# --- SIDEBAR CONTROLS ---
with st.sidebar:
    st.markdown("## ⚡ Control Deck")
    uploaded_file = st.file_uploader("📂 Drop Any CSV Dataset", type=["csv"])
    
    st.divider()
    st.markdown("### 🧠 AI Engine Mode")
    api_key = st.text_input("Google Gemini API Key (Optional)", type="password", help="Free key from https://google.com for live LLM reasoning. Leave blank for Built-in Neural Engine!")
    
    st.divider()
    st.markdown("### 🎛️ Quick Actions")
    auto_clean = st.toggle("✨ Auto-Clean Missing & Duplicates", value=False)
    st.caption("Built with Python • Streamlit • Plotly 3D • Gemini AI")

# --- LOAD OR GENERATE DATASET ---
@st.cache_data
def generate_cosmic_data():
    np.random.seed(99)
    n = 150
    categories = np.random.choice(["Quantum AI", "Robotics", "FinTech", "BioMed", "SpaceTech"], n)
    revenue = np.random.uniform(10, 500, n)
    growth = revenue * np.random.uniform(0.2, 0.8, n) + np.random.normal(0, 25, n)
    efficiency = np.random.uniform(50, 99.9, n)
    risk_score = 100 - efficiency + np.random.normal(0, 8, n)
    df = pd.DataFrame({
        "Sector": categories,
        "Revenue_M": np.round(revenue, 2),
        "Growth_Index": np.round(growth, 2),
        "Efficiency_Pct": np.round(efficiency, 2),
        "Risk_Score": np.round(np.clip(risk_score, 1, 99), 2)
    })
    # Inject few missing values so Auto-Clean demo looks cool
    df.loc[3, "Revenue_M"] = np.nan
    df.loc[12, "Growth_Index"] = np.nan
    return df

if uploaded_file is not None:
    raw_df = pd.read_csv(uploaded_file)
    source_name = uploaded_file.name
else:
    raw_df = generate_cosmic_data()
    source_name = "NEXUS_Tech_Ecosystem_2026.csv"

df = raw_df.copy()

# Auto-Cleaning Logic
cleaned_msg = None
if auto_clean:
    before_rows = len(df)
    before_nulls = int(df.isnull().sum().sum())
    df = df.drop_duplicates()
    for col in df.select_dtypes(include=[np.number]).columns:
        df[col] = df[col].fillna(df[col].median())
    for col in df.select_dtypes(exclude=[np.number]).columns:
        df[col] = df[col].fillna("Unknown")
    cleaned_msg = f"⚡ Auto-Cleaned! Removed {before_rows - len(df)} duplicates & healed {before_nulls} missing values."

if cleaned_msg:
    st.toast(cleaned_msg, icon="✨")
    st.success(cleaned_msg)

# --- TOP NEON METRICS ---
m1, m2, m3, m4 = st.columns(4)
m1.metric("📡 Active Source", source_name[:18] + "..." if len(source_name) > 18 else source_name)
m2.metric("🧬 Total Records", f"{df.shape[0]:,}")
m3.metric("📐 Dimensions", f"{df.shape[1]} Cols")
null_count = int(df.isnull().sum().sum())
m4.metric("🛡️ Data Health", "100% Optimal" if null_count == 0 else f"{null_count} Nulls")

st.write("")

# --- MAIN WORKSPACE TABS ---
tab1, tab2, tab3, tab4 = st.tabs([
    "🌌 3D Hologram Galaxy",
    "🔥 Correlation & Radar Matrix",
    "🤖 Autonomous AI Analyst",
    "💾 Data Vault & Export"
])

numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
cat_cols = df.select_dtypes(exclude=[np.number]).columns.tolist()

# === TAB 1: 3D INTERACTIVE GALAXY ===
with tab1:
    st.subheader("🌌 Interactive 3D Multi-Dimensional Space")
    st.caption("Drag to rotate 360°, scroll to zoom, and hover over nodes to inspect hidden patterns.")
    
    if len(numeric_cols) >= 3:
        c1, c2, c3, c4 = st.columns(4)
        x_axis = c1.selectbox("X-Axis", numeric_cols, index=0)
        y_axis = c2.selectbox("Y-Axis", numeric_cols, index=1)
        z_axis = c3.selectbox("Z-Axis", numeric_cols, index=2)
        color_by = c4.selectbox("Cluster / Color By", cat_cols + numeric_cols, index=0)

        fig_3d = px.scatter_3d(
            df, x=x_axis, y=y_axis, z=z_axis,
            color=color_by,
            size=numeric_cols[0] if (df[numeric_cols[0]] > 0).all() else None,
            opacity=0.85,
            template="plotly_dark",
            color_discrete_sequence=px.colors.qualitative.Vivid
        )
        fig_3d.update_layout(
            height=620,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            scene=dict(
                xaxis=dict(backgroundcolor="rgba(15,23,42,0.4)", gridcolor="#1e293b"),
                yaxis=dict(backgroundcolor="rgba(15,23,42,0.4)", gridcolor="#1e293b"),
                zaxis=dict(backgroundcolor="rgba(15,23,42,0.4)", gridcolor="#1e293b"),
            ),
            margin=dict(l=0, r=0, t=30, b=0)
        )
        st.plotly_chart(fig_3d, use_container_width=True)
    elif len(numeric_cols) >= 1:
        st.info("3D Galaxy ke liye kam se kam 3 numeric columns chahiye. Aapke data ke liye 2D Neon Area Chart dikhaya ja raha hai:")
        fig_2d = px.area(df, y=numeric_cols[0], template="plotly_dark", color_discrete_sequence=["#00f2fe"])
        st.plotly_chart(fig_2d, use_container_width=True)
    else:
        st.warning("Is dataset me numeric columns nahi hain.")

# === TAB 2: CORRELATION & RADAR MATRIX ===
with tab2:
    col_left, col_right = st.columns(2)
    
    with col_left:
        st.subheader("🔥 Neural Correlation Heatmap")
        if len(numeric_cols) >= 2:
            corr = df[numeric_cols].corr()
            fig_heat = px.imshow(
                corr, text_auto=".2f",
                color_continuous_scale="Magma",
                template="plotly_dark"
            )
            fig_heat.update_layout(paper_bgcolor="rgba(0,0,0,0)", height=450)
            st.plotly_chart(fig_heat, use_container_width=True)
        else:
            st.info("Heatmap ke liye kam se kam 2 numeric columns chahiye.")

    with col_right:
        st.subheader("🕸️ Multi-Metric Radar Fingerprint")
        if len(numeric_cols) >= 3:
            means = df[numeric_cols[:5]].mean()
            norm_means = (means / means.max()) * 100
            fig_radar = go.Figure(data=go.Scatterpolar(
                r=norm_means.values,
                theta=norm_means.index,
                fill='toself',
                line_color='#00f2fe',
                fillcolor='rgba(0, 242, 254, 0.25)'
            ))
            fig_radar.update_layout(
                polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                height=450
            )
            st.plotly_chart(fig_radar, use_container_width=True)

# === TAB 3: AUTONOMOUS AI ANALYST ===
with tab3:
    st.subheader("🤖 Ask NEXUS AI Anything About Your Data")
    
    # Auto Insights Button
    if st.button("⚡ Generate Instant Executive Report"):
        with st.spinner("Scanning neural patterns..."):
            time.sleep(0.8)
            insights = []
            if numeric_cols:
                top_col = numeric_cols[0]
                insights.append(f"📈 **Peak Performance:** `{top_col}` reaches a maximum of **{df[top_col].max():,.2f}** (Average: **{df[top_col].mean():,.2f}**).")
            if len(numeric_cols) >= 2:
                corr_matrix = df[numeric_cols].corr().abs()
                np.fill_diagonal(corr_matrix.values, 0)
                max_pair = corr_matrix.unstack().idxmax()
                max_val = corr_matrix.unstack().max()
                insights.append(f"🔗 **Strongest Hidden Link:** `{max_pair[0]}` and `{max_pair[1]}` have a **{max_val*100:.1f}%** correlation strength.")
            if cat_cols:
                top_cat = df[cat_cols[0]].value_counts().idxmax()
                insights.append(f"🏆 **Dominant Category:** `{top_cat}` leads in `{cat_cols[0]}`.")
            
            for item in insights:
                st.info(item)

    if "nexus_chat" not in st.session_state:
        st.session_state.nexus_chat = [
            {"role": "assistant", "content": f"System Online. Main `{source_name}` ke saath synced hoon. Koi bhi sawal poochein (e.g., *'top trends kya hain'*, *'summary dikhao'*, ya apni Gemini key daal kar deep analysis karwayein)!"}
        ]

    for message in st.session_state.nexus_chat:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if user_q := st.chat_input("Command NEXUS AI..."):
        st.session_state.nexus_chat.append({"role": "user", "content": user_q})
        with st.chat_message("user"):
            st.markdown(user_q)

        # Response Generation (Gemini API if provided, else Smart Rule Engine)
        if api_key and GEMINI_AVAILABLE:
            try:
                genai.configure(api_key=api_key)
                model = genai.GenerativeModel("gemini-1.5-flash")
                context = f"Dataset: {source_name}, Shape: {df.shape}, Columns: {list(df.columns)}, Summary:\n{df.describe().to_string()}"
                response = model.generate_content(f"You are NEXUS, a sharp AI Data Scientist. Answer concisely in Hinglish/English based on this dataset info:\n{context}\n\nUser Question: {user_q}")
                bot_reply = response.text
            except Exception as e:
                bot_reply = f"⚠️ Gemini API Error: {e}. Check your API key in the sidebar!"
        else:
            q = user_q.lower()
            if "summary" in q or "stat" in q:
                bot_reply = "Yeh raha complete statistical breakdown:\n\n" + df.describe().to_markdown()
            elif "column" in q:
                bot_reply = f"Dataset me **{len(df.columns)} columns** hain: `{', '.join(df.columns)}`"
            elif "max" in q or "highest" in q or "top" in q:
                if numeric_cols:
                    c = numeric_cols[0]
                    bot_reply = f"`{c}` me highest value **{df[c].max():,.2f}** hai, aur lowest **{df[c].min():,.2f}** hai."
                else:
                    bot_reply = "Numeric columns nahi mile."
            else:
                bot_reply = (
                    f"Maine `{source_name}` ({df.shape[0]} rows) scan kiya:\n"
                    f"- **Numeric Metrics:** `{', '.join(numeric_cols) if numeric_cols else 'None'}`\n"
                    f"- **Missing Cells:** `{int(df.isnull().sum().sum())}`\n\n"
                    "💡 *Pro Tip: Left sidebar me free Google Gemini API key daalein taaki main kisi bhi complex business sawal ka deep AI jawab de sakun!*"
                )

        st.session_state.nexus_chat.append({"role": "assistant", "content": bot_reply})
        with st.chat_message("assistant"):
            st.markdown(bot_reply)

# === TAB 4: DATA VAULT & EXPORT ===
with tab4:
    st.subheader("💾 Live Data Inspector & Clean Export")
    st.dataframe(df, use_container_width=True, height=350)

    csv_data = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Download Processed Dataset (CSV)",
        data=csv_data,
        file_name=f"NEXUS_Cleaned_{source_name}",
        mime="text/csv"
    )
