# Explanation — Multi-Modal Prompt Refinement System

## 1. Problem Understanding
The goal of this project is to normalize diverse inputs (text, images, documents) into a consistent structured prompt format for downstream AI processing.

## 2. Design Choices
- **JSON output:** Easy to read, validate, and extend.
- **Modular pipeline:** Separates input handling, extraction, refinement, and validation for clarity.
- **Optional vs required fields:** `product_intent` and `functional_requirements` are core; `technical_constraints`, `expected_outputs`, `assumptions`, `missing_information` are optional or conditional.

## 3. Extraction Strategy
- **Text:** Keyword-based heuristics to extract intent and requirements.
- **Images / PDFs / Docs:** Placeholder for future extension; currently tracked as input type.

## 4. Handling Missing Info
- Missing critical information is flagged in `missing_information` field.
- Assumptions made are documented in `assumptions` field.

## 5. Validation & Rejection
- If `product_intent` is unknown, it is flagged as missing.
- Warnings track potential ambiguities.

## 6. Alternative Approaches Considered
- End-to-end LLM for prompt refinement (less control, more expensive)
- Current modular pipeline chosen for clarity, validation, and easy debugging.

## 7. AI vs My Work
- **AI-assisted:** Syntax guidance, brainstorming JSON schema ideas.
- **My work:** Architecture, extraction logic, validation, template design, field prioritization, pipeline structure.

## 8. Sample Inputs & Outputs
(See examples folder for detailed inputs and outputs.)
