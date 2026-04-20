# Document_QA_Chatbot

PDF document question-answer chatbot powered by GPT and semantic retrieval with LangChain + FAISS.

## Project Structure

```text
Document_QA_Chatbot/
├── app.py
├── utils/
│   ├── pdf_loader.py
│   ├── vector_store.py
│   └── qa_chain.py
├── .env.example
├── requirements.txt
└── README.md
```

## Setup

```bash
cd Document_QA_Chatbot
python -m venv .venv
```

### Windows (PowerShell)

```powershell
.venv\Scripts\Activate.ps1
```

### macOS/Linux

```bash
source .venv/bin/activate
```

## Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt

```

## Environment Variables

```bash
cp .env.example .env
```

Set your API key in `.env`:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

## Run App

```bash
streamlit run app.py
```

Then open the URL shown in terminal (usually `http://localhost:8501`).
