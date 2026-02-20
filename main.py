import os
from dotenv import load_dotenv
from google import genai
import argparse

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

# If the environment variable wasn't found – i.e., if api_key is None – raise a RuntimeError with a helpful message.
if api_key is None:
    raise RuntimeError("GEMINI_API_KEY environment variable not set.")

client = genai.Client(api_key=api_key)

# test the client by making a simple request to the Gemini API
def chat_with_gemini(question): 
    response = client.models.generate_content(
    model="gemini-2.5-flash-lite", contents=question
)   
    if response.text is None:
        print("No text response received.")
        return None
    
    return response

def usage_print(response):
    if response.usage_metadata is None:
        print("No usage metadata available.")
        return
    print("\nUSAGE:")
    print("Prompt token count:", response.usage_metadata.prompt_token_count)
    print("Candidates token count:", response.usage_metadata.candidates_token_count)
    print("-------------")


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()

    question = args.user_prompt
    response = chat_with_gemini(question)

    print("\nRESPONSE:\n")
    print(response.text)
    usage_print(response)

if __name__ == "__main__":
    main()


