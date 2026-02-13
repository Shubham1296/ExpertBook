# API Examples and Testing Guide

This document provides ready-to-use API examples for testing the Expert Book API.

## Prerequisites

Start the API server first:
```bash
python main_api.py
```

The server will be available at: `http://localhost:8000`

API Documentation: `http://localhost:8000/docs`

---

## Task 1: Name Matching API

### Endpoint 1: Match Name

**Endpoint**: `POST /api/v1/match-name`

#### Example 1: Find matches for "Geeta"

**cURL**:
```bash
curl -X POST "http://localhost:8000/api/v1/match-name" \
  -H "Content-Type: application/json" \
  -d '{"name": "Geeta", "top_k": 5}'
```

**Python**:
```python
import requests

response = requests.post(
    "http://localhost:8000/api/v1/match-name",
    json={"name": "Geeta", "top_k": 5}
)
print(response.json())
```

**Expected Response**:
```json
{
  "query": "Geeta",
  "best_match": {
    "query": "Geeta",
    "best_match": "Geeta",
    "similarity_score": 100.0,
    "match_percentage": "100.0%"
  },
  "all_matches": [
    {
      "name": "Geeta",
      "similarity_score": 100.0,
      "match_percentage": "100.0%"
    },
    {
      "name": "Geetha",
      "similarity_score": 90.91,
      "match_percentage": "90.91%"
    },
    {
      "name": "Geetha Kumar",
      "similarity_score": 80.0,
      "match_percentage": "80.0%"
    },
    {
      "name": "Seeta",
      "similarity_score": 80.0,
      "match_percentage": "80.0%"
    },
    {
      "name": "Seetha",
      "similarity_score": 72.73,
      "match_percentage": "72.73%"
    }
  ]
}
```

#### Example 2: Find matches for misspelled name "Ramsh"

**cURL**:
```bash
curl -X POST "http://localhost:8000/api/v1/match-name" \
  -H "Content-Type: application/json" \
  -d '{"name": "Ramsh", "top_k": 3}'
```

**Expected Response**:
```json
{
  "query": "Ramsh",
  "best_match": {
    "query": "Ramsh",
    "best_match": "Ramesh",
    "similarity_score": 90.91,
    "match_percentage": "90.91%"
  },
  "all_matches": [
    {
      "name": "Ramesh",
      "similarity_score": 90.91,
      "match_percentage": "90.91%"
    },
    {
      "name": "Rames",
      "similarity_score": 80.0,
      "match_percentage": "80.0%"
    },
    {
      "name": "Rajesh",
      "similarity_score": 72.73,
      "match_percentage": "72.73%"
    }
  ]
}
```

#### Example 3: Find matches for "Priya"

**JavaScript (fetch)**:
```javascript
fetch('http://localhost:8000/api/v1/match-name', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    name: 'Priya',
    top_k: 5
  })
})
.then(response => response.json())
.then(data => console.log(data));
```

### Endpoint 2: Get All Names

**Endpoint**: `GET /api/v1/names`

**cURL**:
```bash
curl -X GET "http://localhost:8000/api/v1/names"
```

**Python**:
```python
import requests

response = requests.get("http://localhost:8000/api/v1/names")
print(response.json())
```

**Expected Response**:
```json
{
  "total_count": 45,
  "names": [
    "Geetha",
    "Gita",
    "Gitu",
    "Geeta",
    "Geetha Kumar",
    "Sita",
    "Seeta",
    "Seetha",
    "Sitara",
    "Sital",
    "..."
  ]
}
```

---

## Task 2: Recipe Chatbot API

### Endpoint 1: Chat with Bot

**Endpoint**: `POST /api/v1/chat`

#### Example 1: Recipe with eggs and onions

**cURL**:
```bash
curl -X POST "http://localhost:8000/api/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "I have eggs and onions"}'
```

**Python**:
```python
import requests

response = requests.post(
    "http://localhost:8000/api/v1/chat",
    json={"message": "I have eggs and onions"}
)
print(response.json())
```

**Expected Response**:
```json
{
  "user_input": "I have eggs and onions",
  "detected_ingredients": ["eggs", "onions"],
  "response": "Great! I found 2 recipe(s) using eggs, onions:\n\n1. **Scrambled Eggs with Onions and Tomatoes** (100.0% match)\n   Ingredients needed: eggs, onions, tomatoes, oil, salt, pepper\n   Instructions: Heat oil in a pan. Add chopped onions and sauté until golden. Add diced tomatoes and cook until soft. Beat eggs with salt and pepper, pour into the pan. Scramble until cooked. Serve hot.\n\n2. **Onion Omelette** (100.0% match)\n   Ingredients needed: eggs, onions, oil, salt\n   Instructions: Beat eggs with salt. Heat oil in a pan. Add chopped onions and sauté briefly. Pour beaten eggs over onions. Cook until set, flip and cook other side. Serve immediately.\n\nI recommend trying the first recipe as it matches 100.0% of your ingredients!",
  "recipes": [
    {
      "recipe_name": "Scrambled Eggs with Onions and Tomatoes",
      "ingredients": ["eggs", "onions", "tomatoes", "oil", "salt", "pepper"],
      "instructions": "Heat oil in a pan. Add chopped onions and sauté until golden. Add diced tomatoes and cook until soft. Beat eggs with salt and pepper, pour into the pan. Scramble until cooked. Serve hot.",
      "match_count": 2,
      "match_percentage": 100.0
    },
    {
      "recipe_name": "Onion Omelette",
      "ingredients": ["eggs", "onions", "oil", "salt"],
      "instructions": "Beat eggs with salt. Heat oil in a pan. Add chopped onions and sauté briefly. Pour beaten eggs over onions. Cook until set, flip and cook other side. Serve immediately.",
      "match_count": 2,
      "match_percentage": 100.0
    }
  ]
}
```

#### Example 2: Recipe with chicken and yogurt

**cURL**:
```bash
curl -X POST "http://localhost:8000/api/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "What can I make with chicken and yogurt?"}'
```

**Expected Response**:
```json
{
  "user_input": "What can I make with chicken and yogurt?",
  "detected_ingredients": ["chicken", "yogurt"],
  "response": "Great! I found 2 recipe(s) using chicken, yogurt:\n\n1. **Grilled Chicken Tandoori** (100.0% match)\n   Ingredients needed: chicken, yogurt, spices, lemon\n   Instructions: Marinate chicken in yogurt, spices, and lemon juice for 2 hours. Grill or bake at high heat until charred and cooked through. Serve with mint chutney and onion rings.\n\n2. **Chicken Curry** (66.67% match)\n   Ingredients needed: chicken, onions, tomatoes, yogurt, spices, oil\n   Instructions: Heat oil, fry onions until golden. Add tomatoes and spices. Cook chicken pieces until browned. Add yogurt and simmer until chicken is tender. Garnish and serve with rice or bread.\n\nI recommend trying the first recipe as it matches 100.0% of your ingredients!",
  "recipes": [...]
}
```

#### Example 3: Recipe with rice and vegetables

**JavaScript (fetch)**:
```javascript
fetch('http://localhost:8000/api/v1/chat', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    message: 'I have rice and vegetables'
  })
})
.then(response => response.json())
.then(data => console.log(data));
```

#### Example 4: Recipe with pasta and tomatoes

**Python**:
```python
import requests

response = requests.post(
    "http://localhost:8000/api/v1/chat",
    json={"message": "pasta and tomatoes"}
)

result = response.json()
print(f"Detected Ingredients: {result['detected_ingredients']}")
print(f"\nFound {len(result['recipes'])} recipe(s)")
for recipe in result['recipes']:
    print(f"- {recipe['recipe_name']} ({recipe['match_percentage']}% match)")
```

### Endpoint 2: Health Check

**Endpoint**: `GET /api/v1/health`

**cURL**:
```bash
curl -X GET "http://localhost:8000/api/v1/health"
```

**Expected Response**:
```json
{
  "status": "healthy",
  "services": {
    "name_matcher": "active",
    "recipe_chatbot": "active"
  }
}
```

---

## Complete Testing Script

Save this as `test_examples.py`:

```python
import requests
import json

BASE_URL = "http://localhost:8000"

def test_task1():
    """Test Task 1: Name Matching"""
    print("=" * 60)
    print("Testing Task 1: Name Matching")
    print("=" * 60)

    # Test case 1
    response = requests.post(
        f"{BASE_URL}/api/v1/match-name",
        json={"name": "Geeta", "top_k": 3}
    )
    print(f"\nQuery: Geeta")
    print(f"Best Match: {response.json()['best_match']['best_match']}")
    print(f"Score: {response.json()['best_match']['similarity_score']}")

    # Test case 2
    response = requests.post(
        f"{BASE_URL}/api/v1/match-name",
        json={"name": "Ramsh", "top_k": 3}
    )
    print(f"\nQuery: Ramsh")
    print(f"Best Match: {response.json()['best_match']['best_match']}")
    print(f"Score: {response.json()['best_match']['similarity_score']}")

def test_task2():
    """Test Task 2: Recipe Chatbot"""
    print("\n" + "=" * 60)
    print("Testing Task 2: Recipe Chatbot")
    print("=" * 60)

    # Test case 1
    response = requests.post(
        f"{BASE_URL}/api/v1/chat",
        json={"message": "I have eggs and onions"}
    )
    result = response.json()
    print(f"\nUser Input: {result['user_input']}")
    print(f"Detected Ingredients: {result['detected_ingredients']}")
    print(f"Recipes Found: {len(result['recipes'])}")

    # Test case 2
    response = requests.post(
        f"{BASE_URL}/api/v1/chat",
        json={"message": "chicken and yogurt"}
    )
    result = response.json()
    print(f"\nUser Input: {result['user_input']}")
    print(f"Detected Ingredients: {result['detected_ingredients']}")
    print(f"Recipes Found: {len(result['recipes'])}")

if __name__ == "__main__":
    print("Make sure API server is running at http://localhost:8000")
    input("Press Enter to start testing...")

    test_task1()
    test_task2()

    print("\n" + "=" * 60)
    print("Testing Complete!")
    print("=" * 60)
```

Run with:
```bash
python test_examples.py
```

---

## Using Postman

1. Open Postman
2. Create a new request
3. Set method to POST
4. Enter URL: `http://localhost:8000/api/v1/match-name`
5. Go to Body tab → Select "raw" → Select "JSON"
6. Enter:
   ```json
   {
     "name": "Geeta",
     "top_k": 5
   }
   ```
7. Click Send

---

## Interactive API Documentation

The FastAPI server provides interactive documentation at:

- **Swagger UI**: http://localhost:8000/docs
  - Interactive interface
  - Try out API calls directly
  - See request/response schemas

- **ReDoc**: http://localhost:8000/redoc
  - Alternative documentation view
  - Better for reading

---

## Error Responses

### Invalid Request
```json
{
  "detail": "Error message here"
}
```

### Server Error
```json
{
  "detail": "Error processing request: ..."
}
```

---

## Response Times

Typical response times:

- **Name Matching**: <100ms
- **Recipe Chat (first call)**: ~3-5 seconds (model loading)
- **Recipe Chat (subsequent)**: <500ms
- **Health Check**: <50ms

---

## Rate Limiting

Currently no rate limiting is implemented. For production use, consider adding:
- Rate limiting middleware
- Authentication
- Request validation

---

This guide provides all the examples you need to test the API thoroughly. For more details, visit the interactive documentation at http://localhost:8000/docs when the server is running.
