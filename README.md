# 🕵️ API Key Checker

A simple and secure Streamlit application to validate your API keys for various LLM providers.

## Supported Providers

- **Google Gemini**
- **OpenAI**
- **Anthropic (Claude)**
- **Groq**
- **Cohere**

## Features

- 🔒 **Secure**: API keys are used only for validation and are not stored.
- ⚡ **Fast**: Quick validation against provider APIs.
- 🎨 **Modern UI**: Clean interface with sidebar navigation.

## Installation

1.  **Clone the repository** (if applicable) or download the files.

2.  **Install dependencies**:
    Make sure you have Python installed. It is recommended to use a virtual environment.

    Using `pip`:
    ```bash
    pip install -r requirements.txt
    ```

    Using `uv` (faster):
    ```bash
    uv pip install -r requirements.txt
    ```
 
 
## Screenshot

   ![](https://github.com/vinay-ghate/mediaAssets/blob/master/images/projectSnaps/LLMApiKeyChecker.png)

## Usage

1.  **Run the application**:
    ```bash
    streamlit run main.py
    ```

2.  **Validate Keys**:
    - Open the link provided in the terminal (usually `http://localhost:8501`).
    - Select a provider from the sidebar.
    - Paste your API key.
    - Click **Validate Key 🔍**.

## Troubleshooting

- **ModuleNotFoundError**: If you see an error about missing modules (e.g., `anthropic`, `groq`), ensure you have installed all dependencies:
  ```bash
  pip install -r requirements.txt
  ```
