
import streamlit as st
import pandas as pd

st.set_page_config(page_title="AIRGUARD AI", page_icon="🌍", layout="wide")

# ---------- DESIGN ----------
st.markdown("""
<style>
.stApp { background: #101820; color: #F2F5F7; }
h1, h2, h3 { color: #42E6C5 !important; }
[data-testid="stMetric"] {
    background: #1B2B36;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #31505B;
}
.stButton button {
    background: #19B99A;
    color: white;
    border-radius: 9px;
    border: none;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.title("🌍 AIRGUARD AI")
st.caption("MQ-2 SENSOR RESEARCH & CLASSIFICATION SYSTEM")
st.markdown("---")
st.info("Research prototype | Demonstration data only | Not a certified gas detector")

# ---------- SIDEBAR ----------
st.sidebar.title("⚙️ Control Panel")

page = st.sidebar.radio(
    "Navigation",
    ["Overview", "Classification Lab", "MQ-2 Research",
     "Calibration", "Decision Flowchart"]
)

st.sidebar.markdown("---")
st.sidebar.caption("AIRGUARD AI | Team Research Project")

# ---------- OVERVIEW ----------
if page == "Overview":
    st.header("📊 System Overview")

    a, b, c = st.columns(3)
    a.metric("Sensor", "MQ-2")
    b.metric("Logic", "3 States")
    c.metric("Mode", "Demo")

    st.markdown("### 🎯 Air Quality States")

    x, y = st.columns(2)
    with x:
        st.success("NORMAL")
        st.write("Reading is within the illustrative baseline band.")
        st.warning("MODERATE")
        st.write("Reading is elevated and requires monitoring.")
    with y:
        st.error("HIGH / ALERT")
        st.write("Reading exceeds the illustrative alert threshold.")

    st.markdown("---")
    st.subheader("Research Modules")
    st.write("1. Air-quality classification logic")
    st.write("2. MQ-2 sensor reading interpretation")
    st.write("3. Sensor calibration")
    st.write("4. Decision-making flowchart")

# ---------- CLASSIFICATION ----------
elif page == "Classification Lab":
    st.header("🧪 Classification Laboratory")
    st.write("Move the slider to simulate an MQ-2 reading (0 to 1023).")

    reading = st.slider("Demo Sensor Value", min_value=0, max_value=1023, value=200)

    st.metric("Demo Reading", reading)

    if reading < 260:
        st.success("🟢 NORMAL")
        st.write("Signal is within the illustrative baseline band.")
    elif reading <= 400:
        st.warning("🟡 MODERATE")
        st.write("Signal is elevated. Continue monitoring.")
    else:
        st.error("🔴 HIGH / ALERT")
        st.write("Illustrative alert threshold exceeded.")

    st.caption(
        "Proposed demo values (baseline = 200), "
        "not validated MQ-2 thresholds or AQI values."
    )

    st.markdown("---")
    st.subheader("Classification Reference")

    data = {
        "State": ["NORMAL", "MODERATE", "HIGH / ALERT"],
        "Demo Value": ["0–259", "260–400", "401–1023"],
        "Response": ["Normal status", "Monitor", "Alert"]
    }
    st.dataframe(pd.DataFrame(data), hide_index=True)

# ---------- MQ2 RESEARCH ----------
elif page == "MQ-2 Research":
    st.header("🔬 MQ-2 Sensor Research")
    st.write("MQ-2 is a semiconductor gas sensor that responds to several combustible gases.")

    st.subheader("Gas Sensitivity")
    for gas in ["LPG", "Methane", "Propane", "Hydrogen", "Smoke", "Alcohol vapour"]:
        st.write("• " + gas)

    st.markdown("---")
    st.subheader("Important Technical Terms")
    st.markdown("""
    - *Rs:* Sensor resistance under current conditions.
    - *Ro:* Reference resistance determined during calibration.
    - *Rs/Ro:* Normalized resistance ratio.
    - *ppm:* Parts per million.
    - *ADC:* Analog-to-digital converter.
    """)
    st.info(
        "MQ-2 responds to multiple gases. A single reading cannot "
        "reliably identify which particular gas is present."
    )

# ---------- CALIBRATION ----------
elif page == "Calibration":
    st.header("⚙️ Sensor Calibration")
    st.write("Calibration establishes a reference for interpreting sensor measurements.")

    reasons = {
        "Sensor variation": "Different sensors may produce different readings.",
        "Temperature": "Temperature can influence sensor response.",
        "Humidity": "Humidity can affect measurement behaviour.",
        "Sensor ageing": "Sensor characteristics may drift over time.",
        "Reference comparison": "Calibration supports meaningful comparisons."
    }
    for title, description in reasons.items():
        with st.expander(title):
            st.write(description)

    st.warning(
        "Datasheets typically ask for an initial preheat of more than "
        "24 hours. Calibration should use a controlled reference setup "
        "and manufacturer guidance."
    )

# ---------- FLOWCHART ----------
elif page == "Decision Flowchart":
    st.header("🔄 Decision-Making Process")

    steps = [
        ("01", "START", "Begin monitoring"),
        ("02", "READ SENSOR", "Acquire MQ-2 sensor signal"),
        ("03", "VALIDATE", "Check reading and sensor status"),
        ("04", "NORMALIZE", "Compare with calibrated reference"),
        ("05", "CLASSIFY", "Apply proposed project thresholds"),
        ("06", "DISPLAY", "Show NORMAL / MODERATE / HIGH"),
        ("07", "REPEAT", "Go back to Read Sensor")
    ]

    for number, title, description in steps:
        st.markdown(
            f"""
            <div style="background:#1B2B36; border:1px solid #42E6C5;
                        border-radius:12px; padding:14px; margin:8px 0;
                        text-align:center;">
                <h3>{number} | {title}</h3>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
        if number != "07":
            st.markdown(
                "<h3 style='text-align:center;color:#42E6C5'>↓</h3>",
                unsafe_allow_html=True
            )

    st.caption("Classification thresholds must be validated before real sensor deployment.")

# ---------- FOOTER ----------
st.markdown("---")
st.caption("AIRGUARD AI | AI / Research | Member 1 | Educational Research Prototype")