🧠 AI Data Quality & Governance Auditor

🚀 Overview

An AI-powered system that automatically audits datasets for data quality issues and governance violations, and generates actionable insights using LLMs.

---

🎯 Problem Statement

Organizations struggle with:

* Poor data quality
* Lack of governance enforcement
* Manual audit processes

This project automates the entire audit lifecycle.

---

🧱 Architecture

#🔹 Components

* **Profiling Engine** – Detects missing values, duplicates, anomalies
* **Governance Engine** – Validates rules & policies
* **RAG Layer** – Retrieves governance rules dynamically
* **LLM Layer** – Generates audit reports
* **Agent Workflow** – Multi-agent orchestration

---

⚙️ Tech Stack

* Python (Pandas, NumPy)
* LLM: OpenAI / Local LLM
* Vector DB: ChromaDB
* Orchestration: LangGraph
* UI: Streamlit (optional)

---

🔄 Workflow

1. Upload dataset
2. Profiling engine runs
3. Validation tools execute
4. Governance rules retrieved (RAG)
5. Violations detected
6. AI generates audit report

---

📊 Output

* Data Quality Score
* Issue Summary
* Risk Classification
* Suggested Fixes

---

📁 Project Structure

(Refer to `/src` directory)

---

🧠 AI Concepts Demonstrated

* RAG (Retrieval-Augmented Generation)
* Tool Calling
* Multi-Agent Systems
* Structured Output Generation

---

📌 Example Use Case

Audit a retail dataset to detect:

* Missing sales values
* Invalid profit entries
* Duplicate transactions
* Policy violations

---

🏁 Future Improvements

* Real-time pipeline integration
* Data lineage tracking
* Auto-remediation using agents

---

👨‍💻 Author

Sidhartha Dash