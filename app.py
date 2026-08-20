import streamlit as st
import os
from huggingface_hub import InferenceClient

st.set_page_config(
    page_title="My English AI Coach",
    page_icon="🎓"
)

st.title("🎓 English Coach & Grammar AI")
st.write("Dibuat khusus untuk persiapan kerja remote & interview.")
try:
    HF_TOKEN = st.secrets["HF_TOKEN"]
except:
    st.error("HF_TOKEN belum diset di rahasia Streamlit.")
    st.stop()

client = InferenceClient(
    api_key=HF_TOKEN,
    provider="auto",
)

def query_ai(prompt):
    response = client.chat.completions.create(
       model="meta-llama/Llama-3.1-8B-Instruct",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=300,
        temperature=0.5,
    )

    return response.choices[0].message.content


mode = st.radio(
    "Pilih Bantuan AI hari ini:",
    [
        "📝 Cek & Perbaiki Grammar",
        "🗣️ Susun Kata-kata Interview"
    ]
)

user_input = st.text_area(
    "Masukkan teks bahasa Inggrismu (atau campur bahasa Indonesia juga boleh):"
)

if st.button("Proses dengan AI"):

    if user_input:

        st.info("AI sedang berpikir... tunggu sebentar ya 🚀")

        if mode == "📝 Cek & Perbaiki Grammar":

            prompt = f"""
You are an expert English teacher.

Correct the grammar of the following text.
Make it sound natural and professional.
Then briefly explain the mistakes.

User text:
{user_input}
"""

        else:

            prompt = f"""
You are a career coach.

The user wants to introduce themselves
in a remote job interview.

Based on the following raw input, create
a professional, confident, and polite
English introduction.

User input:
{user_input}
"""

        try:

            result = query_ai(prompt)

            st.success("Tadaaa! Ini Hasilnya:")
            st.write(result)

        except Exception as e:

            st.error("Terjadi error saat menghubungi AI.")
            st.exception(e)

    else:

        st.warning("Isi dulu teksnya ya!")