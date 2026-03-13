import os
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function

from dotenv import load_dotenv
from google import genai
from google.genai import types

from functions.get_files_info import get_files_info

def LoadEnv():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY not found in environment variables.")      
    return api_key

def GetPrompt():
    # Verbose flag: show more info during execution, like token counts
    verbose = 0
    parser = argparse.ArgumentParser(description="Generate content using Gemini API.")
    parser.add_argument("prompt", type=str, help="The prompt to send to the model.")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output.")
    args = parser.parse_args()
    if args.verbose:
        print("Verbose mode enabled.")
        verbose = 1
    return args.prompt, verbose

def CallModel(api_key, input_prompt, verbose, max_iterations = 20):
    client = genai.Client(api_key=api_key)
    messages = [types.Content(
        role="user",
        parts=[types.Part(text=input_prompt)],
    )]

    for iteration in range(max_iterations):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions], system_instruction=system_prompt
                ),
            )
            if verbose: 
                print (f"Input prompt: {input_prompt}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    
            # Add model response to conversation
            for candidate in response.candidates:
                messages.append(types.Content)

            # Check if we have a final text response
            if response.text:
                print ("Final response:")
                print (response.text)
                break

            # Handle function calls
            if response.function_calls:
                function_responses = []
                for function_call in response.function_calls:
                    result = call_function(function_call, verbose)
                    if (
                        not result.parts
                        or not result.parts[0].function_response
                        or not result.parts[0].function_response.response
                    ):
                        raise RuntimeError(f"Empty function response for {function_call.name}")
                    if verbose:
                        print(f"-> {result.parts[0].function_response.response}")
                    function_responses.append(result.parts[0])
                if function_responses:
                    messages.append(types.Content(
                        role="user",
                        parts=function_responses,
                    ))
                else:
                    raise RuntimeError("No valid function responses generated.")
        except Exception as e:
            print(f"Error occurred while generating content: {e}")
            break
    else:
        print(f"Reached maximum iterations ({max_iterations}) without a final response.")

def main():
    api_key = LoadEnv()
    # get other parameters from config.yaml if needed
    # with open("config.yaml", 'r') as config_file:
    #    config = yaml.safe_load(config_file)
    # max_file_size = config['parameters']['max_file_size']
    # print(f"File size limit set to: {max_file_size} bytes")
    
    input_prompt, verbose = GetPrompt()
    print(f"Input Prompt: {input_prompt}")

    # ret_value = get_files_info("calculator", ".")
    # print(ret_value)

    CallModel(api_key, input_prompt, verbose)
    print ("Program ran successfully.")

if __name__ == "__main__":
    main()

