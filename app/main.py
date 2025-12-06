import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Callable

BUILTINS: dict[str, Callable[[str], None]] = {
    "exit": lambda _: sys.exit(0),
    "echo": print,
    "type": lambda cmd: print(
        f"{cmd} is a shell builtin" if cmd in BUILTINS else f"{cmd}: not found"
    ),
}


def parse_args(shell_input: str) -> tuple[str, str]:
    shell_input_list = shell_input.split()
    command = shell_input_list[0]
    args = " ".join(shell_input_list[1:])

    return command, args


def main() -> None:
    while True:
        sys.stdout.write("$ ")
        command = input()

        cmd, args = parse_args(command)

        try:
            BUILTINS[cmd](args)
        except KeyError:
            print(f"{cmd}: command not found")


if __name__ == "__main__":
    main()