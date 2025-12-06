import sys
import os
import subprocess
import shlex


def search_command_path(command):
    command_dir = os.environ.get("PATH").split(os.pathsep)
    for dir in command_dir:
        full_path = os.path.join(dir, command)
        if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
            return full_path

    return None


def run_executable(executable_path, arguments):
    command = executable_path.split("/")
    try:
        subprocess.run([command[-1]] + arguments)
    except Exception:
        return print(f"{command[-1]}: command not found")


def change_directory(path):
    target_path = os.path.expanduser(path)

    try:
        os.chdir(target_path)
        return True
    except Exception:
        return print(f"cd: {path}: No such file or directory"), True


def main():
    command_dict = {
        "exit": lambda args: False,
        "echo": lambda args: print(f"{' '.join(args[1:])}") or True,
        "pwd": lambda args: print(f"{os.getcwd()}"),
        "cd": lambda args: change_directory(" ".join(args[1:])),
    }
    command_dict.update(
        {
            "type": lambda args: (
                print(f"{' '.join(args[1:])} is a shell builtin")
                if " ".join(args[1:]) in command_dict
                else (
                    print(f"{' '.join(args[1:])} is {path}")
                    if (path := search_command_path(" ".join(args[1:])))
                    else print(f"{' '.join(args[1:])} not found")
                )
            )
            or True,
        }
    )

    while True:
        sys.stdout.write("$ ")
        try:
            user_input = input().strip()
        except (EOFError, KeyboardInterrupt):
            break

        if not user_input:
            continue

        command = shlex.split(user_input)
        command_name = command[0]

        if command_name in command_dict:
            breakout_command = command_dict.get(command_name)(command)

            if breakout_command is False:
                break
        elif executable_path := search_command_path(command_name):
            run_executable(executable_path, command[1:])
        else:
            print(f"{command_name}: command not found")


if __name__ == "__main__":
    main()