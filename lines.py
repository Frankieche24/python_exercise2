import sys


def main():
    filename = get_filename(sys.argv)
    try:
        with open(filename) as file:
            print(count_lines(file))
    except FileNotFoundError:
        sys.exit("File does not exist")


def get_filename(argv):
    """Validate the command-line arguments and return the file name."""
    if len(argv) < 2:
        sys.exit("Too few command-line arguments")
    if len(argv) > 2:
        sys.exit("Too many command-line arguments")
    if not argv[1].endswith(".py"):
        sys.exit("Not a Python file")
    return argv[1]


def is_code(line):
    """A line is code unless it is blank or a comment (possibly indented)."""
    stripped = line.lstrip()
    return stripped != "" and not stripped.startswith("#")


def count_lines(lines):
    """Count the lines of code in any iterable of lines."""
    return sum(1 for line in lines if is_code(line))


if __name__ == "__main__":
    main()
