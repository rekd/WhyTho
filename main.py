import sys

if len(sys.argv) < 2:
    print("Please provide an error message.")
    sys.exit(1)

error = " ".join(sys.argv[1:]).strip()


print(f"Received error: {error}")