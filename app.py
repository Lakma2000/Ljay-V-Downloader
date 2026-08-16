import streamlit as st
import yt_dlp
import os

st.set_page_config(page_title="Video Downloader", page_icon="🎬", layout="centered")

st.title("🎬 Social Media Video Downloader")
st.write("Facebook, Instagram, TikTok, Pinterest links paste කරලා video එක download කරගන්න.")

url = st.text_input("Video URL එක මෙතනට Paste කරන්න:", placeholder="https://...")

if st.button("Download Video"):
    if url:
        st.info("Video එක Process වෙනවා, පොඩ්ඩක් ඉන්න...")
        try:
            ydl_opts = {
                'format': 'best',
                'outtmpl': 'downloaded_video.%(ext)s',
                'noplaylist': True,
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            
            # Find downloaded file
            downloaded_file = None
            for file in os.listdir('.'):
                if file.startswith("downloaded_video"):
                    downloaded_file = file
                    break
            
            if downloaded_file:
                st.success("Hari! Download කරගන්න ලෑස්තියි.")
                with open(downloaded_file, "rb") as file:
                    st.download_button(
                        label="⬇️ Download Video File",
                        data=file,
                        file_name="video.mp4",
                        mime="video/mp4"
                    )
                # Cleanup file after showing download button
                os.remove(downloaded_file)
        except Exception as e:
            st.error(f"Error එකක් ආවා: {str(e)}")
    else:
        st.warning("කරුණාකර valid URL එකක් ඇතුළත් කරන්න.")