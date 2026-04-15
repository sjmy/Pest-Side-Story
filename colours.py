"""
Sam Mynott
A00542458

Define ANSI escape sequence colour codes.
"""


def ansi_colours():
    """
    Define ANSI escape sequence colour codes in a dictionary for easier access.

    :postcondition: create a dictionary with keys 'red', 'green', 'yellow', 'blue', 'magenta', 'cyan', 'white', and
                    'end' with values set to their respective ANSI escape sequence string
    :return: a dictionary with keys 'red', 'green', 'yellow', 'blue', 'magenta', 'cyan', 'white', and 'end' with values
             set to their respective ANSI escape sequence string
    """
    colours = {"red": "\x1b[1;31m",
               "bright_red": "\x1b[91m",
               "green": "\x1b[1;32m",
               "bright_green": "\x1b[92m",
               "yellow": "\x1b[1;33m",
               "bright_yellow": "\x1b[93m",
               "blue": "\x1b[1;34m",
               "magenta": "\x1b[1;35m",
               "bright_magenta": "\x1b[95m",
               "cyan": "\x1b[1;36m",
               "bright_cyan": "\x1b[96m",
               "white": "\x1b[1;37m",
               "bright_white": "\x1b[97m",
               "end": "\x1b[0m"}
    return colours


def main():
    """
    Drive the program.
    """
    colours = ansi_colours()

    print(f"{colours["red"]}Red{colours["end"]}")
    print(f"{colours["bright_red"]}Bright Red{colours["end"]}")
    print(f"{colours["green"]}Green{colours["end"]}")
    print(f"{colours["bright_green"]}Bright Green{colours["end"]}")
    print(f"{colours["yellow"]}Yellow{colours["end"]}")
    print(f"{colours["bright_yellow"]}Yellow{colours["end"]}")
    print(f"{colours["blue"]}Blue{colours["end"]}")
    print(f"{colours["magenta"]}Magenta{colours["end"]}")
    print(f"{colours["bright_magenta"]}Bright Magenta{colours["end"]}")
    print(f"{colours["cyan"]}Cyan{colours["end"]}")
    print(f"{colours["bright_cyan"]}Bright Cyan{colours["end"]}")
    print(f"{colours["white"]}White{colours["end"]}")
    print(f"{colours["bright_white"]}Bright White{colours["end"]}")


if __name__ == "__main__":
    main()