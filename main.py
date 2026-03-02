import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
import config
from schemas import available_functions

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
system_prompt = config.system_prompt
ai_model = config.ai_model

# If the environment variable wasn't found – i.e., if api_key is None – raise a RuntimeError with a helpful message.
if api_key is None:
    raise RuntimeError("GEMINI_API_KEY environment variable not set.")

client = genai.Client(api_key=api_key)

# test the client by making a simple request to the Gemini API
def chat_with_gemini(chat_messages): 
    response = client.models.generate_content(
    model=ai_model, 
    contents=chat_messages,
    config=types.GenerateContentConfig(system_instruction=system_prompt,tools=[available_functions]),
)   
    return response

def usage_print(response):
    if response.usage_metadata is None:
        print("No usage metadata available.")
        return
    print("\nUSAGE:")
    print("Prompt token count:", response.usage_metadata.prompt_token_count)
    print("Candidates token count:", response.usage_metadata.candidates_token_count)
    print("---------"*10)


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()
    messages = [
    types.Content(
        role="user",
        parts=[types.Part(text=args.user_prompt)]
    )
]
    response = chat_with_gemini(messages)


    print("---------"*10)

    if response.function_calls:
        for function_call in response.function_calls:
            print(
            f"Calling function: {function_call.name}({function_call.args})"
            )
    else:
        print(response.text)
        print("---------"*10)


    if args.verbose:
        usage_print(response)

if __name__ == "__main__":
    main()


