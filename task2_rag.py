import os
import requests
import sys

# Load API key from environment variable for security
API_KEY = os.getenv("OPENROUTER_API_KEY")

def main():
    if not API_KEY:
        print("Error: OPENROUTER_API_KEY environment variable not set.")
        sys.exit(1)
        
    print("RAG System initialized. Connecting to OpenRouter...")
    print("Using API Key: sk-or-v1...{}".format(API_KEY[-4:]))
    
    # Example: Test the API connection
    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            json={
                "model": "openai/gpt-3.5-turbo",
                "messages": [
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": "Hello, this is a test of the RAG system."}
                ],
                "max_tokens": 50
            },
            headers={"Authorization": f"Bearer {API_KEY}"}
        )
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
        print("API Response:", response.json()['choices'][0]['message']['content'])
    except requests.exceptions.RequestException as e:
        print(f"Error connecting to API: {e}")
        if e.response:
            print(f"API Error Details: {e.response.text}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()