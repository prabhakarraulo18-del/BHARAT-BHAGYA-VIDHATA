import streamlit as st
import google.generativeai as genai
from datetime import datetime
genai.configure(api_key="AIzaSyBbNisQQEDmgikp_lyARGNoZms44UjvxH0")
model = genai.GenerativeModel('gemini-1.5-flash')
st.set_page_config(page_title="Bharat Bhaagya Vidhata", page_icon="🇮🇳", layout="wide")
st.markdown("""<style>.stApp { background-color: #0a0a0a; color: #ffffff; } .blueprint-box { border: 3px solid #D4AF37; padding: 30px; border-radius: 15px; background-color: #161b22; border-left: 10px solid #FF9933; border-right: 10px solid #138808;} .stButton>button { background: linear-gradient(90deg, #FF9933, #ffffff, #138808); color: #000080; font-weight: bold; border-radius: 10px; border: none; height: 50px;}</style>""", unsafe_allow_html=True)
st.markdown("""<div style="background-color:#FF9933; padding:15px; border-radius:15px 15px 0 0; text-align:center;"><h1 style="color:white; margin:0; letter-spacing: 2px;">BHARAT BHAAGYA VIDHATA</h1></div><div style="background-color:#FFFFFF; padding:5px; text-align:center;"><h4 style="color:#000080; margin:0; font-weight:bold;">AKHANDA BHARAT: INTEGRATED SUCCESS BLUEPRINT</h4></div><div style="background-color:#138808; padding:15px; border-radius:0 0 15px 15px; margin-bottom:30px;"></div>""", unsafe_allow_html=True)
with st.sidebar:
    st.title("🇮🇳 Portal Menu")
    mode = st.radio("Select:", ["🔱 Success Blueprint", "🕉️ Heritage & Wisdom"])
    name = st.text_input("Full Name")
    if mode == "🔱 Success Blueprint":
        dob = st.date_input("Date of Birth")
        routine = st.selectbox("Routine:", ["4 AM Vedic", "6 AM Balanced", "Flexible Flow"])
if mode == "🔱 Success Blueprint":
    if st.button("🔥 INVOKE MY DESTINY"):
        if name:
            with st.spinner("Consulting the Stars..."):
                res = model.generate_content(f"Create a 6-part 'Ultimate Integrated Blueprint' for {name}, born {dob}. Style: {routine}. Include Numerology, Routine, Master's Code, Remedies, Gita Template, and Career.")
                st.markdown(f'<div class="blueprint-box">{res.text}</div>', unsafe_allow_html=True)
                st.balloons()
else:
    if q := st.chat_input("Ask about Indian Heritage..."):
        with st.chat_message("assistant"):
            res = model.generate_content(f"Indian Culture Expert: {q}")
            st.write(res.text)
