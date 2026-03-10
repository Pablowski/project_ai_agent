import os
from dotenv import load_dotenv
from google import genai 
import argparse
from google.genai import types 

def main():
    #Load API_key
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Environment variable not found")  
    
    #establish ai client
    client = genai.Client(api_key=api_key)

    #User Input
    parser = argparse.ArgumentParser(description ="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    # message history
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    #Generate response
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
    )

    if response.usage_metadata is None:
        raise RuntimeError("API request failed: no usage metadata in response")
    
    #print response
    if args.verbose is True:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    
    print("response:")
    print(response.text)

if __name__ == "__main__":
    main()