import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Happy New Year 2027",
    page_icon="🎉",
)

# Styling for pink and white card theme
st.markdown(
    """
    <style>
    .stApp {
        background-color: #FFF0F5;
        color: #333333;
    }
    .custom-card {
        background-color: #FFFFFF;
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        border: 2px solid #FFC0CB;
        margin-bottom: 20px;
    }
    .title-text {
        color: #D946EF;
        text-align: center;
        font-size: 36px;
        font-weight: bold;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Manage app state
if "step" not in st.session_state:
    st.session_state.step = "passcode"
if "hearts_popped" not in st.session_state:
    st.session_state.hearts_popped = 0
if "show_letter" not in st.session_state:
    st.session_state.show_letter = False

st.markdown(
    '<p class="title-text">🎉 Happy New Year 2027 🎉</p>',
    unsafe_allow_html=True,
)

# Step 1: Passcode
if st.session_state.step == "passcode":
    st.subheader("🔒 Security Access")
    passcode = st.text_input(
        "Enter Passcode to Continue", type="password"
    )
    if st.button("Continue"):
        if passcode == "2648":
            st.session_state.step = "hearts"
            st.rerun()
        else:
            st.error("Invalid passcode. Try 2648.")

# Step 2: Interactive Hearts
elif st.session_state.step == "hearts":
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.header("❤️ Pop the Hearts for Wishes!")
    st.write("Click on the hearts below to unlock your wishes.")

    col1, col2, col3 = st.columns(3)

    if (
        col1.button("❤️ Wish 1")
        and st.session_state.hearts_popped < 3
    ):
        st.session_state.hearts_popped += 1
        st.write("✨ Wish 1: May this year bring you endless joy!")
    if (
        col2.button("❤️ Wish 2")
        and st.session_state.hearts_popped < 3
    ):
        st.session_state.hearts_popped += 1
        st.write(
            "✨ Wish 2: Health and happiness to you always."
        )
    if (
        col3.button("❤️ Wish 3")
        and st.session_state.hearts_popped < 3
    ):
        st.session_state.hearts_popped += 1
        st.write(
            "✨ Wish 3: Success in every step you take."
        )

    if st.session_state.hearts_popped == 3:
        if st.button("Continue to Letter"):
            st.session_state.step = "letter"
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# Step 3: Letter for Teacher
elif st.session_state.step == "letter":
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.header("💌 A Special Letter")

    if st.button("Open Letter"):
        st.session_state.show_letter = True

    if st.session_state.show_letter:
        st.markdown("""
        ### Dear Ms. Khalida,
        
        You are the best teacher. Thank you for your guidance, patience, and inspiration. 
        
        Wishing you a very Happy New Year 2027!
        """)
        if st.button("Continue to Celebration"):
            st.session_state.step = "celebrate"
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# Step 4: Celebration
elif st.session_state.step == "celebrate":
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.title("🎉 Happy New Year 2027! 🎉")
    st.balloons()
    st.write(
        "Wishing you a year full of joy, success, and celebration!"
    )

    if st.button("Restart"):
        st.session_state.step = "passcode"
        st.session_state.hearts_popped = 0
        st.session_state.show_letter = False
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)
    
