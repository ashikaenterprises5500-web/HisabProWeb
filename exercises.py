"""
Interactive coding exercises for Python Learning App
"""
from utils import *

class Exercise:
    def __init__(self, exercise_id, lesson_id, title, description, hints, expected_output, solution):
        self.exercise_id = exercise_id
        self.lesson_id = lesson_id
        self.title = title
        self.description = description
        self.hints = hints
        self.expected_output = expected_output
        self.solution = solution
    
    def run(self):
        """Run the exercise and get user's code"""
        print_header(f"Exercise: {self.title}")
        print_lesson(self.description)
        print()
        
        attempts = 0
        max_attempts = 3
        
        while attempts < max_attempts:
            print_info(f"Attempt {attempts + 1} of {max_attempts}")
            print_lesson("Type your Python code below. When done, type 'RUN' on a new line:")
            print()
            
            # Collect multi-line code
            code_lines = []
            while True:
                line = input(Fore.WHITE + ">>> ")
                if line.strip().upper() == "RUN":
                    break
                if line.strip().upper() == "HINT":
                    self.show_hint(attempts)
                    continue
                if line.strip().upper() == "SOLUTION":
                    self.show_solution()
                    return False
                code_lines.append(line)
            
            user_code = "\n".join(code_lines)
            
            if not user_code.strip():
                print_error("You didn't write any code! Try again.")
                attempts += 1
                continue
            
            # Validate the code
            success, actual_output, error_msg = validate_code_output(user_code, self.expected_output)
            
            if success:
                print_celebration()
                print_success("Perfect! Your code works correctly!")
                print()
                return True
            else:
                attempts += 1
                print_error("Not quite right. Let's try again!")
                if error_msg:
                    print_info(error_msg)
                print()
                
                if attempts < max_attempts:
                    print_info("Type 'HINT' for a hint, or try again!")
                    print()
        
        # Failed all attempts
        print_error(f"Don't worry! Learning takes practice.")
        print_info("Here's the solution:")
        self.show_solution()
        return False
    
    def show_hint(self, attempt_number):
        """Show a hint based on attempt number"""
        if attempt_number < len(self.hints):
            print_info(f"Hint: {self.hints[attempt_number]}")
        else:
            print_info(f"Hint: {self.hints[-1]}")
        print()
    
    def show_solution(self):
        """Show the solution"""
        print_lesson("\nHere's one way to solve it:")
        print_code(self.solution)
        print()

# Define all exercises
EXERCISES = {
    1: Exercise(
        exercise_id=1,
        lesson_id=1,
        title="Your First Print Statement",
        description="Let's write your first Python program!\nWrite code that prints: Hello, Python!",
        hints=[
            "Use the print() function",
            "Put the text inside quotes: \"Hello, Python!\"",
            "The complete code is: print(\"Hello, Python!\")"
        ],
        expected_output="Hello, Python!",
        solution='print("Hello, Python!")'
    ),
    
    2: Exercise(
        exercise_id=2,
        lesson_id=2,
        title="Create Your First Variable",
        description="Create a variable called 'name' and store your name in it.\nThen print the variable.",
        hints=[
            "Use = to assign a value to a variable",
            "Put your name in quotes: name = \"YourName\"",
            "Don't forget to print the variable: print(name)"
        ],
        expected_output="Alex",
        solution='name = "Alex"\nprint(name)'
    ),
    
    3: Exercise(
        exercise_id=3,
        lesson_id=3,
        title="Simple Addition",
        description="Create two variables: apples = 5 and oranges = 3\nAdd them together and print the result.",
        hints=[
            "Create both variables first",
            "Use + to add them: apples + oranges",
            "Store the result in a variable and print it"
        ],
        expected_output="8",
        solution='apples = 5\noranges = 3\ntotal = apples + oranges\nprint(total)'
    ),
    
    4: Exercise(
        exercise_id=4,
        lesson_id=4,
        title="Join Your Name",
        description="Create two variables: first_name = \"Super\" and last_name = \"Coder\"\nJoin them with a space in between and print the full name.",
        hints=[
            "Use + to join strings",
            "Don't forget the space: \" \"",
            "It should look like: first_name + \" \" + last_name"
        ],
        expected_output="Super Coder",
        solution='first_name = "Super"\nlast_name = "Coder"\nfull_name = first_name + " " + last_name\nprint(full_name)'
    ),
    
    5: Exercise(
        exercise_id=5,
        lesson_id=5,
        title="Create a List of Animals",
        description="Create a list called 'animals' with three animals: cat, dog, and bird\nThen print the first animal (at position 0).",
        hints=[
            "Use square brackets: [\"cat\", \"dog\", \"bird\"]",
            "Access the first item with [0]",
            "Print animals[0]"
        ],
        expected_output="cat",
        solution='animals = ["cat", "dog", "bird"]\nprint(animals[0])'
    ),
    
    6: Exercise(
        exercise_id=6,
        lesson_id=6,
        title="Count to Three",
        description="Use a for loop to print the numbers 1, 2, and 3 (each on a new line).",
        hints=[
            "Use range(1, 4) to get numbers 1, 2, 3",
            "The loop should be: for i in range(1, 4):",
            "Don't forget to indent the print statement!"
        ],
        expected_output="1\n2\n3",
        solution='for i in range(1, 4):\n    print(i)'
    ),
    
    7: Exercise(
        exercise_id=7,
        lesson_id=7,
        title="Create a Greeting Function",
        description="Create a function called 'greet' that prints: Welcome, friend!\nThen call the function.",
        hints=[
            "Start with: def greet():",
            "Indent the print statement inside the function",
            "Call it with: greet()"
        ],
        expected_output="Welcome, friend!",
        solution='def greet():\n    print("Welcome, friend!")\n\ngreet()'
    )
}

def get_exercise(exercise_id):
    """Get an exercise by ID"""
    return EXERCISES.get(exercise_id)

def get_exercises_for_lesson(lesson_id):
    """Get all exercises for a specific lesson"""
    return [ex for ex in EXERCISES.values() if ex.lesson_id == lesson_id]

def get_total_exercises():
    """Get total number of exercises"""
    return len(EXERCISES)
