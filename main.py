import streamlit as st
from google import genai
from openai import OpenAI
import anthropic
import groq
import cohere

# Page Config
st.set_page_config(page_title="API Key Checker", page_icon="🕵️", layout="centered")

# Custom CSS for better UI
st.markdown("""
<style>
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 3em;
    }
    .stTextInput>div>div>input {
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Title and Description
st.title("🕵️ API Key Checker")
st.markdown("### Validate your API keys securely")
st.info("Select a provider from the sidebar to get started.")

# --- Validation Functions ---
def check_gemini(api_key):
    try:
        client = genai.Client(api_key=api_key)
        # Using a standard model that is likely to exist
        response = client.models.generate_content(model="gemini-2.0-flash-exp", contents="Test")
        return True, "✅ **Success!** Gemini API Key is valid."
    except Exception as e:
        # Fallback to try another model if the first one fails due to model not found, 
        # but usually auth error comes first.
        return False, f"⚠️ **Invalid:** {str(e)}"

def check_openai(api_key):
    try:
        client = OpenAI(api_key=api_key)
        client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "test"}],
            max_tokens=5
        )
        return True, "✅ **Success!** OpenAI API Key is valid."
    except Exception as e:
        return False, f"⚠️ **Invalid:** {str(e)}"

def check_anthropic(api_key):
    try:
        client = anthropic.Anthropic(api_key=api_key)
        client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=5,
            messages=[{"role": "user", "content": "test"}]
        )
        return True, "✅ **Success!** Anthropic API Key is valid."
    except Exception as e:
        return False, f"⚠️ **Invalid:** {str(e)}"

def check_groq(api_key):
    try:
        client = groq.Groq(api_key=api_key)
        client.chat.completions.create(
            messages=[{"role": "user", "content": "test"}],
            model="llama3-8b-8192",
        )
        return True, "✅ **Success!** Groq API Key is valid."
    except Exception as e:
        return False, f"⚠️ **Invalid:** {str(e)}"

def check_cohere(api_key):
    try:
        client = cohere.Client(api_key=api_key)
        client.generate(prompt="test", max_tokens=5)
        return True, "✅ **Success!** Cohere API Key is valid."
    except Exception as e:
        return False, f"⚠️ **Invalid:** {str(e)}"

# --- Main App Logic ---
def main():
    with st.sidebar:
        st.header("⚙️ Configuration")
        provider = st.radio(
            "Choose Provider:",
            ("Gemini", "OpenAI", "Anthropic", "Groq", "Cohere")
        )
        st.markdown("---")
        st.markdown("Created with ❤️")

    st.subheader(f"{provider} Validation")
    
    api_key = st.text_input(f"Enter {provider} API Key", type="password", help=f"Paste your {provider} API key here.")

    if st.button("Validate Key 🔍", type="primary"):
        if not api_key:
            st.warning("Please enter an API key first.")
        else:
            with st.spinner(f"Contacting {provider} servers..."):
                if provider == "Gemini":
                    is_valid, message = check_gemini(api_key)
                elif provider == "OpenAI":
                    is_valid, message = check_openai(api_key)
                elif provider == "Anthropic":
                    is_valid, message = check_anthropic(api_key)
                elif provider == "Groq":
                    is_valid, message = check_groq(api_key)
                elif provider == "Cohere":
                    is_valid, message = check_cohere(api_key)
                
                if is_valid:
                    st.success(message)
                    st.balloons()
                else:
                    st.error(message)

if __name__ == "__main__":
    main()