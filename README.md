# LangChain and LangGraph with Ollama

Two small Python demos use Qwen2.5-Coder 7B through Ollama on your computer. Neither demo needs an OpenAI API key.

| Demo | What to look for |
| --- | --- |
| [LangChain code review](langchain-demo/langchain_demo.py) | One chain reviews a Python function. The next uses the original code and the review to suggest a fix. |
| [LangGraph quiz](langgraph-demo/langgraph_demo.py) | A graph tracks your answer and attempt count. A wrong answer leads to a hint and another try, up to three attempts. |

## Setup

Use Python 3.12 and [install Ollama](https://ollama.com/download). Start the Ollama app or run `ollama serve` in a separate terminal. Download the model once.

```sh
ollama pull qwen2.5-coder:7b
```

From the repository root, create one virtual environment for both demos. On macOS or Linux, run

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install "langchain>=1,<2" "langchain-ollama>=1,<2" "langgraph>=1,<2"
```

## Run the demos

### Review and fix Python code

```sh
python langchain-demo/langchain_demo.py
```

The script prints a review and a proposed fix for `first_even`. Check the suggestion with `first_even([1, 4])`. It should return `4` even though the first number is odd.

### Take the quiz

```sh
python langgraph-demo/langgraph_demo.py
```

Read the snippet, type the number you expect Python to print, and press Enter. The graph stops when you answer correctly or use all three attempts.
