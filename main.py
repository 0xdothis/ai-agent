import os
import argparse
import json
import sys


from dotenv import load_dotenv
from openai import OpenAI

from generate_content import generate_content
from prompts import system_prompt
from call_function import call_function, available_functions


def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if api_key is None:
        raise Exception("Please set a value for the OPENROUTER_API_KEY")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt}
    ]

    for _ in range(20):
        response = generate_content(client, messages)

        if response.usage is None:
            raise RuntimeError("Request to the model failed!")

        message = response.choices[0].message
        messages.append(message)

        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, args.verbose)
                messages.append(result_message)

                if 'content' not in result_message:
                    raise Exception("Error 'content' not in tool")

                if args.verbose:
                    print(f"-> {result_message['content']}")
        else:
            print(f"Final response:\n {message.content}")
            return

    print("Error: Something went wrong")
    sys.exit(1)



if __name__ == "__main__":
    main()
