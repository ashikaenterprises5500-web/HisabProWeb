"""
Utility functions for the Python Learning App
"""

# ANSI color codes (fallback if colorama not available)
class Fore:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    CYAN = '\033[96m'
    MAGENTA = '\033[95m'
    WHITE = '\033[97m'
    RESET = '\033[0m'

class Style:
    BRIGHT = '\033[1m'
    RESET = '\033[0m'

# Try to import colorama, but use fallback if not available
try:
    from colorama import Fore as ColoramaFore, Style as ColoramaStyle, init
    Fore = ColoramaFore
    Style = ColoramaStyle
    init(autoreset=True)
except ImportError:
    # Use ANSI codes defined above
    pass

def print_header(text):
    """Print a colorful header"""
    print("\n" + "=" * 60)
    print(Fore.CYAN + Style.BRIGHT + text.center(60) + Style.RESET + Fore.RESET)
    print("=" * 60 + "\n")

def print_success(text):
    """Print success message in green"""
    print(Fore.GREEN + "✓ " + text + Fore.RESET)

def print_error(text):
    """Print error message in red"""
    print(Fore.RED + "✗ " + text + Fore.RESET)

def print_info(text):
    """Print info message in yellow"""
    print(Fore.YELLOW + "ℹ " + text + Fore.RESET)

def print_lesson(text):
    """Print lesson content in cyan"""
    print(Fore.CYAN + text + Fore.RESET)

def print_code(code):
    """Print code in a highlighted box"""
    print(Fore.MAGENTA + "┌" + "─" * 58 + "┐" + Fore.RESET)
    for line in code.split("\n"):
        print(Fore.MAGENTA + "│ " + Fore.WHITE + line.ljust(56) + Fore.MAGENTA + " │" + Fore.RESET)
    print(Fore.MAGENTA + "└" + "─" * 58 + "┘" + Fore.RESET)

def print_celebration():
    """Print celebration message"""
    print(Fore.YELLOW + Style.BRIGHT + """
    🎉 🎊 AWESOME! 🎊 🎉
    """ + Style.RESET + Fore.RESET)

def get_input(prompt):
    """Get user input with colored prompt"""
    return input(Fore.GREEN + prompt + Fore.WHITE)

def clear_screen():
    """Clear the screen (works on most terminals)"""
    print("\n" * 2)

def print_menu_option(number, text):
    """Print a menu option"""
    print(Fore.YELLOW + f"  {number}. " + Fore.WHITE + text + Fore.RESET)

def print_progress_bar(completed, total):
    """Print a progress bar"""
    percentage = (completed / total) * 100
    filled = int(percentage / 5)
    bar = "█" * filled + "░" * (20 - filled)
    print(Fore.CYAN + f"\nProgress: [{bar}] {percentage:.0f}% ({completed}/{total})" + Fore.RESET)

def validate_code_output(user_code, expected_output):
    """
    Safely execute user code and check if output matches expected
    Returns (success, actual_output, error_message)
    """
    import io
    import sys
    from contextlib import redirect_stdout
    
    # Capture output
    output_buffer = io.StringIO()
    
    try:
        # Redirect stdout to capture print statements
        with redirect_stdout(output_buffer):
            # Create a restricted namespace
            namespace = {
                '__builtins__': {
                    'print': print,
                    'len': len,
                    'str': str,
                    'int': int,
                    'float': float,
                    'list': list,
                    'dict': dict,
                    'range': range,
                    'sum': sum,
                    'max': max,
                    'min': min,
                    'abs': abs,
                    'round': round,
                }
            }
            exec(user_code, namespace)
        
        actual_output = output_buffer.getvalue().strip()
        
        # Check if output matches
        if actual_output == expected_output.strip():
            return True, actual_output, None
        else:
            return False, actual_output, f"Expected: {expected_output}\nGot: {actual_output}"
    
    except Exception as e:
        return False, "", f"Error: {str(e)}"

def print_badge(badge_name):
    """Print a badge/achievement"""
    badges = {
        "First Steps": "🌟",
        "Math Wizard": "🧮",
        "Word Master": "📝",
        "List Explorer": "📋",
        "Loop Legend": "🔄",
        "Function Hero": "⚡",
        "Game Creator": "🎮"
    }
    
    emoji = badges.get(badge_name, "🏆")
    print(Fore.YELLOW + Style.BRIGHT + f"\n{emoji} BADGE EARNED: {badge_name} {emoji}\n" + Style.RESET + Fore.RESET)
