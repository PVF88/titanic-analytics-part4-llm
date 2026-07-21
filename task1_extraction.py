import json
import os
import sys
import requests
from pydantic import ValidationError
from schema import TicketExtraction, validate_and_normalize

# 1.  Load API key from environment variable for security
API_KEY = os.getenv("OPENROUTER_API_KEY")


def main():
    """Main execution block for the extraction pipeline."""
    if not API_KEY:
        print("Error: OPENROUTER_API_KEY environment variable not set.", file=sys.stderr)
        sys.exit(1)


# 2. Define 15 Sample Records
SUPPORT_RECORDS = [
    {
        "id": "TCK-101",
        "text": "I was double charged on my invoice #9928 yesterday. Please refund $49 immediately!",
    },
    {
        "id": "TCK-102",
        "text": "The app crashes every time I tap on the Export to PDF button on iOS 18.",
    },
    {
        "id": "TCK-103",
        "text": "Can you add a dark mode toggle to the web portal desktop layout?",
    },
    {
        "id": "TCK-104",
        "text": "Locked out of my admin account. Reset password email is not arriving in my inbox or spam.",
    },
    {
        "id": "TCK-105",
        "text": "Your software is amazing! I just wanted to send a thank you note to the dev team.",
    },
    {
        "id": "TCK-106",
        "text": "System latency is terrible today. Loading customer records takes 25 seconds per page.",
    },
    {
        "id": "TCK-107",
        "text": "Need to update our corporate tax ID on file before the quarter ends.",
    },
    {
        "id": "TCK-108",
        "text": "URGENT: Database sync failed and lost today's transactional logs for branch #4.",
    },
    {
        "id": "TCK-109",
        "text": "How do I invite team members to our shared workspace seat allotment?",
    },
    {
        "id": "TCK-110",
        "text": "Received a suspicious phishing email claiming to be from your billing domain.",
    },
    {
        "id": "TCK-111",
        "text": "The API rate limit threshold of 100 req/min is too low for our enterprise integration.",
    },
    {
        "id": "TCK-112",
        "text": "Where can I download tax compliance invoices from 2024?",
    },
    {
        "id": "TCK-113",
        "text": "Buttons in the dashboard UI overlap when using 125% DPI scale settings.",
    },
    {
        "id": "TCK-114",
        "text": "Our subscription auto-renewed but we requested a cancellation 2 weeks ago.",
    },
    {
        "id": "TCK-115",
        "text": "Requesting SSO / SAML integration documentation for Okta deployment.",
    },
]

# 3. Extraction Function using Gemini
SYSTEM_PROMPT = """
You are an expert customer operations AI. Your task is to analyze support ticket texts and extract structured metrics following the exact requested JSON schema.
Ensure urgency is one of: ['Low', 'Medium', 'High', 'Critical'].
Ensure category is one of: ['Billing', 'Technical', 'Account', 'Feature Request', 'General'].
"""


def process_record(record: dict) -> dict:
    """Processes a single support record using the OpenRouter API for extraction."""
    user_prompt = f"Ticket ID: {record['id']}\nText: {record['text']}"

    try:
        response = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "openai/gpt-3.5-turbo",
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
                "response_format": {"type": "json_object"},
            },
            timeout=30
        )
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
        return response.json()['choices'][0]['message']['content']
    except requests.exceptions.RequestException as e:
        print(f"API Error processing record {record['id']}: {e}", file=sys.stderr)
        if e.response:
            print(f"API Error Details: {e.response.text}", file=sys.stderr)
        raise  # Re-raise the exception to stop the script on API failure


    # 4. Pipeline Execution
    validated_results = []
    print("=== STARTING BATCH EXTRACTION ===")

    for rec in SUPPORT_RECORDS:
        raw_extraction_str = process_record(rec)
        raw_extraction = json.loads(raw_extraction_str)
        validated_obj = validate_and_normalize(raw_extraction)
        validated_results.append(validated_obj.model_dump())
        print(f"✓ Validated {rec['id']}: Category='{validated_obj.category.value}' | Urgency='{validated_obj.urgency.value}'")

    # Save Validated Output to File
    with open("extracted_results.json", "w", encoding="utf-8") as f:
        json.dump(validated_results, f, indent=2)

    print("\nAll 15 records extracted and validated. Saved to 'extracted_results.json'.")

    # 5. HARDCODED MALFORMED FIXTURE DEMONSTRATION
    print("\n=== HARDCODED MALFORMED FIXTURE TEST ===")
    malformed_fixture = {
        "ticket_id": "TCK-ERR-99",
        "category": "billing",  # Incorrect lowercase casing (Schema requires 'Billing')
        "urgency": "SUPER_HIGH",  # Invalid enum value not in allowed set
        "sentiment": "Angry",
        "summary": "Malformed test payload",
        "action_item": "Escalate to admin",
    }

    print("Raw Fixture Input:", json.dumps(malformed_fixture))

    try:
        print("Attempting validation...")
        validated_obj = validate_and_normalize(malformed_fixture)
        print("Successfully normalized:", validated_obj)
    except ValidationError as e:
        print("✓ VALIDATION FAILURE DETECTED AND CAUGHT SUCCESSFULLY!")
        print("Error Details:")
        print(e)


if __name__ == "__main__":
    main()