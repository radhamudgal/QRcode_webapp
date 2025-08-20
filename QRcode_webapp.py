import streamlit as st
import qrcode
from io import BytesIO

# Custom CSS for nicer UI
st.markdown(
    """
    <style>
    .main {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        margin-top: 50px;
        font-family: Arial, sans-serif;
    }
    .stButton > button {
        background-color: #4CAF50;
        color: white;
        height: 50px;
        width: 180px;
        font-size: 18px;
        border-radius: 10px;
        border: none;
        cursor: pointer;
        transition: background-color 0.3s ease;
    }
    .stButton > button:hover {
        background-color: #45a049;
    }
    .stTextInput>div>input {
        height: 40px;
        font-size: 16px;
        border-radius: 8px;
        border: 1.5px solid #ccc;
        padding-left: 10px;
        width: 300px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="main">', unsafe_allow_html=True)

st.title("🔗 URL to QR Code Generator")

url = st.text_input("Enter a URL", placeholder="e.g. https://example.com?id=u8")

if url:
    if not url.startswith("http"):
        url = "https://" + url

    qr = qrcode.make(url)
    img_bytes = BytesIO()
    qr.save(img_bytes, format="PNG")
    img_bytes.seek(0)

    st.image(img_bytes, caption="Scan this QR Code", width=250)
    st.download_button(
        label="📥 Download QR Code",
        data=img_bytes,
        file_name="qr_code.png",
        mime="image/png"
    )

st.markdown('</div>', unsafe_allow_html=True)
