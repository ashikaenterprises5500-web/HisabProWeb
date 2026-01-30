"""
Lesson content for Python Learning App
"""
from utils import *

class Lesson:
    def __init__(self, lesson_id, title, content, examples, badge):
        self.lesson_id = lesson_id
        self.title = title
        self.content = content
        self.examples = examples
        self.badge = badge
    
    def display(self):
        """Display the lesson content"""
        print_header(f"Lesson {self.lesson_id}: {self.title}")
        
        # Display content
        for section in self.content:
            print_lesson(section)
            print()
        
        # Display examples
        if self.examples:
            print_info("Let's see some examples:")
            print()
            for example in self.examples:
                print_lesson(example['description'])
                print_code(example['code'])
                if 'output' in example:
                    print_success(f"Output: {example['output']}")
                print()
        
        get_input("Press Enter to continue...")

# Define all lessons
LESSONS = {
    1: Lesson(
        lesson_id=1,
        title="Welcome to Python! 🐍",
        content=[
            "Hello, young coder! Welcome to the amazing world of Python!",
            "",
            "Python is a programming language that lets you tell computers what to do.",
            "It's like giving instructions to a very smart robot!",
            "",
            "In Python, we can:",
            "  • Do math calculations",
            "  • Work with words and sentences",
            "  • Create games and animations",
            "  • And so much more!",
            "",
            "Let's start with the most important command: print()",
            "The print() command shows messages on the screen."
        ],
        examples=[
            {
                'description': "Say hello to the world:",
                'code': 'print("Hello, World!")',
                'output': 'Hello, World!'
            },
            {
                'description': "Print your favorite animal:",
                'code': 'print("I love cats! 🐱")',
                'output': 'I love cats! 🐱'
            },
            {
                'description': "Print multiple things:",
                'code': 'print("Python")\nprint("is")\nprint("awesome!")',
                'output': 'Python\nis\nawesome!'
            }
        ],
        badge="First Steps"
    ),
    
    2: Lesson(
        lesson_id=2,
        title="Variables - Storing Information 📦",
        content=[
            "Variables are like boxes where we can store information!",
            "",
            "Think of a variable as a labeled box:",
            "  • The label is the variable name",
            "  • What's inside is the value",
            "",
            "To create a variable, we use the = sign:",
            "  variable_name = value",
            "",
            "Variable names should:",
            "  • Start with a letter",
            "  • Use lowercase letters",
            "  • Use underscores for spaces (like_this)",
            "  • Be descriptive (age is better than x)"
        ],
        examples=[
            {
                'description': "Store your name:",
                'code': 'name = "Alex"\nprint(name)',
                'output': 'Alex'
            },
            {
                'description': "Store your age:",
                'code': 'age = 10\nprint(age)',
                'output': '10'
            },
            {
                'description': "Store and use multiple variables:",
                'code': 'favorite_color = "blue"\nfavorite_number = 7\nprint(favorite_color)\nprint(favorite_number)',
                'output': 'blue\n7'
            }
        ],
        badge="First Steps"
    ),
    
    3: Lesson(
        lesson_id=3,
        title="Math Magic - Numbers and Calculations 🧮",
        content=[
            "Python is great at math! Let's learn the math operators:",
            "",
            "  +  Addition (2 + 3 = 5)",
            "  -  Subtraction (5 - 2 = 3)",
            "  *  Multiplication (3 * 4 = 12)",
            "  /  Division (10 / 2 = 5)",
            "  ** Power (2 ** 3 = 8, which means 2×2×2)",
            "",
            "You can use variables in math too!",
            "Python follows the order of operations (PEMDAS):",
            "  Parentheses, Exponents, Multiplication/Division, Addition/Subtraction"
        ],
        examples=[
            {
                'description': "Simple addition:",
                'code': 'result = 5 + 3\nprint(result)',
                'output': '8'
            },
            {
                'description': "Calculate your age in months:",
                'code': 'age_years = 10\nage_months = age_years * 12\nprint(age_months)',
                'output': '120'
            },
            {
                'description': "Using multiple operations:",
                'code': 'apples = 5\noranges = 3\ntotal_fruits = apples + oranges\nprint(total_fruits)',
                'output': '8'
            }
        ],
        badge="Math Wizard"
    ),
    
    4: Lesson(
        lesson_id=4,
        title="Playing with Words - Strings 📝",
        content=[
            "In Python, text is called a 'string'.",
            "Strings are always inside quotes: \"like this\" or 'like this'",
            "",
            "Cool things you can do with strings:",
            "  • Join them together (concatenation)",
            "  • Repeat them",
            "  • Find their length",
            "  • Make them UPPERCASE or lowercase",
            "",
            "Use + to join strings together",
            "Use * to repeat strings",
            "Use len() to find how long a string is"
        ],
        examples=[
            {
                'description': "Join strings together:",
                'code': 'first_name = "Super"\nlast_name = "Coder"\nfull_name = first_name + " " + last_name\nprint(full_name)',
                'output': 'Super Coder'
            },
            {
                'description': "Repeat a string:",
                'code': 'laugh = "ha" * 5\nprint(laugh)',
                'output': 'hahahahaha'
            },
            {
                'description': "Find string length:",
                'code': 'word = "Python"\nlength = len(word)\nprint(length)',
                'output': '6'
            }
        ],
        badge="Word Master"
    ),
    
    5: Lesson(
        lesson_id=5,
        title="Lists - Collections of Things 📋",
        content=[
            "A list is like a shopping bag that can hold many items!",
            "",
            "Lists are created with square brackets: [item1, item2, item3]",
            "",
            "Lists can hold:",
            "  • Numbers: [1, 2, 3, 4, 5]",
            "  • Strings: [\"apple\", \"banana\", \"orange\"]",
            "  • Mixed items: [\"Alice\", 10, \"Bob\", 12]",
            "",
            "You can:",
            "  • Access items by position (starting from 0)",
            "  • Add items with .append()",
            "  • Find the length with len()",
            "  • Check if something is in the list with 'in'"
        ],
        examples=[
            {
                'description': "Create a list of favorite foods:",
                'code': 'foods = ["pizza", "ice cream", "cookies"]\nprint(foods)',
                'output': "['pizza', 'ice cream', 'cookies']"
            },
            {
                'description': "Access the first item (position 0):",
                'code': 'colors = ["red", "blue", "green"]\nfirst_color = colors[0]\nprint(first_color)',
                'output': 'red'
            },
            {
                'description': "Add an item to a list:",
                'code': 'pets = ["dog", "cat"]\npets.append("fish")\nprint(pets)',
                'output': "['dog', 'cat', 'fish']"
            }
        ],
        badge="List Explorer"
    ),
    
    6: Lesson(
        lesson_id=6,
        title="Loops - Doing Things Again and Again 🔄",
        content=[
            "Loops let you repeat actions without writing the same code over and over!",
            "",
            "There are two main types of loops:",
            "",
            "1. FOR LOOP - Repeat a specific number of times",
            "   for item in list:",
            "       do something",
            "",
            "2. WHILE LOOP - Repeat while something is true",
            "   while condition:",
            "       do something",
            "",
            "The range() function is super useful with for loops:",
            "  range(5) gives you: 0, 1, 2, 3, 4",
            "  range(1, 6) gives you: 1, 2, 3, 4, 5"
        ],
        examples=[
            {
                'description': "Print numbers 1 to 5:",
                'code': 'for i in range(1, 6):\n    print(i)',
                'output': '1\n2\n3\n4\n5'
            },
            {
                'description': "Loop through a list:",
                'code': 'animals = ["cat", "dog", "bird"]\nfor animal in animals:\n    print(animal)',
                'output': 'cat\ndog\nbird'
            },
            {
                'description': "Repeat a message:",
                'code': 'for i in range(3):\n    print("Python is fun!")',
                'output': 'Python is fun!\nPython is fun!\nPython is fun!'
            }
        ],
        badge="Loop Legend"
    ),
    
    7: Lesson(
        lesson_id=7,
        title="Functions - Your Own Commands ⚡",
        content=[
            "Functions are like recipes - they're instructions you can use again and again!",
            "",
            "To create a function:",
            "  def function_name():",
            "      do something",
            "",
            "To use (call) a function:",
            "  function_name()",
            "",
            "Functions can:",
            "  • Take inputs (parameters)",
            "  • Give back outputs (return values)",
            "  • Make your code organized and reusable",
            "",
            "Think of functions as teaching Python a new trick!"
        ],
        examples=[
            {
                'description': "Create a simple greeting function:",
                'code': 'def say_hello():\n    print("Hello, friend!")\n\nsay_hello()',
                'output': 'Hello, friend!'
            },
            {
                'description': "Function with a parameter:",
                'code': 'def greet(name):\n    print("Hello, " + name + "!")\n\ngreet("Alex")',
                'output': 'Hello, Alex!'
            },
            {
                'description': "Function that returns a value:",
                'code': 'def add_numbers(a, b):\n    return a + b\n\nresult = add_numbers(5, 3)\nprint(result)',
                'output': '8'
            }
        ],
        badge="Function Hero"
    )
}

def get_lesson(lesson_id):
    """Get a lesson by ID"""
    return LESSONS.get(lesson_id)

def get_total_lessons():
    """Get total number of lessons"""
    return len(LESSONS)
