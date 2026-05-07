"""
Terminal color and formatting utilities.
Provides cross-platform colored output for CLI.
"""

import sys
import os


class Colors:
    """ANSI color codes for terminal output."""

    # Reset
    RESET = "\033[0m"

    # Regular colors
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    # Bright colors
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"

    # Styles
    BOLD = "\033[1m"
    DIM = "\033[2m"
    UNDERLINE = "\033[4m"

    # Background
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_CYAN = "\033[46m"

    @staticmethod
    def disable():
        """Disable colors (for non-TTY environments)."""
        for attr in dir(Colors):
            if attr.startswith("_") or attr in ("disable", "supports_color"):
                continue
            setattr(Colors, attr, "")

    @staticmethod
    def supports_color():
        """Check if the current terminal supports color output."""
        if os.environ.get("NO_COLOR"):
            return False
        if os.environ.get("TERM") in ("dumb", ""):
            return False
        if not sys.stdout.isatty() and not os.environ.get("FORCE_COLOR"):
            return False
        if sys.platform == "win32":
            try:
                import ctypes
                kernel32 = ctypes.windll.kernel32
                return kernel32.GetConsoleMode(kernel32.GetStdHandle(-11)) & 0x0004
            except Exception:
                return False
        return True


# Auto-disable colors if not supported
if not Colors.supports_color():
    Colors.disable()


def style(text: str, *styles: str) -> str:
    """Apply styles to text."""
    result = text
    for s in styles:
        result = f"{s}{result}"
    return f"{result}{Colors.RESET}"


def bold(text: str) -> str:
    """Make text bold."""
    return style(text, Colors.BOLD)


def green(text: str) -> str:
    """Make text green."""
    return style(text, Colors.GREEN)


def red(text: str) -> str:
    """Make text red."""
    return style(text, Colors.RED)


def yellow(text: str) -> str:
    """Make text yellow."""
    return style(text, Colors.YELLOW)


def blue(text: str) -> str:
    """Make text blue."""
    return style(text, Colors.BLUE)


def cyan(text: str) -> str:
    """Make text cyan."""
    return style(text, Colors.CYAN)


def magenta(text: str) -> str:
    """Make text magenta."""
    return style(text, Colors.MAGENTA)


def dim(text: str) -> str:
    """Make text dim."""
    return style(text, Colors.DIM)


def header(text: str) -> str:
    """Create a styled header."""
    return style(text, Colors.BOLD, Colors.BRIGHT_CYAN)


def success(text: str) -> str:
    """Success message."""
    return style(f"  ✓ {text}", Colors.BRIGHT_GREEN)


def error(text: str) -> str:
    """Error message."""
    return style(f"  ✗ {text}", Colors.BRIGHT_RED)


def warning(text: str) -> str:
    """Warning message."""
    return style(f"  ⚠ {text}", Colors.BRIGHT_YELLOW)


def info(text: str) -> str:
    """Info message."""
    return style(f"  ℹ {text}", Colors.BRIGHT_BLUE)


def print_header(text: str):
    """Print a styled header with separator."""
    width = 60
    print()
    print(style("═" * width, Colors.BRIGHT_CYAN))
    print(header(f"  {text}"))
    print(style("═" * width, Colors.BRIGHT_CYAN))
    print()


def print_table(headers: list, rows: list, col_widths: list = None):
    """Print a formatted table.

    Args:
        headers: List of column header strings.
        rows: List of row data (each row is a list of strings).
        col_widths: Optional list of column widths. Auto-calculated if None.
    """
    if not rows and not headers:
        return

    # Calculate column widths
    if col_widths is None:
        col_widths = []
        for i, h in enumerate(headers):
            max_w = len(str(h))
            for row in rows:
                if i < len(row):
                    max_w = max(max_w, len(str(row[i])))
            col_widths.append(min(max_w + 2, 30))

    # Print header
    header_line = ""
    for i, h in enumerate(headers):
        w = col_widths[i] if i < len(col_widths) else 15
        header_line += style(str(h).ljust(w), Colors.BOLD, Colors.BRIGHT_CYAN)
    print(header_line)
    print(style("─" * sum(col_widths), Colors.DIM))

    # Print rows
    for row in rows:
        line = ""
        for i, cell in enumerate(row):
            w = col_widths[i] if i < len(col_widths) else 15
            line += str(cell).ljust(w)
        print(line)


def print_kv(key: str, value: str, key_color=None, value_color=None):
    """Print a key-value pair."""
    kc = key_color or Colors.BRIGHT_CYAN
    vc = value_color or Colors.WHITE
    print(f"  {style(key, Colors.BOLD, kc)}: {style(str(value), vc)}")


def print_banner():
    """Print the FinCalc banner."""
    banner = f"""
{style('╔══════════════════════════════════════════════════════════╗', Colors.BRIGHT_CYAN)}
{style('║', Colors.BRIGHT_CYAN)}                                                          {style('║', Colors.BRIGHT_CYAN)}
{style('║', Colors.BRIGHT_CYAN)}   {style('💰 FinCalc', Colors.BOLD, Colors.BRIGHT_GREEN)}  {style('Lightweight Financial Calculator Toolbox', Colors.DIM)}   {style('║', Colors.BRIGHT_CYAN)}
{style('║', Colors.BRIGHT_CYAN)}                                                          {style('║', Colors.BRIGHT_CYAN)}
{style('║', Colors.BRIGHT_CYAN)}   {style('v1.0.0', Colors.DIM)}  {style('Zero Dependencies • Pure Python • Cross-Platform', Colors.DIM)}  {style('║', Colors.BRIGHT_CYAN)}
{style('║', Colors.BRIGHT_CYAN)}                                                          {style('║', Colors.BRIGHT_CYAN)}
{style('╚══════════════════════════════════════════════════════════╝', Colors.BRIGHT_CYAN)}
"""
    print(banner)
