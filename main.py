import sys

if len(sys.argv) < 2:
    print("Please provide an error message.")
    sys.exit(1)

error = sys.argv[1] if len(sys.argv) > 1 else "No error provided"


print(f"Received error: {error}")