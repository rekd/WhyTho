import sys
from dotenv import load_dotenv
import os
import json
from google import genai
from google.genai import types
from rich.console import Console
from rich.panel import Panel
import subprocess

console = Console()

MODEL = "gemini-3.5-flash-lite"  #set the model to use for generating completions
TEMPERATURE = 0.3  #set the temperature for the model's output

PROMPT = """You are a terminal error explainer. Reply in English only.
Respond with raw JSON only. Do not include markdown, code blocks, backticks, or any text outside the JSON object.

Use these exact keys:
- "explanation": One sentence explaining what broke.
- "command": An exact, runnable terminal command (like "pip install requests"), or null. Never put English sentences or instructions here. If code must be edited, this MUST be null. RETURN NULL if no command is needed. OR GIVE A COMMAND THAT FIXES THE ISSUE. DO NOT GIVE INSTRUCTIONS OR EXPLANATIONS IN THIS FIELD.
- "reason": One sentence explaining why the fix works or what to change in the code.

Example when a command fixes it:
{"explanation": "The requests package is not installed.", "command": "pip install requests", "reason": "Installs the missing package into your Python environment."}

Example when code must be edited:
{"explanation": "You tried to add an integer and a string together.", "command": null, "reason": "Convert the integer with str() or make both values the same type in your code."}"""

def main():
    #check if an error message is provided as a command-line argument
    if len(sys.argv) < 2:
        console.print("[red]Please provide an error message.[/red]")
        sys.exit(1)     #exit 1 means failed execution, 0 means success


    if sys.argv[1] in ("run", "-r"):
        if len(sys.argv) < 3:
            console.print("[red]Usage: python main.py run <command>[/red]")
            sys.exit(1)
        #run the subprocess script
        cmd = sys.argv[2:]
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
            )
        except (FileNotFoundError, OSError) as e:
            console.print(f"[red]Could not run command: {cmd} as {e}[/red]")
            sys.exit(1)



        # print("Exit code:", result.returncode)
        if result.stdout:
            print(result.stdout, end="")    #print the output from the subprocess

        if result.stderr:
            print(result.stderr, end="")    #print the error output from the subprocess
        # error = result.stderr.strip()  #get the error message from the subprocess

        error = (
        result.stderr.strip()
        or result.stdout.strip()
        or f"Command failed with exit code {result.returncode}"
        )
        error = error[-2000:]       #truncate the error message to the last 2000 characters to avoid overwhelming the model with too much text

        if result.returncode == 0:
            sys.exit(0)  #exit with success if the command ran successfully


    else:
        #concatenate all command-line arguments into a single error message
        error = " ".join(sys.argv[1:]).strip()


    if not error:
        console.print("[red]Please provide an error message.[/red]")
        sys.exit(1)

    # print(f"Received error: {error}")


    load_dotenv()  #load GEMINI API KEY from .env file

    if os.getenv("GEMINI_API_KEY") == None:       #get the GEMINI API KEY from the environment variables
        console.print("[red]GEMINI_API_KEY not found in environment variables. Please set it in the .env file.[/red]")
        sys.exit(1) 

    client = genai.Client()  #initialize the GEMINI client with the API key


    with console.status("[cyan]Analyzing...[/cyan]"):
        try:
            fix = client.models.generate_content(
            model=MODEL,
                contents=f"Please provide a solution for the following error: {error}",
                config=types.GenerateContentConfig(
                    system_instruction=PROMPT,
                    temperature=TEMPERATURE,
                    response_mime_type="application/json",
                    #thinking_config=types.ThinkingConfig(thinking_budget=0),
                ),
        )

            raw_output = fix.text     #get the raw output from the model

            if not raw_output:      #check if the model returned an empty response
                console.print("[red]Model returned an empty response.[/red]")
                sys.exit(1)

        except Exception as e:
            console.print(f"[red]An error occurred: {e}[/red]")
            sys.exit(1)

    try:
        json_output = json.loads(raw_output)     #parse the JSON output from the model

        explanation = json_output.get("explanation")
        command = json_output.get("command")
        reason = json_output.get("reason")
        # print(f"Explanation: {explanation}")
        # if command and str(command).lower() != "null":
        #     print(f"Command: {command}")
        # print(f"Reason: {reason}")

    except json.JSONDecodeError:
        console.print("[red]Failed to parse JSON output from the model.[/red]")
        console.print(f"Raw output: {raw_output}")
        sys.exit(1)

    body = f"[bold red]Received Error[/bold red]\n{error}\n\n"
    body += f"[bold cyan]Explanation[/bold cyan]\n{explanation}\n\n"

    if command and str(command).lower() != "null":
        body += f"[bold green]Command[/bold green]\n{command}\n\n"

    body += f"[bold yellow]Reason[/bold yellow]\n{reason}"

    console.print(Panel(body, title="whytho", border_style="green", padding=(1, 1)))

    if command and str(command).lower() != "null":
        run_command = input("Do you want to run the suggested command? (y/n): ").strip().lower()
        if run_command == "y":
            try:
                result = subprocess.run(
                    command,
                    shell=True,
                )
                if result.returncode == 0:
                    console.print("[green]Command executed successfully.[/green]")
                else:
                    console.print(f"[red]Command failed with exit code {result.returncode}.[/red]")
                    sys.exit(result.returncode)
            except Exception as e:
                console.print(f"[red]Failed to run the command: {e}[/red]")

if __name__ == "__main__":
    main()
