# 🔬 LLM Evaluation & Multi-Agent Behavior Benchmark

An end-to-end research framework designed to systematically evaluate Large Language Model (LLM) reasoning reliability, prompt constraint adherence, and tool-calling accuracy across multi-step agentic workflows.

---

## 🎯 Research Objective

Modern LLM agents frequently degrade when exposed to nested constraints, conflicting instructions, or multi-turn tool dependencies. This project introduces a structured evaluation suite and taxonomy to measure failure modes, hallucination rates, and instruction-following precision before production deployment.

---

## 🧪 Methodology & Framework Architecture

1. **Prompt Constraint Taxonomy:** Categorized evaluation test cases across adversarial edge cases, strict schema adherence, multi-hop reasoning, and negative constraints.
2. **Automated Evaluation Pipeline:** Built a Python harness to execute standardized prompt suites across multiple foundation models and capture deterministic telemetry (latency, token efficiency, format compliance).
3. **Rubric-Based Scoring Engine:** Combined rule-based programmatic checks (JSON/schema validation, regex assertions) with calibrated LLM-as-a-Judge grading rubrics to score reasoning depth and factual grounding.
4. **Failure Mode Analysis:** Tracked breakdown patterns in tool-calling loops, context window drift, and constraint dropping across conversation turns.

---

## 📊 Key Findings & Observations

* **Constraint Decay:** Models maintained >92% adherence on single-turn formatting rules, dropping noticeably when 4+ simultaneous negative constraints were introduced in multi-turn agent loops.
* **Tool-Calling Precision:** Explicit schema definitions paired with intermediate verification steps reduced malformed tool arguments and premature task termination.
* **Rubric Calibration:** Decomposing broad quality metrics into atomic binary criteria significantly improved inter-rater consistency during model comparisons.

---

## 🛠 Tech Stack

* **Languages:** `Python`, `JSON`, `Markdown`
* **AI & Evaluation:** `OpenRouter API`, `Prompt Taxonomies`, `LLM-as-a-Judge Rubrics`, `Multi-Agent Workflows`, `MCP (Model Context Protocol)`
* **Environment:** `VS Code`, `Cursor`, `Git / GitHub`

---

## 🚀 Future Work

* Expanding benchmark coverage for long-horizon autonomous planning and recovery from API/tool execution errors.
* Integrating automated regression alerts for prompt and model version upgrades.
