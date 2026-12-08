# 🔬 LLM Evaluation & Structured Output Validation

A practical AI research and engineering repository focused on evaluating Large Language Model (LLM) reliability, constraint adherence, and strict schema validation in multi-step agentic workflows.

## 📂 Repository Contents

* **[`LLM-evaluation-showcase.md`](./LLM-evaluation-showcase.md):** End-to-end research methodology, prompt constraint taxonomy, scoring rubrics, and failure mode analysis for multi-agent LLM systems.
* **[`validate_llm_response.py`](./validate_llm_response.py):** Production-ready Python script integrating **OpenRouter** with **Pydantic** (`extra="forbid"`) to enforce strict JSON schema validation and handle malformed responses.

---

## 🚀 Quick Start (`validate_llm_response.py`)

1. **Install dependencies:**
   ```bash
   pip install openai pydantic
   ```

2. **Set your environment variables:**
   ```bash
   export OPENROUTER_API_KEY="your_api_key_here"
   export OPENROUTER_MODEL="openai/gpt-4o-mini"
   ```

3. **Run the validator:**
   ```bash
   python validate_llm_response.py
   ```
