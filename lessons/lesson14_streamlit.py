import streamlit as st

#name = st.text_input("Enter your ad text here:")
#st.write(f"Your ad text is: {name}")

#faylin_formati = st.selectbox("Select your file format:", ["PDF", "DOCX", "TXT"])
#st.write(f"You selected: {faylin_formati}")

with st.form("seklin_formati"):
    adamin_adi = st.text_input("Enter your ad text here:")
    faylin_formati = st.selectbox("Select your file format:", ["PDF", "DOCX", "TXT"])
    submitted = st.form_submit_button("Submit")
