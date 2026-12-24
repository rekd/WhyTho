import sys
from dotenv import load_dotenv
import os
from groq import GroqClient

load_dotenv()  #load GROQ API KEY from .env file

if os.getenv("GROQ_API_KEY") == None:       #get the GROQ API KEY from the environment variables
    print("GROQ_API_KEY not found in environment variables. Please set it in the .env file.")

client = GroqClient(api_key=os.getenv("GROQ_API_KEY"))  #initialize the GROQ client with the API key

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