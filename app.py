import streamlit as st
import pandas as pd
import numpy as np
import joblib
import json

st.set_page_config(
    page_title="HarvestGuard Ghana",
    page_icon="🌽",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

* { margin: 0; padding: 0; box-sizing: border-box; }
html, body, [class*="css"] { font-family: 'Plus Jakarta Sans', sans-serif !important; }

/* AGRICULTURAL DARK THEME */
.main { background: #0e1a0f; }
.block-container { padding: 0 !important; max-width: 100% !important; }

/* ===== HERO ===== */
.hero-wrapper {
    background:
        linear-gradient(135deg, rgba(10,30,12,0.97) 0%, rgba(15,40,18,0.95) 50%, rgba(20,35,10,0.97) 100%),
        url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%2322c55e' fill-opacity='0.03'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
    padding: 4rem 5rem;
    border-bottom: 1px solid rgba(34,197,94,0.15);
    position: relative;
    overflow: hidden;
}

.hero-wrapper::before {
    content: '';
    position: absolute;
    top: -100px; right: -100px;
    width: 500px; height: 500px;
    background: radial-gradient(circle, rgba(34,197,94,0.12) 0%, transparent 65%);
    border-radius: 50%;
}

.hero-wrapper::after {
    content: '';
    position: absolute;
    bottom: -80px; left: 10%;
    width: 350px; height: 350px;
    background: radial-gradient(circle, rgba(234,179,8,0.08) 0%, transparent 65%);
    border-radius: 50%;
}

.hero-pill {
    display: inline-flex; align-items: center; gap: 8px;
    background: rgba(34,197,94,0.1);
    border: 1px solid rgba(34,197,94,0.3);
    color: #4ade80; padding: 6px 18px; border-radius: 100px;
    font-size: 0.78rem; font-weight: 700; letter-spacing: 1.5px;
    text-transform: uppercase; margin-bottom: 2rem;
}

.hero-dot {
    width: 7px; height: 7px; background: #4ade80;
    border-radius: 50%; display: inline-block;
    animation: blink 2s infinite;
}

@keyframes blink {
    0%,100% { opacity:1; } 50% { opacity:0.3; }
}

.hero-title {
    font-size: 5rem; font-weight: 800; line-height: 1;
    margin-bottom: 1.2rem; letter-spacing: -3px;
}

.hero-title .white { color: #f0fdf4; }
.hero-title .green { color: #4ade80; }
.hero-title .gold { color: #eab308; }

.hero-sub {
    font-size: 1.1rem; color: rgba(240,253,244,0.5);
    max-width: 550px; line-height: 1.75; margin-bottom: 2.5rem;
}

.stat-row { display: flex; gap: 1.2rem; flex-wrap: wrap; margin-bottom: 2rem; }

.stat-box {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 14px; padding: 1rem 1.5rem;
    min-width: 130px;
}

.stat-box .sv {
    font-size: 1.7rem; font-weight: 800; color: #eab308;
    line-height: 1;
}

.stat-box .sl {
    font-size: 0.68rem; color: rgba(255,255,255,0.35);
    text-transform: uppercase; letter-spacing: 1px; margin-top: 4px;
}

.ml-row {
    display: inline-flex; align-items: center; gap: 10px;
    background: rgba(234,179,8,0.08);
    border: 1px solid rgba(234,179,8,0.25);
    color: #eab308; padding: 8px 20px; border-radius: 100px;
    font-size: 0.8rem; font-weight: 600;
}

/* ===== FORM SECTION ===== */
.form-section {
    background: #f7faf7;
    padding: 3rem 5rem;
    border-bottom: 3px solid #e8f5e9;
}

.form-section-title {
    font-size: 0.72rem; font-weight: 800; color: #2e7d32;
    text-transform: uppercase; letter-spacing: 3px; margin-bottom: 0.5rem;
}

.form-section-heading {
    font-size: 2rem; font-weight: 800; color: #1a2e1a;
    margin-bottom: 2.5rem;
}

/* Input Card */
.icard {
    background: white;
    border: 2px solid #e8f5e9;
    border-radius: 18px;
    padding: 2rem;
    box-shadow: 0 4px 20px rgba(0,0,0,0.05);
    height: 100%;
}

.icard-green { border-top: 4px solid #2e7d32; }
.icard-gold { border-top: 4px solid #eab308; }
.icard-brown { border-top: 4px solid #795548; }

.icard-title {
    font-size: 0.72rem; font-weight: 800; color: #2e7d32;
    text-transform: uppercase; letter-spacing: 2px;
    margin-bottom: 1.5rem; padding-bottom: 0.8rem;
    border-bottom: 1px solid #e8f5e9;
}

.icard-title-gold { color: #b45309; }

/* Override Streamlit inputs for light theme */
.form-section .stSelectbox label,
.form-section .stSlider label,
.form-section .stNumberInput label {
    color: #374151 !important;
    font-size: 0.9rem !important;
    font-weight: 600 !important;
}

.form-section .stSelectbox > div > div {
    background: #f9fafb !important;
    border: 2px solid #d1fae5 !important;
    border-radius: 10px !important;
    color: #111827 !important;
    font-weight: 600 !important;
}

.form-section .stNumberInput > div > div > input {
    background: #f9fafb !important;
    border: 2px solid #d1fae5 !important;
    border-radius: 10px !important;
    color: #111827 !important;
    font-weight: 700 !important;
    font-size: 1.1rem !important;
}

.summary-box {
    background: linear-gradient(135deg, #f0fdf4, #fefce8);
    border: 2px solid #bbf7d0;
    border-radius: 14px;
    padding: 1.2rem 1.5rem;
    margin-top: 1rem;
}

.summary-crop {
    font-size: 1.5rem; font-weight: 800; color: #14532d;
}

.summary-detail {
    font-size: 0.82rem; color: #4b7c59; margin-top: 4px; line-height: 1.6;
}

/* Button */
.stButton > button {
    background: linear-gradient(135deg, #14532d, #166534, #15803d) !important;
    color: white !important; font-size: 1.05rem !important;
    font-weight: 800 !important; padding: 1rem 2rem !important;
    border-radius: 14px !important; border: none !important;
    width: 100% !important; letter-spacing: 1.5px;
    text-transform: uppercase;
    box-shadow: 0 8px 30px rgba(21,128,61,0.35) !important;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #92400e, #b45309, #d97706) !important;
    box-shadow: 0 8px 30px rgba(180,83,9,0.4) !important;
}

/* ===== RESULTS ===== */
.results-section {
    background: #0e1a0f;
    padding: 3rem 5rem;
}

.results-title-label {
    font-size: 0.72rem; font-weight: 800; color: #4ade80;
    text-transform: uppercase; letter-spacing: 3px; margin-bottom: 0.5rem;
}

.results-title-heading {
    font-size: 2rem; font-weight: 800; color: white; margin-bottom: 2rem;
}

.fact-box {
    background: rgba(234,179,8,0.07);
    border: 1px solid rgba(234,179,8,0.2);
    border-left: 4px solid #eab308;
    border-radius: 12px; padding: 1.1rem 1.5rem;
    color: rgba(255,255,255,0.65); font-size: 0.9rem;
    line-height: 1.7; margin-bottom: 2rem;
}

/* Result Metric Cards */
.rcard {
    background: linear-gradient(145deg, #162118, #111b12);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 18px; padding: 1.5rem;
    text-align: center; position: relative; overflow: hidden;
}

.rcard-bottom-red::after {
    content:''; position:absolute; bottom:0; left:0; right:0;
    height:3px; background:linear-gradient(90deg,#ef4444,#f97316);
}

.rcard-bottom-green::after {
    content:''; position:absolute; bottom:0; left:0; right:0;
    height:3px; background:linear-gradient(90deg,#16a34a,#4ade80);
}

.rcard-bottom-gold::after {
    content:''; position:absolute; bottom:0; left:0; right:0;
    height:3px; background:linear-gradient(90deg,#eab308,#f59e0b);
}

.rv { font-size: 2rem; font-weight: 800; line-height:1; margin-bottom:0.4rem; }
.rl { font-size: 0.68rem; text-transform:uppercase; letter-spacing:1.5px; color:rgba(255,255,255,0.35); }

/* Progress Bar */
.pbar-wrap {
    background: linear-gradient(145deg, #162118, #111b12);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 18px; padding: 1.5rem; margin: 1.5rem 0;
}

.pbar-top {
    display:flex; justify-content:space-between;
    align-items:center; margin-bottom:1rem;
}

.pbar-title { font-size:0.9rem; font-weight:700; color:white; }
.pbar-sub { font-size:0.72rem; color:rgba(255,255,255,0.3); margin-top:3px; }
.pbar-pct { font-size:1.5rem; font-weight:800; }
.pbar-track { background:rgba(255,255,255,0.06); border-radius:100px; height:14px; overflow:hidden; }
.pbar-fill { height:100%; border-radius:100px; }
.pbar-marks {
    display:flex; justify-content:space-between;
    font-size:0.65rem; color:rgba(255,255,255,0.2);
    margin-top:6px;
}

/* Alert */
.alert {
    border-radius:14px; padding:1.1rem 1.5rem;
    display:flex; align-items:center; gap:1rem;
    font-weight:700; font-size:0.9rem; margin:1.5rem 0;
}

.alert-high { background:rgba(239,68,68,0.1); border:1px solid rgba(239,68,68,0.3); color:#fca5a5; }
.alert-mod { background:rgba(234,179,8,0.1); border:1px solid rgba(234,179,8,0.3); color:#fde047; }
.alert-low { background:rgba(34,197,94,0.1); border:1px solid rgba(34,197,94,0.3); color:#86efac; }
.alert-icon { font-size:1.4rem; flex-shrink:0; }

/* Chart Card */
.ccrd {
    background: linear-gradient(145deg, #162118, #111b12);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 18px; padding: 1.8rem; margin-bottom: 1.5rem;
}

.ccrd-title { font-size:0.9rem; font-weight:800; color:white; margin-bottom:3px; }
.ccrd-sub { font-size:0.75rem; color:rgba(255,255,255,0.35); margin-bottom:1.2rem; }

/* Market Card */
.mkt-card {
    background: linear-gradient(145deg, #162118, #111b12);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 18px; padding: 1.8rem; margin-bottom: 1.5rem;
}

.mkt-label { font-size:0.68rem; font-weight:800; color:#4ade80; text-transform:uppercase; letter-spacing:2px; margin-bottom:0.8rem; }
.mkt-name { font-size:1.5rem; font-weight:800; color:white; margin-bottom:0.2rem; }
.mkt-region { font-size:0.8rem; color:rgba(255,255,255,0.35); margin-bottom:1.2rem; }
.mkt-prices { display:flex; gap:2rem; }
.mkt-pl { font-size:0.65rem; text-transform:uppercase; letter-spacing:1px; color:rgba(255,255,255,0.3); margin-bottom:4px; }
.mkt-pv { font-size:1.4rem; font-weight:800; }

/* Impact */
.impact {
    background: linear-gradient(135deg, #0a2e0d, #162118);
    border: 1px solid rgba(34,197,94,0.15);
    border-radius: 22px; padding: 3rem; text-align:center;
    margin: 2rem 0; position:relative; overflow:hidden;
}

.impact::before {
    content:'';position:absolute;top:-80px;left:50%;transform:translateX(-50%);
    width:350px;height:350px;
    background:radial-gradient(circle,rgba(34,197,94,0.12) 0%,transparent 70%);
}

.impact-h { font-size:1.8rem; font-weight:800; color:#eab308; margin-bottom:1rem; }
.impact-p { font-size:1rem; color:rgba(255,255,255,0.6); line-height:1.9; max-width:650px; margin:0 auto; }

/* Sources */
.src {
    background:rgba(234,179,8,0.05);
    border:1px solid rgba(234,179,8,0.15);
    border-radius:14px; padding:1.2rem 1.5rem;
    font-size:0.78rem; color:rgba(255,255,255,0.35);
    line-height:1.9; margin-top:2rem;
}

.src strong { color:#eab308; }

/* Footer */
.footer {
    background:#060e07;
    border-top:1px solid rgba(34,197,94,0.1);
    padding:2rem 5rem;
    display:flex; justify-content:space-between;
    align-items:center; flex-wrap:wrap; gap:1rem;
}

.fl { font-size:0.95rem; font-weight:800; color:white; }
.fl span { color:#4ade80; }
.fr { font-size:0.75rem; color:rgba(255,255,255,0.25); }

#MainMenu, footer, header { visibility:hidden; }
.stDeployButton { display:none; }
</style>
""", unsafe_allow_html=True)

# ===== LOAD ML MODEL =====
@st.cache_resource
def load_model():
    model = joblib.load("harvest_model.pkl")
    with open("encoders.json", "r") as f:
        encoders = json.load(f)
    return model, encoders

model, encoders = load_model()

# ===== DATA =====
market_prices = {
    "Maize": {
        "Ahafo":{"Goaso Market":6.20},"Ashanti":{"Kumasi Central (Kejetia)":6.80},
        "Bono":{"Sunyani Market":6.50},"Bono East":{"Techiman Market":7.20},
        "Central":{"Cape Coast Market":6.40},"Eastern":{"Koforidua Market":6.60},
        "Greater Accra":{"Agbogbloshie Market":6.30},"North East":{"Nalerigu Market":7.00},
        "Northern":{"Tamale Central Market":7.10},"Oti":{"Dambai Market":6.70},
        "Savannah":{"Damongo Market":7.00},"Upper East":{"Bolgatanga Market":6.90},
        "Upper West":{"Wa Market":6.80},"Volta":{"Ho Market":6.50},
        "Western":{"Takoradi Market":6.20},"Western North":{"Sefwi Wiawso Market":6.40}
    },
    "Tomatoes": {
        "Ahafo":{"Goaso Market":13.50},"Ashanti":{"Kumasi Central (Kejetia)":14.80},
        "Bono":{"Sunyani Market":13.80},"Bono East":{"Techiman Market":13.50},
        "Central":{"Cape Coast Market":15.50},"Eastern":{"Koforidua Market":14.50},
        "Greater Accra":{"Agbogbloshie Market":16.20},"North East":{"Nalerigu Market":12.80},
        "Northern":{"Tamale Central Market":13.00},"Oti":{"Dambai Market":13.20},
        "Savannah":{"Damongo Market":12.50},"Upper East":{"Bolgatanga Market":12.80},
        "Upper West":{"Wa Market":12.50},"Volta":{"Ho Market":14.80},
        "Western":{"Takoradi Market":15.80},"Western North":{"Sefwi Wiawso Market":13.60}
    },
    "Yam": {
        "Ahafo":{"Goaso Market":9.50},"Ashanti":{"Kumasi Central (Kejetia)":9.20},
        "Bono":{"Sunyani Market":10.00},"Bono East":{"Techiman Market":11.00},
        "Central":{"Cape Coast Market":10.50},"Eastern":{"Koforidua Market":10.00},
        "Greater Accra":{"Agbogbloshie Market":10.80},"North East":{"Nalerigu Market":10.50},
        "Northern":{"Tamale Central Market":10.50},"Oti":{"Dambai Market":10.20},
        "Savannah":{"Damongo Market":10.30},"Upper East":{"Bolgatanga Market":9.80},
        "Upper West":{"Wa Market":9.60},"Volta":{"Ho Market":10.20},
        "Western":{"Takoradi Market":9.50},"Western North":{"Sefwi Wiawso Market":9.80}
    }
}

storage_advice = {
    "Maize":"Use hermetic storage bags in a dry, well-ventilated warehouse. Keep off the ground and away from moisture. Check regularly for weevil infestation. Treated storage reduces losses from 38.4% to just 13% (MoFA Ghana).",
    "Tomatoes":"Tomatoes deteriorate rapidly — 42% average loss in major season (Wongnaa et al., 2023). Move to cold storage within 24 hours or sell immediately. Primary cause of loss is rot and bruising from rough packaging.",
    "Yam":"Store in a cool, dark and well-ventilated barn. Avoid soil contact. Inspect weekly and remove any rotting tubers immediately. Storage losses range 19.7–36.2% within 5 months (MoFA Ghana SRID)."
}

crop_facts = {
    "Maize":"Ghana produces over 1.8 million tonnes of maize annually. Post-harvest financial loss reaches GHC 582.24 per acre — costing the nation over GHC 200 million every year.",
    "Tomatoes":"Tomato post-harvest loss averages 42.4% in the major season (Wongnaa et al., 2023). Primary causes: rot, bruising, and zero cold chain infrastructure across rural Ghana.",
    "Yam":"Ghana is one of the world's top yam producers. Post-harvest losses range 23.8–97.3% (MoFA/FAO). Proper storage extends shelf life from 2 weeks to 6 months."
}

crop_icons = {"Maize":"🌽","Tomatoes":"🍅","Yam":"🍠"}

# ===== HERO =====
st.markdown("""
<div class="hero-wrapper">
    <div class="hero-pill"><span class="hero-dot"></span>Ghana AI Innovation Challenge 2026</div>
    <div class="hero-title">
        <span class="white">Harvest</span><span class="green">Guard</span><br>
        <span class="white">Gha</span><span class="gold">na</span>
    </div>
    <div class="hero-sub">
        AI-powered post-harvest intelligence built for Ghanaian smallholder farmers.
        Predict crop losses, find the best market, and stop losing income
        before it's too late.
    </div>
    <div class="stat-row">
        <div class="stat-box"><div class="sv">$1.9B</div><div class="sl">Annual loss in Ghana</div></div>
        <div class="stat-box"><div class="sv">16</div><div class="sl">Regions covered</div></div>
        <div class="stat-box"><div class="sv">98.7%</div><div class="sl">Model accuracy</div></div>
        <div class="stat-box"><div class="sv">3</div><div class="sl">Major crops</div></div>
    </div>
    <div class="ml-row">⚡ Random Forest ML Model &nbsp;·&nbsp; R² Score: 0.9873 &nbsp;·&nbsp; MAE: 2.58% &nbsp;·&nbsp; scikit-learn</div>
</div>
""", unsafe_allow_html=True)

# ===== FORM =====
st.markdown('<div class="form-section">', unsafe_allow_html=True)
st.markdown('<div class="form-section-title">Step 1 of 2</div>', unsafe_allow_html=True)
st.markdown('<div class="form-section-heading">Enter Your Farm Details</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="icard icard-green"><div class="icard-title">🌾 Crop & Region</div>', unsafe_allow_html=True)
    crop = st.selectbox("Select Crop Type", ["Maize", "Tomatoes", "Yam"])
    region = st.selectbox("Select Your Region", [
        "Ahafo","Ashanti","Bono","Bono East","Central",
        "Eastern","Greater Accra","North East","Northern",
        "Oti","Savannah","Upper East","Upper West",
        "Volta","Western","Western North"
    ])
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="icard icard-gold"><div class="icard-title icard-title-gold">📦 Harvest & Storage</div>', unsafe_allow_html=True)
    days_since_harvest = st.slider("Days Since Harvest", 0, 60, 7)
    storage_method = st.selectbox("Current Storage Method", [
        "Open Air","Sack / Bag","Warehouse","Cold Storage"
    ])
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="icard icard-brown"><div class="icard-title" style="color:#795548;">⚖️ Quantity & Summary</div>', unsafe_allow_html=True)
    quantity_kg = st.number_input("Total Quantity Harvested (KG)", min_value=10, max_value=10000, value=100)
    st.markdown(f"""
    <div class="summary-box">
        <div style="font-size:1.8rem; margin-bottom:6px;">{crop_icons[crop]}</div>
        <div class="summary-crop">{crop}</div>
        <div class="summary-detail">
            📍 {region} Region<br>
            🗓️ {days_since_harvest} days since harvest<br>
            📦 Storage: {storage_method}<br>
            ⚖️ Quantity: {quantity_kg} kg
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<br>', unsafe_allow_html=True)
predict = st.button("⚡  RUN AI PREDICTION — GET MY RESULTS")
st.markdown('</div>', unsafe_allow_html=True)

# ===== CALCULATIONS =====
crop_classes = encoders["crop_classes"]
region_classes = encoders["region_classes"]
storage_classes = encoders["storage_classes"]
crop_enc = crop_classes.index(crop)
region_enc = region_classes.index(region)
storage_enc = storage_classes.index(storage_method)

input_data = np.array([[crop_enc, region_enc, storage_enc, days_since_harvest, quantity_kg]])
loss_rate = float(model.predict(input_data)[0])
loss_rate = np.clip(loss_rate, 0.02, 0.95)
loss_kg = quantity_kg * loss_rate
remaining_kg = quantity_kg - loss_kg
region_data = market_prices[crop][region]
market_name = list(region_data.keys())[0]
market_price = list(region_data.values())[0]
potential_earnings = remaining_kg * market_price
ghc_saved = loss_kg * market_price

# ===== RESULTS =====
if predict:
    st.markdown('<div class="results-section">', unsafe_allow_html=True)
    st.markdown('<div class="results-title-label">Step 2 of 2 — AI Results</div>', unsafe_allow_html=True)
    st.markdown('<div class="results-title-heading">Your Prediction Results</div>', unsafe_allow_html=True)

    st.markdown(f"""
    <div class="fact-box">
        <strong style="color:#eab308;">📊 Ghana Data Insight:</strong> {crop_facts[crop]}
    </div>
    """, unsafe_allow_html=True)

    m1,m2,m3,m4 = st.columns(4)
    with m1:
        st.markdown(f"""<div class="rcard rcard-bottom-red">
            <div class="rv" style="color:#f87171;">{loss_rate*100:.1f}%</div>
            <div class="rl">ML Predicted Loss</div>
        </div>""", unsafe_allow_html=True)
    with m2:
        st.markdown(f"""<div class="rcard rcard-bottom-red">
            <div class="rv" style="color:#fb923c;">{loss_kg:.1f} kg</div>
            <div class="rl">Kilograms Lost</div>
        </div>""", unsafe_allow_html=True)
    with m3:
        st.markdown(f"""<div class="rcard rcard-bottom-green">
            <div class="rv" style="color:#4ade80;">{remaining_kg:.1f} kg</div>
            <div class="rl">Sellable Quantity</div>
        </div>""", unsafe_allow_html=True)
    with m4:
        st.markdown(f"""<div class="rcard rcard-bottom-gold">
            <div class="rv" style="color:#eab308;">GHC {potential_earnings:.0f}</div>
            <div class="rl">Potential Earnings</div>
        </div>""", unsafe_allow_html=True)

    bar_color = "#ef4444" if loss_rate>0.4 else "#eab308" if loss_rate>0.2 else "#22c55e"
    bar_end = "#f97316" if loss_rate>0.4 else "#f59e0b" if loss_rate>0.2 else "#4ade80"
    st.markdown(f"""
    <div class="pbar-wrap">
        <div class="pbar-top">
            <div>
                <div class="pbar-title">Post-Harvest Loss Risk Indicator</div>
                <div class="pbar-sub">{loss_rate*100:.1f}% of your {quantity_kg}kg {crop} harvest is predicted to be lost</div>
            </div>
            <div class="pbar-pct" style="color:{bar_color};">{loss_rate*100:.1f}%</div>
        </div>
        <div class="pbar-track">
            <div class="pbar-fill" style="width:{loss_rate*100:.1f}%;background:linear-gradient(90deg,{bar_color},{bar_end});"></div>
        </div>
        <div class="pbar-marks">
            <span>0% — Safe</span><span>20% — Moderate</span><span>40% — High Risk</span><span>95% — Critical</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if loss_rate > 0.4:
        st.markdown(f"""<div class="alert alert-high">
            <div class="alert-icon">🚨</div>
            <div><strong>HIGH RISK</strong> — Your {crop} is deteriorating rapidly.
            Sell immediately or transfer to cold storage to prevent total loss.</div>
        </div>""", unsafe_allow_html=True)
    elif loss_rate > 0.2:
        st.markdown(f"""<div class="alert alert-mod">
            <div class="alert-icon">⚠️</div>
            <div><strong>MODERATE RISK</strong> — Plan to sell your {crop} within 7 days.
            Consider moving to a warehouse immediately to slow losses.</div>
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown(f"""<div class="alert alert-low">
            <div class="alert-icon">✅</div>
            <div><strong>LOW RISK</strong> — Your {crop} is well-managed for now.
            Monitor daily and plan your sale within 2 weeks.</div>
        </div>""", unsafe_allow_html=True)

    st.markdown('<br>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f"""<div class="ccrd">
            <div class="ccrd-title">📉 Loss Progression Over 60 Days</div>
            <div class="ccrd-sub">ML prediction of how your {crop} deteriorates under {storage_method} storage</div>
        """, unsafe_allow_html=True)
        days_r = list(range(0,61,5))
        loss_t = []
        for d in days_r:
            inp = np.array([[crop_enc,region_enc,storage_enc,d,quantity_kg]])
            lr = float(model.predict(inp)[0])
            loss_t.append(round(np.clip(lr,0.02,0.95)*100,1))
        cdf = pd.DataFrame({"Days Since Harvest":days_r,"Loss %":loss_t}).set_index("Days Since Harvest")
        st.line_chart(cdf, color=["#ef4444"], use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown(f"""<div class="ccrd">
            <div class="ccrd-title">💰 {crop} Prices Across All 16 Regions</div>
            <div class="ccrd-sub">Current GHC per kg — sorted highest to lowest. Your region: {region}</div>
        """, unsafe_allow_html=True)
        pd_data = {r:list(m.values())[0] for r,m in market_prices[crop].items()}
        pdf = pd.DataFrame(list(pd_data.items()),columns=["Region","GHC/kg"]).sort_values("GHC/kg",ascending=False).set_index("Region")
        st.bar_chart(pdf, color=["#22c55e"], use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<br>', unsafe_allow_html=True)

    left, right = st.columns(2)
    with left:
        st.markdown(f"""
        <div class="mkt-card">
            <div class="mkt-label">🏪 Best Market For You</div>
            <div class="mkt-name">{market_name}</div>
            <div class="mkt-region">📍 {region} Region, Ghana</div>
            <div class="mkt-prices">
                <div><div class="mkt-pl">Price per KG</div>
                <div class="mkt-pv" style="color:#eab308;">GHC {market_price:.2f}</div></div>
                <div><div class="mkt-pl">Your Earnings</div>
                <div class="mkt-pv" style="color:#4ade80;">GHC {potential_earnings:.0f}</div></div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        all_p = [{"Region":r,"Market":list(m.keys())[0],"GHC/kg":list(m.values())[0]} for r,m in market_prices[crop].items()]
        adf = pd.DataFrame(all_p).sort_values("GHC/kg",ascending=False).reset_index(drop=True)
        st.dataframe(adf, use_container_width=True, hide_index=True)

    with right:
        st.markdown(f"""
        <div class="mkt-card" style="border-color:rgba(234,179,8,0.15);">
            <div class="mkt-label" style="color:#eab308;">📦 Storage Recommendation</div>
            <div style="font-size:0.95rem;color:rgba(255,255,255,0.65);line-height:1.9;margin-bottom:1.5rem;">
                {storage_advice[crop]}
            </div>
            <div class="mkt-label" style="color:#eab308;margin-top:0.5rem;">Storage Method Rankings</div>
        </div>
        """, unsafe_allow_html=True)
        sdf = pd.DataFrame({
            "Method":["Cold Storage","Warehouse","Sack / Bag","Open Air"],
            "Loss Reduction":["75%","40%","20%","0%"],
            "Rating":["⭐ Best","✅ Good","⚠️ Fair","❌ Avoid"]
        })
        st.dataframe(sdf, use_container_width=True, hide_index=True)

    st.markdown(f"""
    <div class="impact">
        <div class="impact-h">🇬🇭 Your Collective Impact</div>
        <div class="impact-p">
            By switching to better storage, you recover
            <strong style="color:white;">{loss_kg:.1f} kg</strong> of {crop}
            worth <strong style="color:#eab308;">GHC {ghc_saved:.2f}</strong>.<br><br>
            If <strong style="color:white;">1,000 farmers</strong> in {region} used HarvestGuard Ghana,
            the region saves <strong style="color:#4ade80;">GHC {ghc_saved*1000:,.0f}</strong> every season.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="src">
        <strong>📚 Data Sources:</strong> Wongnaa et al. (2023) Cogent Food & Agriculture — Tomato loss rates ·
        MoFA Ghana SRID — Maize & Yam data · FAO/FAOSTAT — Ghana statistics ·
        Selinawamucii.com (2025) — Retail prices · Graphic Online Market Survey (Aug 2024) ·
        MoFA/NAFCO Guaranteed Farmgate Prices (Sep 2025)
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ===== FOOTER =====
st.markdown("""
<div class="footer">
    <div class="fl"><span>HarvestGuard</span> Ghana &nbsp;·&nbsp; Ghana AI Innovation Challenge 2026 | Developed by Ebenezer Kodi Sanka</div>
    <div class="fr">ML: Random Forest (R²=0.9873) · Data: MoFA Ghana · GSS · FAO · Esoko Ghana</div>
</div>
""", unsafe_allow_html=True)