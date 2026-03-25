import subprocess

# Command to shut down the system immediately
# -s for shutdown, -t 0 for 0 seconds delay, -f for force
shutdown_command = ["shutdown", "/s", "/t", "0", "/f"]

print("Shutting down the computer immediately...")
try:
    subprocess.run(shutdown_command, check=True)
except subprocess.CalledProcessError as e:
    print(f"An error occurred: {e}")
except FileNotFoundError:
    print("The shutdown command was not found. Ensure it is in your system's PATH.")