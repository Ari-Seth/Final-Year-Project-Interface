import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

st.set_page_config(page_title="Biomarker Monitoring", layout="centered")

# -----------------------------
# Demo biomarker data
# -----------------------------
biomarkers = {
    "cTnI": {
        "full": "Cardiac Troponin I",
        "value": 0.15,
        "unit": "ng/mL",
        "status": "High",
        "color": "#ff5a5f",
        "soft": "#fff1d6",
        "icon": "⚠️",
        "history": [0.08, 0.09, 0.11, 0.12, 0.14, 0.15],
        "times": ["08:00", "10:00", "12:00", "14:00", "16:00", "18:00"],
        "threshold": "Normal < 0.04 ng/mL",
        "note": "Elevated cTnI may indicate myocardial injury and should be clinically correlated."
    },
    "BNP": {
        "full": "B-Type Natriuretic Peptide",
        "value": 160,
        "unit": "pg/mL",
        "status": "High",
        "color": "#ff5a5f",
        "soft": "#fff1d6",
        "icon": "⚠️",
        "history": [110, 118, 125, 135, 148, 160],
        "times": ["08:00", "10:00", "12:00", "14:00", "16:00", "18:00"],
        "threshold": "Normal < 100 pg/mL",
        "note": "Elevated BNP may be associated with cardiac stress or heart failure."
    },
    "Na": {
        "full": "Sodium",
        "value": 138,
        "unit": "mmol/L",
        "status": "Normal",
        "color": "#5bc0a5",
        "soft": "#e9f7ea",
        "icon": "💧",
        "history": [137, 137, 138, 139, 138, 138],
        "times": ["08:00", "10:00", "12:00", "14:00", "16:00", "18:00"],
        "threshold": "Normal: 135–145 mmol/L",
        "note": "Sodium is within the expected physiological range."
    },
    "K": {
        "full": "Potassium",
        "value": 3.1,
        "unit": "mmol/L",
        "status": "Low",
        "color": "#ffb43b",
        "soft": "#fff1d6",
        "icon": "🩸",
        "history": [3.6, 3.5, 3.4, 3.3, 3.2, 3.1],
        "times": ["08:00", "10:00", "12:00", "14:00", "16:00", "18:00"],
        "threshold": "Normal: 3.5–5.0 mmol/L",
        "note": "Low potassium may increase cardiac risk and should be monitored closely."
    },
    "Ca2+": {
        "full": "Calcium",
        "value": 1.15,
        "unit": "mmol/L",
        "status": "Normal",
        "color": "#5bc0a5",
        "soft": "#e9f7ea",
        "icon": "💧",
        "history": [1.13, 1.14, 1.15, 1.14, 1.15, 1.15],
        "times": ["08:00", "10:00", "12:00", "14:00", "16:00", "18:00"],
        "threshold": "Normal: 1.10–1.30 mmol/L",
        "note": "Calcium is stable and within the normal range."
    }
}

# -----------------------------
# Session state for selected card
# -----------------------------
if "selected_marker" not in st.session_state:
    st.session_state.selected_marker = "cTnI"

def select_marker(marker_name):
    st.session_state.selected_marker = marker_name

# -----------------------------
# Styling
# -----------------------------
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(180deg, #eef3fb 0%, #f8fafc 100%);
    }

    .top-header {
        background: linear-gradient(135deg, #223d72 0%, #375a97 100%);
        border-radius: 22px;
        padding: 22px 24px 18px 24px;
        color: white;
        box-shadow: 0 8px 24px rgba(0,0,0,0.10);
        margin-bottom: 18px;
    }

    .title {
        font-size: 2rem;
        font-weight: 700;
        margin-bottom: 4px;
    }

    .subtitle {
        font-size: 1rem;
        opacity: 0.92;
    }

    .summary-wrap {
        background: white;
        border-radius: 22px;
        padding: 14px;
        box-shadow: 0 8px 24px rgba(0,0,0,0.08);
        margin-bottom: 18px;
    }

    .status-panel {
        background: white;
        border-radius: 22px;
        padding: 18px;
        box-shadow: 0 8px 24px rgba(0,0,0,0.08);
        margin-top: 18px;
    }

    .danger-banner {
        background: linear-gradient(90deg, #ff6b6b 0%, #ff4d4f 100%);
        color: white;
        border-radius: 14px;
        padding: 14px 18px;
        font-size: 1.6rem;
        font-weight: 700;
        text-align: center;
        margin-top: 10px;
        margin-bottom: 12px;
    }

    .section-head {
        font-size: 1.45rem;
        font-weight: 700;
        color: #20314f;
        margin-bottom: 10px;
    }

    div[data-testid="stHorizontalBlock"] > div {
        align-self: stretch;
    }

    .detail-card {
        background: white;
        border-radius: 22px;
        padding: 18px;
        box-shadow: 0 8px 24px rgba(0,0,0,0.08);
        margin-top: 18px;
    }

    .metric-chip {
        display: inline-block;
        padding: 6px 12px;
        border-radius: 999px;
        font-weight: 600;
        margin-right: 8px;
        margin-bottom: 8px;
        background: #eef3fb;
        color: #274472;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Header
# -----------------------------
st.markdown("""
<div class="top-header">
    <div class="title">Biomarker Monitoring</div>
    <div class="subtitle">Connected to Wearable Biosensor</div>
</div>
""", unsafe_allow_html=True)

# -----------------------------
# Summary cards
# -----------------------------
st.markdown('<div class="summary-wrap">', unsafe_allow_html=True)
st.markdown('<div class="section-head">Live Biomarker Summary</div>', unsafe_allow_html=True)

for key, data in biomarkers.items():
    col1, col2 = st.columns([4, 1])

    with col1:
        st.markdown(
            f"""
            <div style="
                background: white;
                border-radius: 18px;
                padding: 14px;
                border: 1px solid #edf1f7;
                box-shadow: 0 4px 14px rgba(0,0,0,0.04);
                margin-bottom: 10px;
            ">
                <div style="display:flex; align-items:center; gap:14px;">
                    <div style="
                        min-width:96px;
                        text-align:center;
                        color:white;
                        background:{data['color']};
                        border-radius:14px;
                        padding:12px 10px;
                        font-weight:700;
                        font-size:1.15rem;">
                        {data['icon']}<br>{key}
                    </div>
                    <div style="flex:1;">
                        <div style="font-size:1.35rem; font-weight:700; color:#1e2a44;">{key}</div>
                        <div style="font-size:0.98rem; color:#667085; margin-bottom:10px;">{data['full']}</div>
                        <div style="
                            background:{data['soft']};
                            padding:8px 12px;
                            border-radius:12px;
                            font-size:1.18rem;
                            font-weight:700;
                            color:#334155;">
                            {data['status']} {data['value']} {data['unit']}
                        </div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.button("Open", key=f"open_{key}", use_container_width=True, on_click=select_marker, args=(key,))

st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# Overall status
# -----------------------------
st.markdown('<div class="status-panel">', unsafe_allow_html=True)
st.markdown('<div class="section-head">Overall Status</div>', unsafe_allow_html=True)
st.markdown('<div class="danger-banner">⚠️ DANGER</div>', unsafe_allow_html=True)

c1, c2 = st.columns(2)
with c1:
    st.markdown("**Last Update:** Just Now")
with c2:
    st.markdown("**Signal Quality:** Good")

st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# Selected biomarker details
# -----------------------------
selected = st.session_state.selected_marker
data = biomarkers[selected]

st.markdown('<div class="detail-card">', unsafe_allow_html=True)
st.markdown(f'<div class="section-head">{selected} Details</div>', unsafe_allow_html=True)

st.markdown(
    f"""
    <span class="metric-chip">Biomarker: {selected}</span>
    <span class="metric-chip">Status: {data['status']}</span>
    <span class="metric-chip">Current: {data['value']} {data['unit']}</span>
    """,
    unsafe_allow_html=True,
)

tab1, tab2, tab3 = st.tabs(["Trend", "History", "Clinical Notes"])

with tab1:
    chart_df = pd.DataFrame({
        "Time": data["times"],
        "Concentration": data["history"]
    }).set_index("Time")
    st.line_chart(chart_df)

with tab2:
    hist_df = pd.DataFrame({
        "Time": data["times"],
        "Value": [f"{v} {data['unit']}" for v in data["history"]],
        "Status": [data["status"]] * len(data["history"])
    })
    st.dataframe(hist_df, use_container_width=True, hide_index=True)

with tab3:
    st.markdown(f"**Reference range / threshold:** {data['threshold']}")
    st.markdown(f"**Interpretation:** {data['note']}")

st.markdown("</div>", unsafe_allow_html=True)
