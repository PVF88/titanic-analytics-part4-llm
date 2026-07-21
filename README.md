# OpenRouter API Examples: Extraction and RAG

This project contains Python scripts demonstrating two common use cases for Large Language Models (LLMs) via APIs:

1.  **Structured Data Extraction (`task1_extraction.py`)**: Uses the Google Gemini API to analyze text and extract data into a structured JSON format, validated against a Pydantic schema.
2.  **API Connection Test (`task2_rag.py`)**: A basic script that demonstrates how to connect to the OpenRouter API, serving as a simple test or placeholder for a more complex system like Retrieval-Augmented Generation (RAG).

---

## 1. Structured Data Extraction

This task demonstrates how to use a model via the OpenRouter API (specifically `openai/gpt-3.5-turbo` with JSON mode) to extract structured information from a list of customer support tickets.

### Key Files


*   `task1_extraction.py`: The main script that iterates through support tickets, calls the OpenRouter API for each, and validates the JSON response.
*   `schema.py`: Defines the Pydantic models (`TicketExtraction`) and enums used to enforce the structure and data types of the extracted data. It includes a normalization layer to handle minor inconsistencies like casing.

### Features

*   **Batch Processing**: Processes a list of 15 sample support records.

*   **JSON Mode**: Instructs the model via the OpenRouter API to return a response that strictly adheres to a JSON object format.
*   **Schema Validation**: Uses Pydantic to validate the incoming data from the API, ensuring it matches the `TicketExtraction` model.
*   **Normalization**: Includes a fallback mechanism in `validate_and_normalize` to correct common casing issues before re-validating.
*   **Error Handling**: Demonstrates how `Pydantic.ValidationError` is caught when malformed data is processed.

### How to Run

1.  **Install dependencies:**
    ```sh
    pip install -r requirements.txt
    ```

2.  **Set your API Key:**
    The script requires the `OPENROUTER_API_KEY` environment variable.
    ```sh
    # On Windows
    set OPENROUTER_API_KEY="YOUR_OPENROUTER_KEY"

    # On macOS/Linux
    export OPENROUTER_API_KEY="YOUR_OPENROUTER_KEY"
    ```

3.  **Execute the script:**
    ```sh
    python task1_extraction.py
    ```
    The script will print the validation status for each record and save the final, validated data to **`extracted_results.json`**.

---

## 2. API Connection Test

This script is a basic starting point that demonstrates how to make a test call to a model on the OpenRouter API. It confirms that your API key and connection are working correctly.

### How to Run

1.  **Install dependencies:**
    ```sh
    pip install -r requirements.txt
    ```

2.  **Execute the script:**
    This script also uses the `OPENROUTER_API_KEY` environment variable.
    ```sh
    # On Windows
    set OPENROUTER_API_KEY="YOUR_OPENROUTER_KEY"

    # On macOS/Linux
    export OPENROUTER_API_KEY="YOUR_OPENROUTER_KEY"

    python task2_rag.py
    ```