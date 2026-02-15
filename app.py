import streamlit as st
import time

# --- CONFIGURATION ---
st.set_page_config(page_title="Happy Anniversary!", page_icon="❤️")

# Initializing a simple "page tracker" in the session
if 'page' not in st.session_state:
    st.session_state.page = 'funny'

# --- PAGE 1: THE FUNNY QUESTION ---
if st.session_state.page == 'funny':
    st.title("⚠️ Urgent Account Notification")
    st.subheader("Your 'Best Wife Ever' subscription is expiring today!")
    
    st.write("Do you wish to renew your contract for another year of dealing with my jokes?")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("YES! (And I want a bonus gift)"):
            st.session_state.page = 'celebrate'
            st.rerun()
            
    with col2:
        if st.button("NO (Error 404: Option Not Found)"):
            st.warning("Invalid choice. Please try again. System does not recognize 'No'.")

# --- PAGE 2: THE CELEBRATION ---
elif st.session_state.page == 'celebrate':
    st.balloons()
    st.title("Happy 5th Anniversary! ❤️")
    
    # 1. Add your Audio
    # Replace 'our_song.mp3' with your actual file name
    try:
        audio_file = open('our_song.mp3', 'rb')
        audio_bytes = audio_file.read()
        st.audio(audio_bytes, format='audio/mp3', start_time=0)
    except FileNotFoundError:
        st.info("🎵 *Music will play here once you add 'our_song.mp3' to your folder!*")

    st.write("### Five years down, forever to go.")

    # 2. Photo Gallery
    # You can list your photo filenames here
    images = ['photo1.jpg', 'photo2.jpg', 'photo3.jpg'] 
    
    cols = st.columns(len(images))
    for i, img_path in enumerate(images):
        try:
            cols[i].image(img_path, use_container_width=True)
        except:
            cols[i].write(f"[Photo {i+1} goes here]")

    st.write("---")
    st.write("Thank you for being the best partner and a wonderful mother to Arjun. I love you!")