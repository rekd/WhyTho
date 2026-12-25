import sys
from dotenv import load_dotenv
import os
from groq import Groq

load_dotenv()  #load GROQ API KEY from .env file

if os.getenv("GROQ_API_KEY") == None:       #get the GROQ API KEY from the environment variables
    print("GROQ_API_KEY not found in environment variables. Please set it in the .env file.")
    sys.exit(1) 

client = Groq(api_key=os.getenv("GROQ_API_KEY"))  #initialize the GROQ client with the API key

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

try:
    fix = client.chat.completions.create(
        messages=[
            {"role": "system", "content": "You are a helpful assistant that provides solutions to programming errors. You will be given an error message, and you should provide a solution to fix the error. You will reply only in English, Explain What Broke in a Sentence Give one command that fixes it, or say that the code needs editing if no command would help.No numbered lists, and no follow-up questions."},
            {"role": "user", "content": f"Please provide a solution for the following error: {error}"}
        ],
        model="allam-2-7b",
        temperature=0.2
)
    print(f"Suggested fix: {fix.choices[0].message.content}")


except Exception as e:
    print(f"An error occurred: {e}")
    sys.exit(1)

