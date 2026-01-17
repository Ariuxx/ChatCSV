import streamlit as st
import pandas as pd
import pandasai as pai
import importlib
from pandasai_litellm.litellm import LiteLLM
import os
from dotenv import load_dotenv

load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")

def chat_with_csv(df, prompt):
    llm = LiteLLM(
        model= "gpt-4.1-mini",
        api_key=openai_api_key
    )
    pai.config.set({"llm": llm})
    sdf = pai.DataFrame(df)
    result = sdf.chat(prompt)
    print(result)
    return result

st.set_page_config(layout='wide')
st.title("Chat CSV")
input_csv = st.file_uploader("Sube tu documento CVS", type=['csv'])

if input_csv is not None:
    col1, col2 = st.columns([1,1])

    with col1:
        st.info("CSV upload successfully")
        data = pd.read_csv(input_csv)
        st.dataframe(data)

    with col2:
        st.info("Chat con tu CSV")

        input_text = st.text_area("¿Qué quieres saber?")
        if input_text is not None:
            if st.button("Chat"):
                st.info("User: " + input_text)
                result = chat_with_csv(data, input_text)
                st.success(result)


