# Explanation — Multi-Modal Prompt Refinement System

## 1. Problem Understanding
The goal of this project is to normalize diverse inputs (text, images, documents) into a consistent, structured prompt format suitable for AI processing. The system must handle missing information, validate inputs, and provide transparency in outputs.

## 2. Design Choices
- **JSON output:** Easy to read, validate, and extend.
- **Pipeline architecture:** Input Handler → Extractor → Refiner → Validator → Output
- **Template fields:** 
  - meta: tracking and confidence
  - product_intent: main purpose
  - functional_requirements: features
  - technical_constraints: limits
  - expected_outputs: deliverables
  - assumptions: user-clarified guesses
  - missing_information: transparency

## 3. Extraction Strategy
- **Text:** keyword heuristics (e.g., “track” → tracking feature)
- **Images:** future extension using vision models or human tags
- **Documents (PDF/Word):** future extension using parsers

## 4. Handling Missing Info
- Assumptions are documented under `assumptions`.
- Any unknown critical info is listed in `missing_information`.

## 5. Validation & Rejection
- If `product_intent` is empty → flagged in missing_information.
- Irrelevant inputs can trigger warnings in meta.warnings.

## 6. Alternative Approaches
- End-to-end LLM vs modular pipeline
- Modular pipeline chosen for clarity, maintainability, and validation

## 7. AI vs My Work
- **AI assisted:** Syntax suggestions, brainstorming keywords.
- **My work:** Architecture design, pipeline structure, template design, prioritization logic, validation strategy, full implementation.

