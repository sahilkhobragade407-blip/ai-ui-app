import streamlit as st

st.set_page_config(page_title="AI Interview Pro MAX", layout="wide")

# SESSION
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# LOGIN UI
if not st.session_state.logged_in:
    st.markdown("""
    <style>
    body {
        background: #0f172a;
    }
    .card {
        background: #1e293b;
        padding: 40px;
        border-radius: 20px;
        width: 350px;
        margin: auto;
        margin-top: 100px;
        box-shadow: 0px 0px 20px rgba(0,0,0,0.5);
    }
    h1 {
        text-align: center;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("<h1>🔐 Login</h1>", unsafe_allow_html=True)

    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Login"):
        if user == "admin" and pwd == "1234":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Wrong credentials")

    st.markdown('</div>', unsafe_allow_html=True)

# AFTER LOGIN
else:
    st.switch_page("pages/app.py")