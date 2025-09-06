from colorama import Fore, Style, init
from typing import Optional, List
import argparse

init(autoreset=True)

def awesomeify_message(message: str,
    rows: int,
    use_colors: bool = True,
    hash_symbol: str = "#",
    space_symbol: str = " ",
    color_palette: Optional[List[str]] = None,
) -> None:
    """
    Prints a colorful message with an eye-catching pattern.

    Args:
        message (str): The message to display.
        rows (int): Number of rows for the top and bottom hash patterns.
        use_colors (bool): Whether to colorize the hashes.
        hash_symbol (str): Symbol used for hashes.
        space_symbol (str): Symbol used for spacing.
        color_palette (Optional[List[str]]): Optional list of colorama color codes.
    """

    if not isinstance(rows, int) or rows <= 0:
        raise ValueError("rows must be a positive integer")

    if color_palette is None:
        color_palette = [
            Fore.RED,
            Fore.YELLOW,
            Fore.GREEN,
            Fore.CYAN,
            Fore.BLUE,
            Fore.MAGENTA,
        ]

    width = rows * 2 + 1
    
    def colored_hashes(count: int, start_index: int = 0) -> str:
        if not use_colors:
            return hash_symbol * count

        hashes = [f"{color_palette[(start_index + i) % len(color_palette)]}{hash_symbol}" for i in range(count)]
        return "".join(hashes) + Style.RESET_ALL
    
    for i in range(rows):
        hashes = rows - i
        left_hashes = colored_hashes(hashes, i)
        right_hashes = colored_hashes(hashes, i + hashes)
        print(f"{space_symbol * i}{left_hashes}{space_symbol}{right_hashes}{space_symbol * i}")
    
    print(space_symbol * width)

    fixed_message = f" {message} "
    print(fixed_message.center(width, space_symbol))
    
    for i in range(rows):
        spaces = rows - i
        left_hashes = colored_hashes(i, spaces)
        right_hashes = colored_hashes(i, spaces + i)
        print(f"{space_symbol * spaces}{left_hashes}{space_symbol}{right_hashes}{space_symbol * spaces}")