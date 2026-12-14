import shlex
import subprocess
import sys


ALLOWED_COMMANDS = {"echo", "date", "whoami"}


def run_safe_command(command_name: str, argument: str = "") -> str:
    if command_name not in ALLOWED_COMMANDS:
        raise ValueError("Command not allowed")

    cmd = [command_name]
    if argument:
        cmd.append(argument)

    completed = subprocess.run(cmd, check=True, capture_output=True, text=True, shell=False)
    return completed.stdout.strip()


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python main.py <command> [argument]")
        sys.exit(1)

    command_name = sys.argv[1]
    argument = sys.argv[2] if len(sys.argv) > 2 else ""

    try:
        output = run_safe_command(command_name, argument)
        print(output)
    except Exception as exc:
        print(f"Error: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()
