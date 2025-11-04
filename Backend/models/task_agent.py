class AITaskAgent:
    LEVELS = [
        "Level 1 - HTML Basics",
        "Level 2 - CSS Styling",
        "Level 3 - JavaScript Fundamentals",
        "Level 4 - Python Programming",
        "Level 5 - Database Design with SQL",
        "Level 6 - REST API Development",
        "Level 7 - Frontend Frameworks (React)",
        "Level 8 - Backend Frameworks (Flask/Django)",
        "Level 9 - Machine Learning Basics",
        "Level 10 - Full Stack AI Application"
    ]
    
    HINTS = [
        "Start with basic HTML tags like <h1>, <p>, and <div>",
        "Learn selectors, colors, layouts, and flexbox",
        "Master variables, functions, loops, and DOM manipulation",
        "Focus on data structures, functions, and OOP concepts",
        "Design schemas, write queries, and understand relationships",
        "Build CRUD operations and understand HTTP methods",
        "Create components, manage state, and handle props",
        "Develop routes, middleware, and database integration",
        "Explore supervised learning, models, and data preprocessing",
        "Combine frontend, backend, and AI for a complete project"
    ]
    
    def __init__(self):
        self.current_level = 0
    
    def check_progress(self, accuracy):
        if accuracy > 70 and self.current_level < 9:
            self.current_level += 1
            return True
        return False
    
    def get_current_task(self):
        return self.LEVELS[self.current_level]
    
    def get_hint(self):
        return self.HINTS[self.current_level]
    
    def get_next_level(self, accuracy):
        if self.check_progress(accuracy):
            return {
                "promoted": True,
                "level": self.current_level + 1,
                "task": self.get_current_task(),
                "hint": self.get_hint(),
                "message": f"Congratulations! Advanced to {self.get_current_task()}"
            }
        return {
            "promoted": False,
            "level": self.current_level + 1,
            "task": self.get_current_task(),
            "hint": self.get_hint(),
            "message": f"Keep practicing! You need >70% to advance. Current: {accuracy}%"
        }