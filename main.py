#!/usr/bin/env python3
"""
Python Learning App for Kids
An interactive application to teach Python programming to children
"""
from utils import *
from lessons import get_lesson, get_total_lessons
from exercises import get_exercise, get_total_exercises
from progress import ProgressTracker

def show_welcome():
    """Display welcome screen"""
    print_header("🐍 PYTHON LEARNING APP FOR KIDS 🐍")
    print(Fore.CYAN + """
    Welcome to the most fun way to learn Python!
    
    In this app, you will:
      • Learn Python basics step by step
      • Write real Python code
      • Complete fun exercises
      • Earn badges and track your progress
    
    Let's start your coding adventure!
    """)

def show_main_menu(progress):
    """Display main menu"""
    clear_screen()
    print_header("🏠 MAIN MENU")
    
    name = progress.get_student_name()
    if name:
        print(Fore.CYAN + f"Welcome back, {name}! 👋\n")
    
    print_menu_option("1", "Start Learning (Lessons)")
    print_menu_option("2", "Practice Coding (Exercises)")
    print_menu_option("3", "View My Progress")
    print_menu_option("4", "Set My Name")
    print_menu_option("5", "Reset Progress")
    print_menu_option("6", "Exit")
    print()

def lessons_menu(progress):
    """Display lessons menu"""
    while True:
        clear_screen()
        print_header("📚 LESSONS")
        
        total_lessons = get_total_lessons()
        completed = progress.get_completed_lessons_count()
        
        print(Fore.CYAN + f"Completed: {completed}/{total_lessons} lessons\n")
        
        # Show all lessons
        for i in range(1, total_lessons + 1):
            lesson = get_lesson(i)
            status = "✓" if progress.is_lesson_completed(i) else " "
            print(Fore.YELLOW + f"  {i}. " + Fore.WHITE + f"[{status}] {lesson.title}")
        
        print()
        print_menu_option("0", "Back to Main Menu")
        print()
        
        choice = get_input("Choose a lesson (0-7): ").strip()
        
        if choice == "0":
            break
        
        try:
            lesson_id = int(choice)
            if 1 <= lesson_id <= total_lessons:
                lesson = get_lesson(lesson_id)
                lesson.display()
                
                # Mark as completed
                progress.mark_lesson_complete(lesson_id)
                
                # Award badge if not already earned
                if lesson.badge:
                    progress.add_badge(lesson.badge)
                
                # Ask if they want to try the exercise
                print()
                response = get_input("Would you like to try the exercise for this lesson? (y/n): ").strip().lower()
                if response == 'y':
                    exercise = get_exercise(lesson_id)
                    if exercise:
                        success = exercise.run()
                        if success:
                            progress.mark_exercise_complete(lesson_id)
                        get_input("\nPress Enter to continue...")
            else:
                print_error("Invalid lesson number!")
                get_input("Press Enter to continue...")
        except ValueError:
            print_error("Please enter a valid number!")
            get_input("Press Enter to continue...")

def exercises_menu(progress):
    """Display exercises menu"""
    while True:
        clear_screen()
        print_header("✏️  CODING EXERCISES")
        
        total_exercises = get_total_exercises()
        completed = progress.get_completed_exercises_count()
        
        print(Fore.CYAN + f"Completed: {completed}/{total_exercises} exercises\n")
        
        # Show all exercises
        for i in range(1, total_exercises + 1):
            exercise = get_exercise(i)
            status = "✓" if progress.is_exercise_completed(i) else " "
            print(Fore.YELLOW + f"  {i}. " + Fore.WHITE + f"[{status}] {exercise.title}")
        
        print()
        print_menu_option("0", "Back to Main Menu")
        print()
        
        choice = get_input("Choose an exercise (0-7): ").strip()
        
        if choice == "0":
            break
        
        try:
            exercise_id = int(choice)
            if 1 <= exercise_id <= total_exercises:
                exercise = get_exercise(exercise_id)
                success = exercise.run()
                if success:
                    progress.mark_exercise_complete(exercise_id)
                get_input("\nPress Enter to continue...")
            else:
                print_error("Invalid exercise number!")
                get_input("Press Enter to continue...")
        except ValueError:
            print_error("Please enter a valid number!")
            get_input("Press Enter to continue...")

def set_name(progress):
    """Set student name"""
    clear_screen()
    print_header("👤 SET YOUR NAME")
    
    current_name = progress.get_student_name()
    if current_name:
        print(Fore.CYAN + f"Current name: {current_name}\n")
    
    name = get_input("Enter your name: ").strip()
    
    if name:
        progress.set_student_name(name)
        print_success(f"Great! Your name is now set to: {name}")
    else:
        print_error("Name cannot be empty!")
    
    get_input("\nPress Enter to continue...")

def reset_progress_menu(progress):
    """Reset progress with confirmation"""
    clear_screen()
    print_header("⚠️  RESET PROGRESS")
    
    print(Fore.RED + "WARNING: This will delete all your progress!")
    print(Fore.RED + "You will lose all completed lessons, exercises, and badges.\n")
    
    confirm = get_input("Are you sure? Type 'YES' to confirm: ").strip()
    
    if confirm == "YES":
        progress.reset_progress()
        print_success("All progress has been reset!")
    else:
        print_info("Reset cancelled.")
    
    get_input("\nPress Enter to continue...")

def main():
    """Main application loop"""
    # Initialize progress tracker
    progress = ProgressTracker()
    
    # Show welcome screen on first run
    if not progress.get_student_name():
        show_welcome()
        get_input("Press Enter to start...")
        set_name(progress)
    
    # Main menu loop
    while True:
        show_main_menu(progress)
        choice = get_input("Choose an option (1-6): ").strip()
        
        if choice == "1":
            lessons_menu(progress)
        elif choice == "2":
            exercises_menu(progress)
        elif choice == "3":
            progress.display_progress(get_total_lessons(), get_total_exercises())
        elif choice == "4":
            set_name(progress)
        elif choice == "5":
            reset_progress_menu(progress)
        elif choice == "6":
            clear_screen()
            print_header("👋 GOODBYE!")
            print(Fore.CYAN + """
    Thanks for learning Python with us!
    Keep coding and have fun! 🐍✨
    
    Remember: Every expert was once a beginner!
            """)
            break
        else:
            print_error("Invalid choice! Please choose 1-6.")
            get_input("Press Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n" + Fore.YELLOW + "Program interrupted. Goodbye! 👋")
    except Exception as e:
        print_error(f"An error occurred: {e}")
        print_info("Please report this issue if it persists.")
