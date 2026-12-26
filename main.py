import sys
from dotenv import load_dotenv
import os
from groq import Groq
import json

MODEL = "allam-2-7b"  #set the model to use for generating completions


PROMPT = """You are a terminal error explainer. Reply in English only.
Respond with raw JSON only. Do not include markdown, code blocks, backticks, or any text outside the JSON object.

Use these exact keys:
- "explanation": One sentence explaining what broke.
- "command": One terminal command to fix it, or null if no command can fix it (such as when source code must be edited).
- "reason": One sentence explaining why the fix works or what to change in the code.

Example when a command fixes it:
{"explanation": "The requests package is not installed.", "command": "pip install requests", "reason": "Installs the missing package into your Python environment."}

Example when code must be edited:
{"explanation": "You tried to add an integer and a string together.", "command": null, "reason": "Convert the integer with str() or make both values the same type in your code."}"""


#check if an error message is provided as a command-line argument
if len(sys.argv) < 2:
    print("Please provide an error message.")
    sys.exit(1)     #exit 1 means failed execution, 0 means success

#concatenate all command-line arguments into a single error message
error = " ".join(sys.argv[1:]).strip()


if not error:
    print("Please provide an error message.")
    sys.exit(1)

print(f"Received error: {error}")


load_dotenv()  #load GROQ API KEY from .env file

if os.getenv("GROQ_API_KEY") == None:       #get the GROQ API KEY from the environment variables
    print("GROQ_API_KEY not found in environment variables. Please set it in the .env file.")
    sys.exit(1) 

client = Groq(api_key=os.getenv("GROQ_API_KEY"))  #initialize the GROQ client with the API key



try:
    fix = client.chat.completions.create(
        messages=[
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": f"Please provide a solution for the following error: {error}"}
        ],
        model=MODEL,
        temperature=0.2
)

    raw_output = fix.choices[0].message.content     #get the raw output from the model

except Exception as e:
    print(f"An error occurred: {e}")
    sys.exit(1)

try:
    json_output = json.loads(raw_output)     #parse the JSON output from the model

    print(f"Explanation: {json_output['explanation']}")
    print(f"Command: {json_output['command']}")
    print(f"Reason: {json_output['reason']}")
    
except json.JSONDecodeError:
    print("Failed to parse JSON output from the model.")
    print(f"Raw output: {raw_output}")
    sys.exit(1)
