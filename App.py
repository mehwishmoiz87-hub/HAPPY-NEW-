import streamlit as st

# Page configuration
st.set_page_config(
    page_title="For Ms. Khalida",
    page_icon="🎉",
)

# Styling for pink/white theme and heart balloons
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
    .heart-btn {
        background-color: #FF66B2;
        color: white;
        font-size: 24px;
        font-weight: bold;
        border: none;
        border-radius: 50%;
        width: 120px;
        height: 120px;
        cursor: pointer;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        transition: transform 0.2s;
        margin: 10px;
    }
    .heart-btn:hover {
        transform: scale(1.1);
        background-color: #FF3385;
    }
    .wish-box {
        background-color: #FFE6F2;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #FF3385;
        margin-top: 10px;
        font-size: 18px;
        font-weight: bold;
        color: #333333;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Manage app state
if "step" not in st.session_state:
    st.session_state.step = "passcode"
if "wishes" not in st.session_state:
    st.session_state.wishes = {
        "wish1": False,
        "wish2": False,
        "wish3": False,
    }
if "show_letter" not in st.session_state:
    st.session_state.show_letter = False

st.markdown(
    '<p class="title-text">For Ms. Khalida</p>',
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

# Step 2: Interactive Heart Balloons
elif st.session_state.step == "hearts":
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.header("❤️ Pop the Hearts for Wishes!")
    st.write(
        "Click on the large heart balloons below to pop them and reveal your wishes."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("🎈\nWish 1", key="w1"):
            st.session_state.wishes["wish1"] = True

    with col2:
        if st.button("🎈\nWish 2", key="w2"):
            st.session_state.wishes["wish2"] = True

    with col3:
        if st.button("🎈\nWish 3", key="w3"):
            st.session_state.wishes["wish3"] = True

    if st.session_state.wishes["wish1"]:
        st.markdown(
            '<div class="wish-box">✨ Wish 1: May this year bring you endless joy!</div>',
            unsafe_allow_html=True,
        )
    if st.session_state.wishes["wish2"]:
        st.markdown(
            '<div class="wish-box">✨ Wish 2: Health and happiness to you always.</div>',
            unsafe_allow_html=True,
        )
    if st.session_state.wishes["wish3"]:
        st.markdown(
            '<div class="wish-box">✨ Wish 3: Success in every step you take.</div>',
            unsafe_allow_html=True,
        )

    if (
        st.session_state.wishes["wish1"]
        and st.session_state.wishes["wish2"]
        and st.session_state.wishes["wish3"]
    ):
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
        st.session_state.wishes = {
            "wish1": False,
            "wish2": False,
            "wish3": False,
        }
        st.session_state.show_letter = False
        st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)
