
import joblib
import streamlit as st

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="HOMESCAPE | House Price Prediction",
    page_icon="🏡",
    layout="wide"
)

# --------------------------------------------------
# 2. LOAD THE TRAINED MODEL
# --------------------------------------------------
model = joblib.load("random_forest_model.pkl")

# --------------------------------------------------
# 3. CUSTOM APP DESIGN
# --------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 5% 5%, #182b55 0%, transparent 38%),
        radial-gradient(ellipse at 95% 80%, #172d4e 0%, transparent 35%),
        linear-gradient(135deg, #080f20, #101a32 55%, #0b1428);
    color: #f4f7ff;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* Application introduction */
.hero {
    background: linear-gradient(115deg, #172b50, #14223f 65%, #24365b);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 24px;
    padding: 35px 38px;
    margin-bottom: 28px;
    box-shadow: 0 15px 45px rgba(0,0,0,0.25);
}

.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 24px;
}

.brand-icon {
    background: linear-gradient(135deg, #ff7b28, #ffb34e);
    color: #111a2c;
    width: 48px;
    height: 48px;
    border-radius: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 25px;
}

.brand-name {
    color: #ffffff;
    font-family: 'Manrope', sans-serif;
    font-size: 25px;
    font-weight: 800;
    letter-spacing: 2px;
}

.brand-caption {
    color: #ffad5c;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
}

.eyebrow {
    color: #ff9d43;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.hero h1 {
    color: #ffffff;
    font-family: 'Manrope', sans-serif;
    font-size: clamp(30px, 4vw, 46px);
    font-weight: 800;
    line-height: 1.15;
    margin: 12px 0;
}

.hero h1 span {
    color: #ff9138;
}

.hero p {
    color: #c1cce0;
    font-size: 15px;
    max-width: 680px;
    line-height: 1.7;
}

/* Input section */
.section-heading {
    color: #ffffff;
    font-family: 'Manrope', sans-serif;
    font-size: 21px;
    font-weight: 800;
    margin: 12px 0 5px 0;
}

.section-subtitle {
    color: #9eacc5;
    font-size: 13px;
    margin-bottom: 20px;
}

div[data-testid="stNumberInput"] label {
    color: #dce6f8 !important;
    font-weight: 600 !important;
}

div[data-testid="stNumberInput"] input {
    background: #0d1930 !important;
    color: #ffffff !important;
    border: 1px solid #344b70 !important;
    border-radius: 10px !important;
    min-height: 45px;
}

div[data-testid="stNumberInput"] input:focus {
    border-color: #ff963e !important;
    box-shadow: 0 0 0 1px #ff963e !important;
}

/* Hide number adjustment buttons */
div[data-testid="stNumberInput"] button {
    display: none !important;
}

/* Prediction button */
div.stButton > button {
    background: linear-gradient(100deg, #ff7b28, #ffad45);
    color: #171321;
    border: none;
    border-radius: 12px;
    padding: 15px 25px;
    font-size: 16px;
    font-weight: 800;
    min-height: 52px;
    box-shadow: 0 7px 22px rgba(255,135,45,0.28);
    transition: all 0.2s ease;
}

div.stButton > button:hover {
    background: linear-gradient(100deg, #ff963e, #ffc06b);
    color: #10182b;
    transform: translateY(-2px);
    box-shadow: 0 10px 28px rgba(255,135,45,0.4);
}

/* Prediction result */
.result-card {
    background: linear-gradient(120deg, #203b67, #172b4d 65%, #263b60);
    border: 1px solid rgba(255,153,67,0.55);
    border-radius: 20px;
    padding: 28px;
    margin-top: 24px;
    box-shadow: 0 12px 35px rgba(0,0,0,0.25);
    text-align: center;
}

.result-label {
    color: #c5d2e9;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.result-value {
    color: #ff9b42;
    font-family: 'Manrope', sans-serif;
    font-size: clamp(30px, 5vw, 44px);
    font-weight: 800;
    margin: 12px 0;
}

.result-note {
    color: #c5d2e9;
    font-size: 13px;
}

.footer {
    color: #8191ad;
    font-size: 12px;
    text-align: center;
    margin-top: 45px;
    padding-top: 18px;
    border-top: 1px solid rgba(255,255,255,0.1);
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# 4. APPLICATION INTRODUCTION
# --------------------------------------------------

st.title("🏡 HOMESCAPE")

st.caption("SMART PROPERTY VALUATION")

st.markdown("### Find the Value.")
st.markdown("### :orange[Know Your Investment.]")

st.write(
    """
    Welcome to HOMESCAPE, an intelligent house price prediction
    application designed to estimate California property values.

    Simply provide the property details below and let our
    Machine Learning model generate an estimated valuation.
    """
)

# --------------------------------------------------
# 5. PROPERTY INFORMATION
# --------------------------------------------------
st.markdown(
    '<div class="section-heading">01 — Property Details</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Enter the property information in the fields below. You can type your values directly.</div>',
    unsafe_allow_html=True
)

with st.container(border=True):

    col1, col2 = st.columns(2, gap="large")

    with col1:

        MedInc = st.number_input(
            "Median Income",
            min_value=0.0,
            value=3.5,
            step=0.1,
            help="Median income in tens of thousands of US dollars."
        )

        HouseAge = st.number_input(
            "House Age (years)",
            min_value=1.0,
            value=28.0,
            step=1.0
        )

        AveRooms = st.number_input(
            "Average Rooms",
            min_value=0.0,
            value=5.0,
            step=0.1
        )

    with col2:

        AveBedrms = st.number_input(
            "Average Bedrooms",
            min_value=0.0,
            value=1.0,
            step=0.1
        )

        Latitude = st.number_input(
            "Latitude",
            min_value=32.0,
            max_value=42.5,
            value=35.0,
            step=0.1
        )

        Longitude = st.number_input(
            "Longitude",
            min_value=-125.0,
            max_value=-114.0,
            value=-119.0,
            step=0.1
        )

# --------------------------------------------------
# 6. HOUSE PRICE PREDICTION
# --------------------------------------------------
st.markdown(
    '<div class="section-heading">02 — Estimated Valuation</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Click below to calculate the estimated property value.</div>',
    unsafe_allow_html=True
)

if st.button("✦  PREDICT HOUSE VALUE", use_container_width=True):

    input_data = [[
        MedInc,
        HouseAge,
        AveRooms,
        AveBedrms,
        Latitude,
        Longitude
    ]]

    prediction = model.predict(input_data)[0]

    # Convert the predicted value into US dollars.
    estimated_price = prediction * 100000

    st.markdown(f"""
    <div class="result-card">
        <div class="result-label">Estimated Median House Value</div>
        <div class="result-value">${estimated_price:,.2f}</div>
        <div class="result-note">
            Prediction generated using the Random Forest Regressor.
        </div>
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------
# 7. APPLICATION FOOTER
# --------------------------------------------------
st.markdown("""
<div class="footer">
    HOMESCAPE | California House Price Prediction<br>
    Powered by Machine Learning • Random Forest Regressor
</div>
""", unsafe_allow_html=True)
