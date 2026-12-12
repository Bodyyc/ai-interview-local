# AI Job Interview — Website version

## Question 1

What is a large language model, and why can it produce incorrect answers?

**Candidate:**

a large language model is an AI model trained on vast amounts of text to understand and genereate language by predicting the next token. It produces incorrect answers because it learns statistical patterns instead of verifying facts

## Question 2

How would you design a process to check AI-extracted revenue figures before using them in an accounting report?

**Candidate:**

I would compare ai-extracted revenue figures against the original financial statements. Discrepancies should be flagged so that human review can take place

## AI feedback

### Overall Assessment
The candidate demonstrates a solid foundational understanding of LLM mechanics and practical risk management in a business context. The answers are concise, accurate, and align well with the provided study guide. The candidate correctly identifies the probabilistic nature of LLMs and the necessity of human-in-the-loop oversight for high-stakes financial data.

---

### Feedback on Answers

**Question 1: What is a large language model, and why can it produce incorrect answers?**
*   **Assessment:** Accurate.
*   **Reasoning:** The candidate correctly identifies the core mechanism (next-token prediction) and the fundamental reason for inaccuracies (statistical pattern matching vs. factual verification). This aligns with sources 01 and 03.

**Question 2: How would you design a process to check AI-extracted revenue figures before using them in an accounting report?**
*   **Assessment:** Accurate.
*   **Reasoning:** The candidate proposes a sound "grounding" and verification workflow. By comparing extracted data against the source document and flagging discrepancies for human review, the candidate correctly prioritizes oversight and verification over blind trust in the model (aligning with sources 02, 16, and 23).

---

### Strengths
*   **Conceptual Clarity:** Understands that LLMs are predictive engines, not knowledge bases.
*   **Risk Awareness:** Recognizes that AI output requires validation, particularly in accounting where precision is mandatory.
*   **Conciseness:** Provides direct, actionable answers without unnecessary filler.

### Knowledge Gaps
*   **Systemic Context:** While the candidate understands the need for human review, they did not mention the use of automated validation (e.g., cross-checking extracted figures against a deterministic formula or a secondary extraction pass) to reduce the burden on human reviewers.
*   **Technical Depth:** The candidate did not touch upon the importance of "source attribution" or "citations" (RAG), which would be critical for auditing why a specific figure was extracted.

---

### Topics to Review
1.  **RAG (Retrieval-Augmented Generation):** Review how to provide the model with specific source documents to improve accuracy and enable verifiable citations (Source 11).
2.  **Deterministic vs. Probabilistic Workflows:** Explore how to combine AI extraction with deterministic rules (e.g., verifying that the sum of line items equals the total) to automate more of the verification process (Source 08).
3.  **Evaluation Frameworks:** Study how to define a "ground truth" and use rubrics to evaluate AI performance beyond simple human spot-checking (Source 23).
