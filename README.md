# Enhanced Q&A Chatbot with Ollama and Streamlit

A sleek, local large language model (LLM) playground built using **Streamlit** and **LangChain**. This interactive application allows users to query open-source LLMs dynamically served via **Ollama**, control text generation hyperparameters (temperature, token limits), and monitor metrics natively with **LangSmith**.

---

## 🚀 Features

- **Multi-Model Selection:** Switch seamlessly between `llama3.2`, `gemma2`, and `mistral` directly from the user interface.
- **Dynamic Hyperparameters:** Fine-tune the creativity (`temperature`) and execution window (`max_tokens`) using sidebar sliders.
- **Production Monitoring:** Integrated execution tracing with LangSmith to debug and benchmark prompts and chains.
- **Clean Execution Architecture:** Uses LangChain Expression Language (LCEL) pipelines (`prompt | llm`) for reliable, declarative text processing.

---

## 🛠️ Tech Stack & Architecture

- **Frontend Interface:** [Streamlit](https://streamlit.io/)
- **LLM Orchestration:** [LangChain Core & Community](https://github.com/langchain-ai/langchain)
- **Local Engine:** [Ollama](https://ollama.com/)
- **Observability:** [LangSmith](https://smith.langchain.com/)

---

## 📋 Prerequisites

Before setting up the project, make sure you have the following installed:

1. **Python 3.9+**
2. **Ollama:** Download and install from [ollama.com](https://ollama.com/)
3. Pull the required models via your terminal:
   ```bash
   ollama pull llama3.2
   ollama pull gemma2
   ollama pull mistral
   ```

---

## 🔧 Installation & Setup

### 1. Clone or Download the Project

Create a local directory containing your application files:

- `app.py` (main Streamlit script)
- `requirements.txt`
- `.env` (to be created below)

### 2. Establish a Virtual Environment

```bash
# Create environment
python -m venv venv

# Activate environment
# On macOS/Linux:
source venv/bin/activate
# On Windows (Command Prompt):
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configuration (`.env`)

Create a file named `.env` in the root directory and add your API credentials:

```env
LANGCHAIN_API_KEY="your-langsmith-api-key-here"
```

---

## 💻 Running the Application

1. Ensure your local Ollama application is running in the background.
2. Start the Streamlit server:
   ```bash
   streamlit run app.py
   ```
3. Access the app at `http://localhost:8501` in your browser.

---

## ⚙️ Configuration Notes

- **LangSmith Tracing:** The code automatically enables tracing under the project profile named `"Simple Q&A ChatBot with Ollama"`. Ensure your `LANGCHAIN_API_KEY` is active to receive analytics.
- **Model Parameters:** The `temperature` and `max_tokens` sliders are bound UI widgets. To fully apply these parameters to your Ollama engine instance inside `generate_response()`, pass them as explicit model kwargs if supported:
  ```python
  llm = Ollama(model=llm, temperature=temperature, num_predict=max_tokens)
  ```

---

## 📜 License

This project is open-source and available under the MIT License.
