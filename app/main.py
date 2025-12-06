import sys
import os
import subprocess

BUILTIN = {"echo", "exit", "type", "pwd"}


def find_in_paths(cmd: str):
    path = os.environ.get("PATH", "")
    paths = path.split(os.pathsep)

    for p in paths:
        full_path = os.path.join(p, cmd)

        if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
            return full_path
    return None


def find_and_run_exe(cmd: str, args: list[str]):
    path = find_in_paths(cmd)
    if path:
        os.system(f"{path.split('/')[-1]} {' '.join(args[1:])}")
        return True
    return False


def change_directory(args: list[str]):
    path = args[1]

    if path == "~":
        path = os.environ.get("HOME", "")

    try:
        os.chdir(path)
        return True
    except:
        return False


def main():

    while True:
        sys.stdout.write("$ ")

        inp = input()
        args = inp.split()
        command = args[0]

        if command == "exit":
            break
        elif command == "echo":
            print(" ".join(args[1:]))
        elif command == "pwd":
            print(os.getcwd())
        elif command == "cd":
            if not change_directory(args):
                print(f"cd: {args[1]}: No such file or directory")
        elif command == "type":
            if args[1] in BUILTIN:
                print(f"{args[1]} is a shell builtin")
            else:
                res = find_in_paths(args[1])
                if res:
                    print(res)
                else:
                    print(f"{args[1]}: not found")
        else:
            res = find_and_run_exe(command, args)
            if not res:
                print(f"{command}: command not found")
    pass


if __name__ == "__main__":
    main()
