import streamlit as st

# Session state to manage the step-by-step flow
if "step" not in st.session_state:
    st.session_state.step = "passcode"
if "hearts_popped" not in st.session_state:
    st.session_state.hearts_popped = 0

# Step 1: Passcode
if st.session_state.step == "passcode":
    st.title("🔒 Security Access")
    passcode = st.text_input(
        "Enter Passcode to Continue", type="password"
    )
    if st.button("Continue"):
        if passcode == "2648":
            st.session_state.step = "hearts"
            st.rerun()
        else:
            st.error("Invalid passcode. Try 2648.")

# Step 2: Interactive Hearts/Balloons
elif st.session_state.step == "hearts":
    st.title("❤️ Pop the Hearts for Wishes!")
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
        st.write("✨ Wish 2: Health and happiness to you always.")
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

# Step 3: Letter for Teacher
elif st.session_state.step == "letter":
    st.title("💌 A Special Letter")
    st.write("Click below to open the letter.")

    if st.button("Open Letter"):
        st.markdown("""
        ### Dear Ms. Khalida,
        
        You are the best teacher. Thank you for your guidance, patience, and inspiration. 
        
        Wishing you a very Happy New Year 2027!
        """)
        if st.button("Continue to Celebration"):
            st.session_state.step = "celebrate"
            st.rerun()

# Step 4: Celebration
elif st.session_state.step == "celebrate":
    st.title("🎉 Happy New Year 2027! 🎉")
    st.balloons()  # Simulating fireworks/celebration
    st.write(
        "Wishing you a year full of joy, success, and celebration!"
    )
    if st.button("Restart"):
        st.session_state.step = "passcode"
        st.session_state.hearts_popped = 0
        st.rerun()
        
