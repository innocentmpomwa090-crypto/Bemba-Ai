import streamlit as st
import os

st.set_page_config(page_title="Bemba-Ai", page_icon="🇿🇲")
st.title("🇿🇲 Bemba-Ai")
st.write("Type in English, I reply in Bemba with my voice.")

# --- Your dictionary - you can keep adding here, or just upload audio ---
bemba_dict = {
    "hello": "mulishani",
    "how are you": "muli shani",
    "thank you": "natotela",
    "good morning": "mwauka bwino",
    "goodbye": "shalapo",
    "water": "amenshi",
    "food": "ifyakulya",
}

user_text = st.text_input("You:", placeholder="Type hello, thank you...")

if user_text:
    key = user_text.lower().strip()
    bemba = bemba_dict.get(key, "Sorry, I don't know that one yet.")
    st.success(f"Bemba-Ai: {bemba}")

    # Try to play YOUR voice file if it exists: audio/natotela.mp3
    audio_path = f"audio/{bemba.replace(' ', '_')}.mp3"
    if os.path.exists(audio_path):
        st.audio(audio_path)
        st.caption("🔊 Playing in my voice")
    else:
        st.caption("🔊 Audio coming soon - upload your voice for this word")

st.divider()
st.subheader("📚 Learn Bemba - From My Uploads")

# --- Auto-show everything you upload, NO CODE NEEDED ---
for folder, title in [("images", "🖼️ Images"), ("notes", "📝 Notes"), ("podcasts", "🎙️ Podcasts / Radio")]:
    st.write(f"### {title}")
    if os.path.exists(folder):
        for file in os.listdir(folder):
            path = os.path.join(folder, file)
            if file.endswith((".png", ".jpg", ".jpeg")):
                st.image(path, caption=file)
            elif file.endswith((".mp3", ".wav", ".m4a")):
                st.audio(path)
            elif file.endswith(".pdf"):
                st.write(f"📄 {file}")
    else:
        st.write("No files yet - upload to start")
