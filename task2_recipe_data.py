"""
Task 2: Recipe Dataset for LLM Fine-tuning
Contains recipe data with ingredients and instructions
"""

# Comprehensive recipe dataset for training
RECIPE_DATASET = [
    {
        "ingredients": ["eggs", "onions", "tomatoes", "oil", "salt", "pepper"],
        "recipe_name": "Scrambled Eggs with Onions and Tomatoes",
        "instructions": "Heat oil in a pan. Add chopped onions and sauté until golden. Add diced tomatoes and cook until soft. Beat eggs with salt and pepper, pour into the pan. Scramble until cooked. Serve hot."
    },
    {
        "ingredients": ["eggs", "onions", "oil", "salt"],
        "recipe_name": "Onion Omelette",
        "instructions": "Beat eggs with salt. Heat oil in a pan. Add chopped onions and sauté briefly. Pour beaten eggs over onions. Cook until set, flip and cook other side. Serve immediately."
    },
    {
        "ingredients": ["eggs", "bread", "butter"],
        "recipe_name": "Egg Toast",
        "instructions": "Toast bread slices. Fry or boil eggs as preferred. Spread butter on toast. Place egg on toast. Season with salt and pepper. Serve warm."
    },
    {
        "ingredients": ["chicken", "onions", "tomatoes", "yogurt", "spices", "oil"],
        "recipe_name": "Chicken Curry",
        "instructions": "Heat oil, fry onions until golden. Add tomatoes and spices. Cook chicken pieces until browned. Add yogurt and simmer until chicken is tender. Garnish and serve with rice or bread."
    },
    {
        "ingredients": ["rice", "water", "salt"],
        "recipe_name": "Steamed Rice",
        "instructions": "Rinse rice thoroughly. Add rice and water to a pot in 1:2 ratio. Add salt. Bring to boil, then reduce heat. Cover and simmer for 15-20 minutes. Fluff with fork and serve."
    },
    {
        "ingredients": ["potatoes", "onions", "spices", "oil"],
        "recipe_name": "Spicy Potato Curry",
        "instructions": "Heat oil, add cumin seeds. Add chopped onions and fry. Add diced potatoes and spices. Add water and cook covered until potatoes are tender. Serve hot with bread or rice."
    },
    {
        "ingredients": ["tomatoes", "onions", "garlic", "olive oil", "basil"],
        "recipe_name": "Tomato Basil Sauce",
        "instructions": "Heat olive oil, sauté minced garlic and onions. Add chopped tomatoes and simmer. Add fresh basil leaves. Cook until thick. Blend if smooth sauce is desired. Perfect for pasta."
    },
    {
        "ingredients": ["pasta", "tomatoes", "garlic", "olive oil", "cheese"],
        "recipe_name": "Pasta with Tomato Sauce",
        "instructions": "Boil pasta until al dente. Make tomato sauce with garlic and olive oil. Drain pasta and toss with sauce. Top with grated cheese. Serve immediately."
    },
    {
        "ingredients": ["flour", "sugar", "eggs", "milk", "butter"],
        "recipe_name": "Basic Pancakes",
        "instructions": "Mix flour, sugar, and salt. Whisk eggs with milk. Combine wet and dry ingredients. Melt butter in pan. Pour batter and cook until bubbles form. Flip and cook other side."
    },
    {
        "ingredients": ["chicken", "yogurt", "spices", "lemon"],
        "recipe_name": "Grilled Chicken Tandoori",
        "instructions": "Marinate chicken in yogurt, spices, and lemon juice for 2 hours. Grill or bake at high heat until charred and cooked through. Serve with mint chutney and onion rings."
    },
    {
        "ingredients": ["lentils", "onions", "tomatoes", "garlic", "spices"],
        "recipe_name": "Dal Tadka (Lentil Curry)",
        "instructions": "Cook lentils with turmeric until soft. In separate pan, heat oil and add cumin, garlic, onions. Add tomatoes and spices. Pour this tempering over cooked lentils. Simmer and serve."
    },
    {
        "ingredients": ["spinach", "cheese", "garlic", "cream"],
        "recipe_name": "Palak Paneer (Spinach with Cottage Cheese)",
        "instructions": "Blanch spinach and blend into paste. Fry cheese cubes until golden. Sauté garlic and onions, add spinach paste. Add cream and spices. Add fried cheese. Simmer and serve."
    },
    {
        "ingredients": ["vegetables", "soy sauce", "garlic", "ginger", "oil"],
        "recipe_name": "Stir-Fried Vegetables",
        "instructions": "Heat oil in wok. Add minced garlic and ginger. Add chopped vegetables and stir-fry on high heat. Add soy sauce and seasoning. Cook until vegetables are tender-crisp. Serve hot."
    },
    {
        "ingredients": ["fish", "lemon", "garlic", "herbs", "butter"],
        "recipe_name": "Garlic Butter Fish",
        "instructions": "Season fish with salt and pepper. Melt butter with minced garlic. Pan-fry fish until golden. Pour garlic butter over fish. Squeeze lemon juice. Garnish with herbs."
    },
    {
        "ingredients": ["mushrooms", "cream", "garlic", "butter", "herbs"],
        "recipe_name": "Creamy Mushroom Sauce",
        "instructions": "Sauté sliced mushrooms in butter until golden. Add minced garlic. Pour in cream and simmer until thick. Season with herbs, salt, and pepper. Perfect for pasta or steak."
    },
    {
        "ingredients": ["beans", "tomatoes", "onions", "spices", "oil"],
        "recipe_name": "Kidney Bean Curry",
        "instructions": "Soak beans overnight and pressure cook. Fry onions until golden. Add tomatoes and spices. Add cooked beans with water. Simmer until thick gravy forms. Serve with rice."
    },
    {
        "ingredients": ["cauliflower", "potatoes", "spices", "oil"],
        "recipe_name": "Aloo Gobi (Potato Cauliflower Curry)",
        "instructions": "Heat oil, add cumin seeds. Add potatoes and cauliflower florets. Add turmeric and spices. Cover and cook until vegetables are tender. Garnish with coriander."
    },
    {
        "ingredients": ["eggs", "milk", "cheese", "vegetables", "butter"],
        "recipe_name": "Vegetable Omelette",
        "instructions": "Beat eggs with milk. Chop vegetables finely. Melt butter in pan. Pour eggs, add vegetables and cheese. Cook until set. Fold and serve hot."
    },
    {
        "ingredients": ["bread", "cheese", "butter"],
        "recipe_name": "Grilled Cheese Sandwich",
        "instructions": "Butter one side of each bread slice. Place cheese between bread slices with buttered sides out. Grill in pan until golden and cheese melts. Serve immediately."
    },
    {
        "ingredients": ["chicken", "bread crumbs", "eggs", "oil"],
        "recipe_name": "Chicken Cutlets",
        "instructions": "Flatten chicken pieces. Dip in beaten eggs, then coat with bread crumbs. Deep fry until golden and cooked through. Drain on paper towels. Serve with sauce."
    },
    {
        "ingredients": ["noodles", "vegetables", "soy sauce", "oil", "garlic"],
        "recipe_name": "Hakka Noodles",
        "instructions": "Boil noodles and drain. Heat oil in wok. Stir-fry garlic and vegetables. Add noodles and soy sauce. Toss everything together on high heat. Serve hot."
    },
    {
        "ingredients": ["rice", "vegetables", "soy sauce", "eggs", "oil"],
        "recipe_name": "Vegetable Fried Rice",
        "instructions": "Use day-old rice. Heat oil in wok. Scramble eggs and set aside. Stir-fry vegetables. Add rice and soy sauce. Mix in eggs. Toss well and serve."
    },
    {
        "ingredients": ["yogurt", "cucumber", "mint", "salt"],
        "recipe_name": "Cucumber Raita (Yogurt Salad)",
        "instructions": "Whisk yogurt until smooth. Add grated cucumber and chopped mint. Season with salt and cumin powder. Chill and serve as a side dish with spicy curries."
    },
    {
        "ingredients": ["flour", "yogurt", "butter", "salt"],
        "recipe_name": "Naan Bread",
        "instructions": "Mix flour, yogurt, salt, and yeast. Knead into soft dough. Let it rise. Roll into oval shapes. Cook on hot griddle or tandoor. Brush with melted butter."
    },
    {
        "ingredients": ["carrots", "milk", "sugar", "ghee", "nuts"],
        "recipe_name": "Gajar Halwa (Carrot Pudding)",
        "instructions": "Grate carrots finely. Cook with milk until milk is absorbed. Add sugar and ghee. Cook until mixture thickens. Garnish with nuts. Serve warm or cold."
    },
    {
        "ingredients": ["lentils", "rice", "onions", "spices"],
        "recipe_name": "Khichdi (Lentil Rice)",
        "instructions": "Wash rice and lentils together. Pressure cook with turmeric and water. In separate pan, fry onions and spices. Mix with cooked khichdi. Serve with yogurt or pickle."
    },
    {
        "ingredients": ["chickpeas", "onions", "tomatoes", "spices", "oil"],
        "recipe_name": "Chana Masala (Chickpea Curry)",
        "instructions": "Soak and cook chickpeas. Fry onions until golden. Add tomatoes and spices. Add chickpeas with water. Simmer until gravy thickens. Garnish with coriander."
    },
    {
        "ingredients": ["cabbage", "carrots", "mayonnaise", "lemon"],
        "recipe_name": "Coleslaw Salad",
        "instructions": "Shred cabbage and carrots finely. Mix mayonnaise with lemon juice, salt, and pepper. Toss vegetables with dressing. Chill for 30 minutes. Serve as side dish."
    },
    {
        "ingredients": ["potatoes", "bread crumbs", "spices", "oil"],
        "recipe_name": "Potato Cutlets",
        "instructions": "Boil and mash potatoes. Mix with spices and herbs. Shape into patties. Coat with bread crumbs. Shallow fry until crispy and golden. Serve with ketchup or chutney."
    },
    {
        "ingredients": ["corn", "butter", "salt", "lime"],
        "recipe_name": "Butter Corn",
        "instructions": "Boil corn kernels until tender. Drain water. Melt butter in pan. Add corn and sauté. Season with salt and pepper. Squeeze lime juice. Serve hot as snack."
    }
]


def get_recipe_training_text():
    """Convert recipes to training text format"""
    training_texts = []

    for recipe in RECIPE_DATASET:
        ingredients_str = ", ".join(recipe["ingredients"])
        text = f"Ingredients: {ingredients_str}\nRecipe: {recipe['recipe_name']}\nInstructions: {recipe['instructions']}"
        training_texts.append(text)

    return training_texts


def search_recipes_by_ingredients(query_ingredients: list) -> list:
    """Simple ingredient-based recipe search"""
    query_set = set([ing.lower().strip() for ing in query_ingredients])
    results = []

    for recipe in RECIPE_DATASET:
        recipe_ingredients = set([ing.lower() for ing in recipe["ingredients"]])
        match_count = len(query_set.intersection(recipe_ingredients))

        if match_count > 0:
            match_percentage = (match_count / len(query_set)) * 100
            results.append({
                "recipe_name": recipe["recipe_name"],
                "ingredients": recipe["ingredients"],
                "instructions": recipe["instructions"],
                "match_count": match_count,
                "match_percentage": round(match_percentage, 2)
            })

    # Sort by match count
    results.sort(key=lambda x: x["match_count"], reverse=True)
    return results


if __name__ == "__main__":
    # Test recipe search
    test_ingredients = ["eggs", "onions"]
    print(f"Searching recipes with: {test_ingredients}\n")
    results = search_recipes_by_ingredients(test_ingredients)

    for i, recipe in enumerate(results[:3], 1):
        print(f"{i}. {recipe['recipe_name']}")
        print(f"   Match: {recipe['match_count']}/{len(test_ingredients)} ingredients ({recipe['match_percentage']}%)")
        print(f"   Instructions: {recipe['instructions'][:100]}...")
        print()
