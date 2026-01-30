"""
Progress tracking system for Python Learning App
"""
import json
import os
from utils import *

PROGRESS_FILE = "learning_progress.json"

class ProgressTracker:
    def __init__(self):
        self.data = self.load_progress()
    
    def load_progress(self):
        """Load progress from file"""
        if os.path.exists(PROGRESS_FILE):
            try:
                with open(PROGRESS_FILE, 'r') as f:
                    return json.load(f)
            except:
                return self.create_new_progress()
        else:
            return self.create_new_progress()
    
    def create_new_progress(self):
        """Create new progress data structure"""
        return {
            "student_name": "",
            "completed_lessons": [],
            "completed_exercises": [],
            "badges": [],
            "total_score": 0
        }
    
    def save_progress(self):
        """Save progress to file"""
        try:
            with open(PROGRESS_FILE, 'w') as f:
                json.dump(self.data, f, indent=2)
            return True
        except Exception as e:
            print_error(f"Could not save progress: {e}")
            return False
    
    def set_student_name(self, name):
        """Set the student's name"""
        self.data["student_name"] = name
        self.save_progress()
    
    def get_student_name(self):
        """Get the student's name"""
        return self.data.get("student_name", "Student")
    
    def mark_lesson_complete(self, lesson_id):
        """Mark a lesson as completed"""
        if lesson_id not in self.data["completed_lessons"]:
            self.data["completed_lessons"].append(lesson_id)
            self.save_progress()
    
    def mark_exercise_complete(self, exercise_id):
        """Mark an exercise as completed"""
        if exercise_id not in self.data["completed_exercises"]:
            self.data["completed_exercises"].append(exercise_id)
            self.data["total_score"] += 10
            self.save_progress()
    
    def add_badge(self, badge_name):
        """Add a badge to the collection"""
        if badge_name not in self.data["badges"]:
            self.data["badges"].append(badge_name)
            self.save_progress()
            print_badge(badge_name)
    
    def is_lesson_completed(self, lesson_id):
        """Check if a lesson is completed"""
        return lesson_id in self.data["completed_lessons"]
    
    def is_exercise_completed(self, exercise_id):
        """Check if an exercise is completed"""
        return exercise_id in self.data["completed_exercises"]
    
    def get_completed_lessons_count(self):
        """Get number of completed lessons"""
        return len(self.data["completed_lessons"])
    
    def get_completed_exercises_count(self):
        """Get number of completed exercises"""
        return len(self.data["completed_exercises"])
    
    def get_total_score(self):
        """Get total score"""
        return self.data["total_score"]
    
    def get_badges(self):
        """Get list of earned badges"""
        return self.data["badges"]
    
    def display_progress(self, total_lessons, total_exercises):
        """Display progress summary"""
        print_header("Your Learning Progress")
        
        name = self.get_student_name()
        if name:
            print(Fore.CYAN + f"Student: {name}")
            print()
        
        # Lessons progress
        completed_lessons = self.get_completed_lessons_count()
        print_lesson(f"📚 Lessons Completed: {completed_lessons}/{total_lessons}")
        print_progress_bar(completed_lessons, total_lessons)
        print()
        
        # Exercises progress
        completed_exercises = self.get_completed_exercises_count()
        print_lesson(f"✏️  Exercises Completed: {completed_exercises}/{total_exercises}")
        print_progress_bar(completed_exercises, total_exercises)
        print()
        
        # Score
        score = self.get_total_score()
        print_lesson(f"⭐ Total Score: {score} points")
        print()
        
        # Badges
        badges = self.get_badges()
        if badges:
            print_lesson(f"🏆 Badges Earned ({len(badges)}):")
            for badge in badges:
                print(Fore.YELLOW + f"   • {badge}")
        else:
            print_info("No badges earned yet. Complete lessons to earn badges!")
        
        print()
        get_input("Press Enter to continue...")
    
    def reset_progress(self):
        """Reset all progress"""
        self.data = self.create_new_progress()
        self.save_progress()
        print_success("Progress has been reset!")
