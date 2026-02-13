# Quick Start Guide

This guide will get you up and running in 5 minutes!

## Prerequisites

- Python 3.8 or higher installed
- Internet connection (for downloading dependencies)

## Installation & Setup

### On Windows:

1. Open Command Prompt or PowerShell
2. Navigate to the project folder:
   ```cmd
   cd path\to\expert_book
   ```
3. Run the setup script:
   ```cmd
   setup.bat
   ```

### On Linux/Mac:

1. Open Terminal
2. Navigate to the project folder:
   ```bash
   cd path/to/expert_book
   ```
3. Make scripts executable and run setup:
   ```bash
   chmod +x *.sh
   bash setup.sh
   ```

**Note**: Setup takes 3-5 minutes. It creates a virtual environment and installs all dependencies.

## Running the Project

### Option 1: API Server (Recommended)

**Windows:**
```cmd
run_server.bat
```

**Linux/Mac:**
```bash
bash run_server.sh
```

Then open your browser and go to:
- API Docs: http://localhost:8000/docs
- Test the endpoints using the interactive Swagger UI

### Option 2: Interactive CLI

**Windows:**
```cmd
run_cli.bat
```

**Linux/Mac:**
```bash
bash run_cli.sh
```

Follow the on-screen menu to test both tasks.

## Quick Test

### Test Task 1: Name Matching

If using API server, open browser to http://localhost:8000/docs and try:

**Endpoint**: POST `/api/v1/match-name`

**Body**:
```json
{
  "name": "Geeta",
  "top_k": 5
}
```

### Test Task 2: Recipe Chatbot

**Endpoint**: POST `/api/v1/chat`

**Body**:
```json
{
  "message": "I have eggs and onions"
}
```

## Manual Testing (Without Running Server)

You can test individual components directly:

**Activate virtual environment first:**

Windows:
```cmd
venv\Scripts\activate
```

Linux/Mac:
```bash
source venv/bin/activate
```

**Then run:**

```bash
# Test Task 1
python task1_name_matcher.py

# Test Task 2
python task2_llm_chatbot.py
```

## Common Issues

### Issue: "Python not found"
**Solution**: Install Python 3.8+ from python.org

### Issue: "pip install fails"
**Solution**: Upgrade pip first:
```bash
python -m pip install --upgrade pip
```

### Issue: "Module not found"
**Solution**: Make sure virtual environment is activated and run:
```bash
pip install -r requirements.txt
```

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Explore the API documentation at http://localhost:8000/docs
- Test using `test_api.py` script
- Modify the recipe database in `task2_recipe_data.py`
- Add more names to `task1_name_matcher.py`

## Support

If you encounter any issues:
1. Check this guide
2. Read the [README.md](README.md) Troubleshooting section
3. Verify all dependencies are installed: `pip list`

---

Happy coding!
