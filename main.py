import streamlit as st
from google import genai
import openai
from openai import OpenAI

st.write("# 🕵️API KEY Checker")
st.info("Click 'Check🔍' to validate your API Key.")

def checkGemini(api_key):
    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(model="gemini-2.5-flash", contents="Hii, How are you?")
        return f"✅ **Success!** API Key is valid.\n\n"
    except:return f"⚠️ **API KEY is not valid**"


def checkOpenAI(api_key):
    try:
        client = OpenAI(api_key=api_key)
        client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "hello"}],
            max_tokens=5,
        )
        return "✅ **Success!** OpenAI API Key is valid and active."
    except:return f"⚠️ **An Unexpected Error Occurred:**"

def main():
    st.write("#### 1. Gemini")
    api_key = st.text_input("Enter API KEY", type="password",key="geminiInput") 

    if st.button("Check🔍",key="gemini"):
        if api_key:
            with st.spinner('Checking API Key...'):
                result = checkGemini(api_key)
                st.write(result)
        else:st.error("🤫Enter API key")
    else:pass

    st.write("#### 2. OpenAI")
    api_key = st.text_input("Enter API KEY", type="password",key="openAIInput") 

    if st.button("Check🔍",key="openAI"):
        if api_key:
            with st.spinner('Checking API Key...'):
                result = checkOpenAI(api_key)
                st.write(result)
        else:st.error("🤫Enter API key")
    else:pass

if __name__ == "__main__":
    main() 