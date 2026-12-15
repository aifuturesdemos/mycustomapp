import subprocess
import shlex


def run_safe_command(user_input: str) -> str:
    """Execute a restricted command safely without invoking a shell."""
    allowed_commands = {"date": ["date"], "whoami": ["whoami"], "uptime": ["uptime"]}
    normalized = user_input.strip()
    if normalized not in allowed_commands:
        raise ValueError("Unsupported command")

    result = subprocess.run(
        allowed_commands[normalized],
        capture_output=True,
        text=True,
        check=True,
        shell=False,
    )
    return result.stdout


if __name__ == "__main__":
    user_input = input("Enter command: ")
    try:
        print(run_safe_command(user_input))
    except Exception as exc:
        print(f"Error: {exc}")
