import streamlit as st
from core.self_healing import heal

st.set_page_config(page_title="NAYEEM-NEXUS-2041", layout="wide")
st.markdown("<style>.stApp{background:#050505} h1{color:#00F5FF} .stButton>button{background:#00F5FF;color:#000;font-weight:800}</style>", unsafe_allow_html=True)
st.title("NAYEEM-NEXUS-2041")
st.caption("Autonomous Sentient OS | By Mohammad Subhan Pasha")

if st.button("RUN HEALTH SCAN"):
    h = heal()
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("CPU", f"{h['cpu']}%")
    c2.metric("RAM", f"{h['ram']}%")
    c3.metric("DISK", f"{h['disk']}%")
    c4.metric("STATUS", h["status"])
    st.success(f"Self-Healing Action: {h['action']}")

st.subheader("Audit Log")
try:
    st.code(open("audit.log", encoding="utf-8").read())
except FileNotFoundError:
    st.info("No audit events yet. Run a health scan.")
