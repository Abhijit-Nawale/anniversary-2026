import streamlit as st

# Setup the page look
st.set_page_config(page_title="Anniversary Surprise!", page_icon="❤️")

# Create a "State" to remember if she clicked the button
if 'celebrate' not in st.session_state:
    st.session_state.celebrate = False

# --- PAGE 1: THE FUNNY PART ---
if not st.session_state.celebrate:
    st.title("⚠️ System Alert: Subscription Update")
    st.subheader("Your 'Amazing Wife & Mom' membership is up for renewal!")
    
    st.write("Current Member: **Aarti**")
    st.write("Membership Status: **Legendary**")
    
    st.info("Do you wish to extend your contract with Abhijit for another 100 years?")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("YES! (Confirm Renewal)"):
            st.session_state.celebrate = True
            st.rerun()
    with col2:
        if st.button("NO (Error 404)"):
            st.error("Action Blocked: 'No' is not a valid response for this user.")

# --- PAGE 2: THE CELEBRATION ---
else:
    st.balloons()
    st.title("Happy 5th Anniversary, Aarti! ❤️")
    
    # 1. Play your Video
    # Make sure your file is named 'anniversary_video.mp4'
    try:
        video_file = open('anniversary_video.mp4', 'rb')
        video_bytes = video_file.read()
        st.video(video_bytes)
    except FileNotFoundError:
        st.warning("🎥 Video file not found. Make sure 'anniversary_video.mp4' is in your GitHub folder!")

    # 2. Your Message
    st.markdown(f"""
    ### 16.02.2021 – 16.02.2026
    Five years of love, laughter, and building our life together. 
    Thank you for being the heart of our home and the best mother to **Arjun**.
    """)

    # 3. Optional: Extra Photos below the video
    # If you still want photos, keep this. If not, you can delete this section.
    st.write("---")
    st.write("I love you more every day! — Abhijit")