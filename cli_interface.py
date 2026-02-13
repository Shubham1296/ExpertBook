"""
Command Line Interface for both Task 1 and Task 2
Interactive CLI for testing without API
"""

import sys
from task1_name_matcher import NameMatcher
from task2_llm_chatbot import RecipeChatbot


class CLI:
    """Interactive Command Line Interface"""

    def __init__(self):
        self.name_matcher = NameMatcher()
        self.recipe_chatbot = None

    def print_header(self, text):
        """Print formatted header"""
        print("\n" + "=" * 70)
        print(text.center(70))
        print("=" * 70)

    def print_separator(self):
        """Print separator line"""
        print("-" * 70)

    def task1_interface(self):
        """Task 1: Name Matching Interface"""
        self.print_header("TASK 1: NAME MATCHING SYSTEM")

        while True:
            print("\nOptions:")
            print("1. Find matching names")
            print("2. View all names in database")
            print("3. Back to main menu")

            choice = input("\nEnter choice (1-3): ").strip()

            if choice == "1":
                name = input("\nEnter name to search: ").strip()
                if name:
                    self.print_separator()
                    print(f"Searching for: '{name}'")
                    self.print_separator()

                    # Best match
                    best = self.name_matcher.get_best_match(name)
                    print(f"\nBest Match: {best['best_match']}")
                    print(f"Similarity Score: {best['similarity_score']}%")

                    # Top matches
                    print("\nTop 5 Similar Names:")
                    matches = self.name_matcher.find_matches(name, top_k=5)
                    for i, match in enumerate(matches, 1):
                        print(f"  {i}. {match['name']:25} Score: {match['similarity_score']}%")

            elif choice == "2":
                self.print_separator()
                names = self.name_matcher.get_all_names()
                print(f"\nTotal names in database: {len(names)}")
                print("\nNames:")
                for i, name in enumerate(names, 1):
                    print(f"  {i:2}. {name}")

            elif choice == "3":
                break

            else:
                print("Invalid choice. Please try again.")

    def task2_interface(self):
        """Task 2: Recipe Chatbot Interface"""
        self.print_header("TASK 2: RECIPE CHATBOT")

        # Initialize chatbot (lazy loading)
        if self.recipe_chatbot is None:
            print("\nInitializing Recipe Chatbot (this may take a moment)...")
            self.recipe_chatbot = RecipeChatbot()

        print("\nWelcome to Recipe Chatbot!")
        print("Tell me what ingredients you have, and I'll suggest recipes.")
        print("Examples: 'I have eggs and onions', 'chicken and tomatoes', etc.")
        print("Type 'back' to return to main menu.\n")

        while True:
            user_input = input("You: ").strip()

            if user_input.lower() in ['back', 'exit', 'quit']:
                break

            if not user_input:
                print("Please enter some ingredients.\n")
                continue

            self.print_separator()

            # Get chatbot response
            result = self.recipe_chatbot.chat(user_input)

            print(f"Detected Ingredients: {', '.join(result['detected_ingredients']) if result['detected_ingredients'] else 'None'}")
            print()
            print("Chatbot:", result['response'])
            self.print_separator()
            print()

    def run(self):
        """Main CLI loop"""
        self.print_header("EXPERT BOOK PROJECT - INTERACTIVE CLI")

        while True:
            print("\nMain Menu:")
            print("1. Task 1 - Name Matching System")
            print("2. Task 2 - Recipe Chatbot")
            print("3. Exit")

            choice = input("\nEnter choice (1-3): ").strip()

            if choice == "1":
                self.task1_interface()

            elif choice == "2":
                self.task2_interface()

            elif choice == "3":
                print("\nThank you for using Expert Book CLI!")
                sys.exit(0)

            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    cli = CLI()
    cli.run()
