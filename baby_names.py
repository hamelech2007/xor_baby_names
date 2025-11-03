import sys
import os
from typing import List


def get_baby_files() -> List[str]:
    """Returns a list of all the files in the argv-provided directory that starts with baby"""
    return [os.path.join(sys.argv[1], f) for f in os.listdir(sys.argv[1]) if f.startswith("baby")]


def main() -> None:
    baby_files = get_baby_files()
    for baby_file in baby_files:
        with open(baby_file, "r") as file:
            lines = file.read().splitlines()
            for line in lines:
                order, boy, girl = line.split(",")
                if order != "1":
                    continue
                print(f"The most popular boy name is: {boy}, and the most popular girl name is {girl}.")
                break


if __name__ == "__main__":
    main()
