import subprocess
import shlex


def run_safe_command(user_input: str) -> str:
    """Execute a restricted echo command safely without invoking a shell."""
    sanitized = user_input.strip()
    result = subprocess.run([
        "echo",
        sanitized,
    ], capture_output=True, text=True, check=True, shell=False)
    return result.stdout


if __name__ == "__main__":
    user_value = input("Enter value: ")
    print(run_safe_command(user_value))
