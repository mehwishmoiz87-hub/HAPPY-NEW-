import streamlit as st

st.set_page_config(page_title="Happy New Year 2027", page_icon="🎉")

st.markdown(
    """
    <style>
    .title {
        font-family: 'Arial Black', sans-serif;
        color: #FF4B4B;
        text-align: center;
        font-size: 32px;
    }
    .subtitle {
        text-align: center;
        font-size: 18px;
        color: #555555;
    }
    .card {
        background-color: #F8F9FA;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #FF4B4B;
        margin-bottom: 20px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

st.sidebar.title("Security")
passcode_input = st.sidebar.text_input(
    "Enter Passcode to Unlock App", type="password"
)

if passcode_input == "2648":
    st.session_state.authenticated = True

if st.session_state.authenticated:
    st.markdown('<div class="title">🎉 Happy New Year 2027 🎉</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">A special tribute to our respected teacher</div>', unsafe_allow_html=True)

    st.write("---")

    st.markdown('<div class="card"><h3>🌟 A Message of Gratitude</h3><p>Thank you for your endless patience, guidance, and wisdom. You have shaped our minds and inspired our futures.</p></div>', unsafe_allow_html=True)

    st.markdown('<div class="card"><h3>💡 Inspiration</h3><p>Your dedication goes beyond textbooks. You teach us how to think, dream, and succeed.</p></div>', unsafe_allow_html=True)

    st.markdown('<div class="card"><h3>🎊 Best Wishes</h3><p>May the year 2027 bring you immense joy, good health, and success in all your endeavors.</p></div>', unsafe_allow_html=True)

    if st.button("Celebrate!"):
        st.balloons()
        st.success("Wishing you a wonderful year ahead!")

    if st.sidebar.button("Lock App"):
        st.session_state.authenticated = False
        st.rerun()

else:
    st.warning("Please enter the correct passcode in the sidebar to view the greeting card.")
  
