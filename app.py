import streamlit as st
from datetime import datetime

st.set_page_config(page_title="CrisisGuard AI", page_icon="🚨", layout="centered")

st.markdown("""
    <style>
        .stApp { background-color: #0F172A; color: #F1F5F9; }
        .big-title { font-size: 50px !important; font-weight: bold; color: #FF3B5C; text-align: center; }
        .subtitle { font-size: 22px; text-align: center; color: #94A3B8; }
        .card { background-color: #1E2937; padding: 20px; border-radius: 15px; }
        .stButton>button { background-color: #FF3B5C; color: white; border-radius: 12px; height: 55px; font-size: 18px; }
        .severity-critical { background: linear-gradient(90deg, #FF3B5C, #FF1744); color: white; padding: 15px; border-radius: 12px; text-align: center; font-size: 22px; font-weight: bold; }
    </style>
""", unsafe_allow_html=True)

st.markdown('<p class="big-title">🚨 CrisisGuard AI</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Rapid Emergency Response for Hotels & Hospitality - India</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/fluency/200/fire-extinguisher.png", width=100)
    st.markdown("### 🏨 Grand Palace Hotel")
    st.caption("Chittoor, Andhra Pradesh")

# Pincode Input
st.subheader("📍 Your Current Location")
pincode = st.text_input("Enter your 6-digit Indian Pincode", placeholder="517001", max_chars=6)

uploaded_file = st.file_uploader("📸 Upload photo (optional)", type=["jpg", "jpeg", "png"])
st.markdown('</div>', unsafe_allow_html=True)

role = st.selectbox("👤 Who are you?", ["Hotel Staff", "Guest", "Manager"])

# Quick Buttons
st.subheader("🔥 Quick Emergency")
col1, col2, col3, col4 = st.columns(4)
with col1:
    if st.button("🔥 Fire / Smoke", use_container_width=True):
        st.session_state.user_input = "Smoke and fire visible in the area."
with col2:
    if st.button("🩹 Medical Emergency", use_container_width=True):
        st.session_state.user_input = "Guest is unconscious and not breathing normally."
with col3:
    if st.button("🚨 Suspicious Activity", use_container_width=True):
        st.session_state.user_input = "Suspicious person near guest rooms."
with col4:
    if st.button("🌊 Flood / Water Leak", use_container_width=True):
        st.session_state.user_input = "Water flooding on ground floor."

# Description
st.markdown('<div class="card">', unsafe_allow_html=True)
user_input = st.text_area("Describe the emergency in detail:", value=st.session_state.get("user_input", ""), height=120)
st.markdown('</div>', unsafe_allow_html=True)

# Analyze Button
if st.button("🚀 Analyze & Get Response", type="primary", use_container_width=True):
    if not pincode or len(pincode) != 6:
        st.error("❌ Please enter a valid 6-digit Pincode (example: 517001)")
    elif not user_input:
        st.error("❌ Please describe the emergency.")
    else:
        with st.spinner("🔍 Finding nearest assistance near your pincode..."):
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

            st.success("✅ Analysis Complete")
            st.markdown("### 🛟 Recommended Response")

            st.markdown(f"""
            **Severity:** Critical  
            **Immediate Actions:** Stay calm, alert others, move to safe zone if needed.  
            **Call:** 101 (Fire), 102 (Ambulance), 108 (Emergency)
            """)

            st.markdown('<div class="severity-critical">🔴 CRITICAL - ACT NOW</div>', unsafe_allow_html=True)

            # Dynamic Resources based on pincode and emergency
            st.markdown(f"### 🗺️ Nearest Assistance Near Pincode **{pincode}**")

            # Smart demo logic
            if pincode.startswith("517"):
                fire_time = "3-5 minutes"
                hospital_time = "7-9 minutes"
                firstaid_time = "40 seconds"
                region = "Chittoor"
            elif pincode.startswith("500"):
                fire_time = "5-7 minutes"
                hospital_time = "10-12 minutes"
                firstaid_time = "1 minute"
                region = "Hyderabad"
            elif pincode.startswith("600"):
                fire_time = "4-6 minutes"
                hospital_time = "9-11 minutes"
                firstaid_time = "50 seconds"
                region = "Chennai"
            else:
                fire_time = "4-8 minutes"
                hospital_time = "8-15 minutes"
                firstaid_time = "1 minute"
                region = "your area"

            if "fire" in user_input.lower() or "smoke" in user_input.lower():
                st.markdown(f"**🔴 Nearest Fire Station** → {fire_time}")
                st.markdown(f"**🔴 Fire Extinguisher Point** → {firstaid_time}")
            elif "medical" in user_input.lower() or "unconscious" in user_input.lower():
                st.markdown(f"**🟢 Nearest Hospital** → {hospital_time}")
                st.markdown(f"**🟢 First Aid Centre** → {firstaid_time}")
            else:
                st.markdown(f"**🟡 Security / Help Desk** → {firstaid_time}")

            # Live Google Maps Links (personalized with pincode)
            st.markdown("### 📍 Open in Google Maps")
            st.markdown(f"[🔥 Search Fire Station near {pincode}](https://www.google.com/maps/search/fire+station+near+{pincode})")
            st.markdown(f"[🏥 Search Hospital near {pincode}](https://www.google.com/maps/search/hospital+near+{pincode})")
            st.markdown(f"[🚑 Search Ambulance near {pincode}](https://www.google.com/maps/search/ambulance+near+{pincode})")

            st.info(f"✅ Incident logged at {timestamp}")

            with open("incident_log.txt", "a", encoding="utf-8") as f:
                f.write(f"{timestamp} | Pincode: {pincode} | Role: {role} | {user_input}\n")

# Past Incidents
st.divider()
with st.expander("📋 View Past Incidents"):
    st.write("No incidents logged yet.")

st.caption("CrisisGuard AI • Dynamic Pincode-based Nearest Assistance • Google Solution Challenge 2026")