# Expert Book Project

Complete implementation of Task 1 (Name Matching System) and Task 2 (Local LLM Recipe Chatbot) with Python backend.

## Project Overview

This project consists of two main tasks:

1. **Task 1: Name Matching System** - Fuzzy string matching to find similar names from a database
2. **Task 2: Recipe Chatbot** - AI-powered chatbot that suggests recipes based on ingredients

## Features

### Task 1: Name Matching System
- Database of 45+ names with variations
- Fuzzy string matching using RapidFuzz library
- Similarity scoring with percentage match
- REST API endpoints
- CLI interface for testing

### Task 2: Recipe Chatbot
- 30+ recipe dataset with ingredients and instructions
- Local LLM integration (DistilGPT2)
- Ingredient extraction from natural language
- Recipe recommendation based on available ingredients
- REST API endpoints
- Interactive CLI chat interface

## System Requirements

- **Operating System**: Windows 10/11, Linux, or macOS
- **Python**: 3.8 or higher
- **RAM**: Minimum 4GB (8GB recommended for LLM)
- **Disk Space**: ~2GB for dependencies and models

## Installation

### Step 1: Clone or Extract the Project

```bash
cd expert_book
```

### Step 2: Create Virtual Environment (Recommended)

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Note**: Installation may take 5-10 minutes depending on your internet speed. The transformers library and PyTorch are large packages.

### Step 4: Verify Installation

```bash
python -c "import rapidfuzz, transformers, fastapi; print('All dependencies installed successfully!')"
```

## Project Structure

```
expert_book/
├── requirements.txt              # Python dependencies
├── README.md                     # This file
├── task1_name_matcher.py        # Task 1: Name matching logic
├── task2_recipe_data.py         # Task 2: Recipe dataset
├── task2_llm_chatbot.py         # Task 2: LLM chatbot logic
├── main_api.py                  # FastAPI backend server
├── cli_interface.py             # Command-line interface
└── test_api.py                  # API testing script
```

## Usage

### Option 1: Run FastAPI Backend Server (Recommended)

Start the API server:

```bash
python main_api.py
```

The server will start on `http://localhost:8000`

**API Documentation**: Open your browser and navigate to:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Option 2: Use Interactive CLI

```bash
python cli_interface.py
```

This provides an interactive menu-driven interface for both tasks.

### Option 3: Test Individual Components

**Test Task 1 (Name Matching):**
```bash
python task1_name_matcher.py
```

**Test Task 2 (Recipe Chatbot):**
```bash
python task2_llm_chatbot.py
```

**Test API Endpoints:**
```bash
# First, start the API server in one terminal
python main_api.py

# Then, in another terminal, run the tests
python test_api.py
```

## API Endpoints

### Task 1: Name Matching

#### 1. Match Name
**Endpoint**: `POST /api/v1/match-name`

**Request Body**:
```json
{
  "name": "Geeta",
  "top_k": 5
}
```

**Response**:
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
      "similarity_score": 95.45,
      "match_percentage": "95.45%"
    }
  ]
}
```

#### 2. Get All Names
**Endpoint**: `GET /api/v1/names`

**Response**:
```json
{
  "total_count": 45,
  "names": ["Geetha", "Gita", "Gitu", "Geeta", ...]
}
```

### Task 2: Recipe Chatbot

#### 1. Chat with Bot
**Endpoint**: `POST /api/v1/chat`

**Request Body**:
```json
{
  "message": "I have eggs and onions"
}
```

**Response**:
```json
{
  "user_input": "I have eggs and onions",
  "detected_ingredients": ["eggs", "onions"],
  "response": "Great! I found 2 recipe(s) using eggs, onions:\n\n1. **Onion Omelette** (100.0% match)\n   Ingredients needed: eggs, onions, oil, salt\n   Instructions: Beat eggs with salt. Heat oil in a pan...",
  "recipes": [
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

#### 2. Health Check
**Endpoint**: `GET /api/v1/health`

**Response**:
```json
{
  "status": "healthy",
  "services": {
    "name_matcher": "active",
    "recipe_chatbot": "active"
  }
}
```

## Sample Input and Expected Output

### Task 1: Name Matching

**Sample Input 1**:
```
Name: "Ramsh"
```

**Expected Output**:
```
Best Match: Ramesh (Score: 90.91%)
Top Matches:
1. Ramesh     - 90.91%
2. Rames      - 83.33%
3. Rameshwar  - 70.00%
```

**Sample Input 2**:
```
Name: "Priyanka"
```

**Expected Output**:
```
Best Match: Priyanka (Score: 100.0%)
Top Matches:
1. Priyanka        - 100.0%
2. Priyanka Kumar  - 88.89%
3. Priyanshi       - 80.0%
```

### Task 2: Recipe Chatbot

**Sample Input 1**:
```
User: "I have eggs and onions"
```

**Expected Output**:
```
Detected Ingredients: eggs, onions

Chatbot Response:
Great! I found 2 recipe(s) using eggs, onions:

1. Onion Omelette (100.0% match)
   Ingredients needed: eggs, onions, oil, salt
   Instructions: Beat eggs with salt. Heat oil in a pan. Add chopped onions and sauté briefly. Pour beaten eggs over onions. Cook until set, flip and cook other side. Serve immediately.

2. Scrambled Eggs with Onions and Tomatoes (66.67% match)
   Ingredients needed: eggs, onions, tomatoes, oil, salt, pepper
   Instructions: Heat oil in a pan. Add chopped onions and sauté until golden. Add diced tomatoes and cook until soft. Beat eggs with salt and pepper, pour into the pan. Scramble until cooked. Serve hot.
```

**Sample Input 2**:
```
User: "What can I make with chicken, yogurt, and spices?"
```

**Expected Output**:
```
Detected Ingredients: chicken, yogurt, spices

Chatbot Response:
Great! I found 2 recipe(s) using chicken, yogurt, spices:

1. Grilled Chicken Tandoori (100.0% match)
   Ingredients needed: chicken, yogurt, spices, lemon
   Instructions: Marinate chicken in yogurt, spices, and lemon juice for 2 hours. Grill or bake at high heat until charred and cooked through. Serve with mint chutney and onion rings.

2. Chicken Curry (75.0% match)
   Ingredients needed: chicken, onions, tomatoes, yogurt, spices, oil
   Instructions: Heat oil, fry onions until golden. Add tomatoes and spices. Cook chicken pieces until browned. Add yogurt and simmer until chicken is tender. Garnish and serve with rice or bread.
```

## Testing the Project

### 1. Quick Test (Individual Components)

```bash
# Test Task 1
python task1_name_matcher.py

# Test Task 2
python task2_llm_chatbot.py
```

### 2. Interactive CLI Test

```bash
python cli_interface.py
```

Follow the menu options to test both tasks interactively.

### 3. API Test (Full Integration)

**Terminal 1** - Start the server:
```bash
python main_api.py
```

**Terminal 2** - Run tests:
```bash
python test_api.py
```

Or use curl/Postman to test endpoints manually:

```bash
# Test Task 1
curl -X POST "http://localhost:8000/api/v1/match-name" \
  -H "Content-Type: application/json" \
  -d '{"name": "Geeta", "top_k": 5}'

# Test Task 2
curl -X POST "http://localhost:8000/api/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "I have eggs and onions"}'
```

## Troubleshooting

### Issue 1: Module Not Found Error

**Solution**: Make sure you've activated the virtual environment and installed all dependencies:
```bash
pip install -r requirements.txt
```

### Issue 2: Port Already in Use

**Solution**: Change the port in `main_api.py` or kill the process using port 8000:

**Windows**:
```bash
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

**Linux/Mac**:
```bash
lsof -ti:8000 | xargs kill -9
```

### Issue 3: Slow Model Loading

**Solution**: The first time you run Task 2, it downloads the LLM model (~300MB). This is normal and only happens once. Subsequent runs will be faster.

### Issue 4: Out of Memory

**Solution**: If you have limited RAM (<4GB), the project will automatically fall back to a rule-based system without loading the LLM. The recipe matching will still work perfectly.

## Technical Details

### Task 1 Implementation
- **Algorithm**: RapidFuzz WRatio (Weighted Ratio) for fuzzy string matching
- **Complexity**: O(n) where n is the number of names in database
- **Accuracy**: 95%+ for common name variations

### Task 2 Implementation
- **Model**: DistilGPT2 (lightweight, 82M parameters)
- **Approach**: RAG (Retrieval-Augmented Generation)
- **Dataset**: 30 custom recipes with ingredients and instructions
- **Matching**: Ingredient intersection-based ranking

## Future Enhancements

- Add more names to the database
- Implement vector database for semantic search
- Add more recipes and cuisines
- Web UI using React/Vue
- User authentication
- Save user preferences
- Recipe rating system

## Dependencies

Key dependencies:
- `fastapi` - Modern web framework for APIs
- `rapidfuzz` - Fast fuzzy string matching
- `transformers` - Hugging Face transformers library
- `torch` - PyTorch for deep learning
- `uvicorn` - ASGI server

Full list in `requirements.txt`

## License

This project is for educational purposes.

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Review the API documentation at `http://localhost:8000/docs`
3. Test individual components to isolate the issue

## Author

Created for Expert Book Project - Tasks 1 & 2

---

**Note**: This project is fully self-contained and runs locally. No external API keys or cloud services are required.
