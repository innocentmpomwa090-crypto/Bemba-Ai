import streamlit as st
import os
from pathlib import Path

st.set_page_config(page_title="Bemba-Ai Zambia", layout="wide")
st.title("📚 Learn Bemba - From My Uploads")
st.write("Type hello, thank you...")

# Find image folder - check ALL possible names
base = Path(".")
image_folders = ["Image", "image", "Images", "images", "IMG", "img"]
image_files = []

for folder in image_folders:
    p = base / folder
    if p.exists():
        for f in p.iterdir():
            if f.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp"]:
                if f.name != ".keep":
                    image_files.append(f)

# Also check files in main folder just in case
for f in base.iterdir():
    if f.is_file() and f.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp"]:
        image_files.append(f)

st.header("🖼️ Images")
if image_files:
    for img in image_files:
        st.image(str(img), caption=img.name, use_container_width=True)
else:
    st.write("No files yet - upload to start")

st.header("📝 Notes")
st.write("No files yet - upload to start")

st.header("🎙️ Podcasts / Radio")
st.write("No files yet - upload to start")

st.success(f"Found {len(image_files)} image(s)")
