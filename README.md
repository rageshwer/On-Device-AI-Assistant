# On-Device AI Assistant

Ask questions about a PDF on your laptop. The Streamlit app retrieves passages from the document, generates an answer locally and shows the PDF pages it retrieved. Try the included 157-page AICTE curriculum or upload your own text-based PDF.

[GitHub repository](https://github.com/rageshwer/On-Device-AI-Assistant)

## Run the app

You need Git, Python with pip and virtual environment support, and an internet connection for the first setup. The app was tested on Linux with Python 3.14. It runs on a CPU without Ollama or an API key.

### 1. Clone the repository

```bash
git clone https://github.com/rageshwer/On-Device-AI-Assistant.git
cd On-Device-AI-Assistant
```

### 2. Create and activate a virtual environment

**Linux or macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies and launch

Run these commands from the repository root, where `requirements.txt` is located.

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run frontend/app.py
```

Open the local URL shown in the terminal, usually [http://localhost:8501](http://localhost:8501). Keep the terminal running. Press **Ctrl+C** to stop the app.

## Try the sample

1. Select **Use in-built sample** in the sidebar.
2. Wait for **Vector database ready!** while the app indexes the PDF.
3. Ask **How many weeks does the mandatory induction program last?**
4. Check the answer against [PDF page 20](samples/CS%20%28AIDS%29.pdf#page=20). The curriculum specifies **three weeks**.

The page numbers identify retrieved passages. Check them before relying on an answer, especially for tables and calculations.

## First run and offline use

The app downloads about 1.3 GB of model files from Hugging Face into `models/`. The embedding model downloads at startup and the chat model downloads on the first question. Allow extra time for both downloads and PDF indexing.

| Model | Purpose |
| --- | --- |
| [Nomic Embed Text v1.5 F16](https://huggingface.co/nomic-ai/nomic-embed-text-v1.5-GGUF) | Finds relevant passages using local Chroma search |
| [Qwen2.5 1.5B Instruct Q4_K_L](https://huggingface.co/bartowski/Qwen2.5-1.5B-Instruct-GGUF) | Generates answers from the retrieved text |

After the first answer, both models are available locally. To restart offline, activate the same environment and run `python -m streamlit run frontend/app.py` again.

## Assignment results

- **Part B** · [Evaluation results](measure/results.csv) and [graded answers](measure/answers.txt) compare four retrieved passages with one across 25 questions. The app defaults to four.
- **Part C** · [Top 25 universities](data/rankings.csv), [35 candidates and sources](data/universities.csv), and [scoring method](data/README.md).

To repeat the evaluation on Linux, run `python measure/test.py`. Grade each answer with `c` for correct, `h` for hallucination or `m` for another miss. This appends to `measure/answers.txt` and replaces `measure/results.csv` after all 50 answers. The memory measurement uses Linux's `/proc` filesystem.

To regenerate the university rankings, run `python data/score.py`.

## Troubleshooting

- **Cannot import config** — Run the launch command from the repository root using `python -m streamlit`.
- **llama-cpp-python fails to build** — If pip needs to compile it, install CMake and a C++ compiler. On Ubuntu, run `sudo apt install build-essential cmake` and retry the dependency installation.
- **Model download fails** — Check your connection and free disk space. If a download was interrupted, remove only the incomplete GGUF file from `models/` and restart.
