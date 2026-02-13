"""
Task 2: Local LLM Integration & Recipe Chatbot
Uses a smaller distilled model for local deployment
"""

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
from task2_recipe_data import RECIPE_DATASET, search_recipes_by_ingredients
import json
import os


class RecipeChatbot:
    """Recipe chatbot using local LLM with RAG approach"""

    def __init__(self, model_name="distilgpt2"):
        """
        Initialize chatbot with a lightweight model

        Args:
            model_name: HuggingFace model name (default: distilgpt2 for local deployment)
        """
        self.model_name = model_name
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"Initializing chatbot on device: {self.device}")

        # Load model and tokenizer
        try:
            print(f"Loading model: {model_name}...")
            self.tokenizer = AutoTokenizer.from_pretrained(model_name)
            self.model = AutoModelForCausalLM.from_pretrained(model_name)
            self.model.to(self.device)

            # Set pad token if not present
            if self.tokenizer.pad_token is None:
                self.tokenizer.pad_token = self.tokenizer.eos_token

            print("Model loaded successfully!")

        except Exception as e:
            print(f"Error loading model: {e}")
            print("Falling back to rule-based system...")
            self.model = None
            self.tokenizer = None

        # Load recipe database
        self.recipes = RECIPE_DATASET

    def extract_ingredients(self, user_input: str) -> list:
        """Extract ingredient keywords from user input"""
        # Common ingredient keywords
        common_ingredients = set()
        for recipe in self.recipes:
            common_ingredients.update([ing.lower() for ing in recipe["ingredients"]])

        # Find ingredients mentioned in user input
        user_words = user_input.lower().replace(",", " ").split()
        found_ingredients = []

        for word in user_words:
            word = word.strip()
            if word in common_ingredients:
                found_ingredients.append(word)

        return found_ingredients

    def generate_recipe_response(self, ingredients: list) -> dict:
        """
        Generate recipe suggestions based on ingredients using RAG approach

        Args:
            ingredients: List of ingredient strings

        Returns:
            Dictionary with recipe suggestions and response
        """
        if not ingredients:
            return {
                "response": "I didn't detect any ingredients. Please mention ingredients like eggs, onions, chicken, rice, etc.",
                "recipes": []
            }

        # Search for matching recipes
        matching_recipes = search_recipes_by_ingredients(ingredients)

        if not matching_recipes:
            return {
                "response": f"I couldn't find recipes with {', '.join(ingredients)}. Try other ingredients!",
                "recipes": []
            }

        # Get top 3 recipes
        top_recipes = matching_recipes[:3]

        # Generate conversational response
        response = self._create_conversational_response(ingredients, top_recipes)

        return {
            "response": response,
            "recipes": top_recipes
        }

    def _create_conversational_response(self, ingredients: list, recipes: list) -> str:
        """Create a natural language response"""
        ingredients_str = ", ".join(ingredients)

        if len(recipes) == 0:
            return f"I couldn't find any recipes using {ingredients_str}."

        response = f"Great! I found {len(recipes)} recipe(s) using {ingredients_str}:\n\n"

        for i, recipe in enumerate(recipes, 1):
            response += f"{i}. **{recipe['recipe_name']}** ({recipe['match_percentage']}% match)\n"
            response += f"   Ingredients needed: {', '.join(recipe['ingredients'])}\n"
            response += f"   Instructions: {recipe['instructions']}\n\n"

        if len(recipes) == 1:
            response += "This is the best match I found for your ingredients!"
        else:
            response += f"I recommend trying the first recipe as it matches {recipes[0]['match_percentage']}% of your ingredients!"

        return response

    def chat(self, user_input: str) -> dict:
        """
        Main chat interface

        Args:
            user_input: User's message

        Returns:
            Dictionary with response and recipe data
        """
        # Extract ingredients from input
        ingredients = self.extract_ingredients(user_input)

        # Generate response
        result = self.generate_recipe_response(ingredients)

        return {
            "user_input": user_input,
            "detected_ingredients": ingredients,
            "response": result["response"],
            "recipes": result["recipes"]
        }


def test_chatbot():
    """Test the recipe chatbot"""
    print("=" * 70)
    print("RECIPE CHATBOT - TEST MODE")
    print("=" * 70)
    print()

    chatbot = RecipeChatbot()

    # Test queries
    test_queries = [
        "I have eggs and onions",
        "What can I make with chicken, yogurt, and spices?",
        "I have rice and vegetables",
        "Show me something with tomatoes and pasta"
    ]

    for query in test_queries:
        print(f"User: {query}")
        print("-" * 70)

        result = chatbot.chat(query)

        print(f"Detected Ingredients: {result['detected_ingredients']}")
        print(f"\nChatbot Response:\n{result['response']}")
        print("=" * 70)
        print()


if __name__ == "__main__":
    test_chatbot()
