		
from gtts import gTTS 
import streamlit as st
import tempfile
import time
import os
from openai import OpenAI 
import speech_recognition as sr

# 🔑 API KEY
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.set_page_config(page_title="AI Interview Pro MAX", layout="centered")

# ---------- UI ----------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#0f2027,#203a43,#2c5364);
    color:white;
}
</style>
""", unsafe_allow_html=True)

st.title("🔥 AI Interview Pro MAX")
st.write("Premium unlock karo 👇")
user_email = st. text_input("Enter your email")

payment_link = "https://rzp.io/rzp/mWJlPUsp"

st.markdown(
    f"""
    <a href="{payment_link}" target="_blank">
        <button style="
            background-color:#00cc66;
            color:white;
            padding:12px 25px;
            border:none;
            border-radius:12px;
            font-size:18px;
            cursor:pointer;">
            💳 Pay ₹149 Now
        </button>
    </a>
    """,
    unsafe_allow_html=True
)

# ---------- ALL LANGUAGES ----------
languages = [ "English","Hindi","Urdu","Spanish","French","German", "Chinese","Japanese","Arabic","Russian","Marathi","Tamil","Telugu"
]

# ---------- ALL INTERVIEW TYPES ----------
types = [
    "Job Interview","HR Interview","Technical Interview",
    "Business Pitch","Startup Investor","Exam Viva",
    "College Interview","Mock Interview","Sales Interview"
]

lang = st.selectbox("🌐 Language", languages)
mode = st.selectbox("🎯 Interview Type", types)

# ---------- SESSION ----------
if "history" not in st.session_state:
    st.session_state.history = []
    st.session_state.score = 0

# ---------- MIC FUNCTION ----------
def mic_input():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("🎤 बोलो...")
        audio = r.listen(source)
    try:
        return r.recognize_google(audio)
    except:
        return ""

# ---------- START ----------
if st.button("🚀 Start Interview"):
    st.session_state.history = []
    st.session_state.score  = 0
    st.success("Started!")

# ---------- AI QUESTION ----------
def get_question():
    prompt = f"Ask 1 {mode} interview question in {lang}"

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content

# ---------- FEEDBACK ----------
def get_feedback(ans):
    prompt = f"""
    Analyze answer: {ans}
    Give:
    Score /10
    Mistakes
    Improve tips
    """
    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    )
    return res.choices[0].message.content

# ---------- NEXT QUESTION ----------
if st.button("❓ Next"):
    st.session_state.q = get_question()

# ---------- SHOW ----------
if "q" in st.session_state:
    st.subheader("🧠 AI Interviewer")
    st.write(st.session_state.q)

    # 🔊 Voice output
    tts = gTTS(st.session_state.q)
    fp = tempfile.NamedTemporaryFile(delete=False)
    tts.save(fp.name)
    st.audio(fp.name)

    col1, col2 = st.columns(2)

    with col1:
        text_ans = st.text_input("✍️ Answer")

    with col2:
        if st.button("🎤 Mic"):
            text_ans = mic_input()
            st.success(text_ans)

    if st.button("✅ Submit"):
        if text_ans != "":
            fb = get_feedback(text_ans)

            import re
            score = int(re.search(r'\d+', fb).group())

            st.session_state.score += score
            st.session_state.history.append((st.session_state.q, text_ans, fb))

            st.success(fb)

            time.sleep(1)
            del st.session_state.q
            st.rerun()

# ---------- DASHBOARD ----------
st.markdown("## 📊 Dashboard")
st.write("Questions:", len(st.session_state.history))
st.write("Score:", st.session_state.score)

# ---------- HISTORY ----------
st.markdown("## 📜 History")
for q,a,f in st.session_state.history:
    st.write("Q:", q)
    st.write("A:", a)
    st.write("Feedback:", f)
    st.write("---")