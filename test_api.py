"""
API Testing Script
Tests all endpoints of the FastAPI backend
"""

import requests
import json
import time


class APITester:
    """Test the FastAPI endpoints"""

    def __init__(self, base_url="http://localhost:8000"):
        self.base_url = base_url

    def print_header(self, text):
        """Print formatted header"""
        print("\n" + "=" * 70)
        print(text.center(70))
        print("=" * 70)

    def print_separator(self):
        """Print separator line"""
        print("-" * 70)

    def test_root(self):
        """Test root endpoint"""
        self.print_header("Testing Root Endpoint")

        try:
            response = requests.get(f"{self.base_url}/")
            print(f"Status Code: {response.status_code}")
            print(f"Response: {json.dumps(response.json(), indent=2)}")
            return response.status_code == 200
        except Exception as e:
            print(f"Error: {e}")
            return False

    def test_task1_match_name(self):
        """Test Task 1: Name matching endpoint"""
        self.print_header("Testing Task 1: Name Matching")

        test_names = ["Geeta", "Ramsh", "Priya"]

        for name in test_names:
            print(f"\nTesting with name: '{name}'")
            self.print_separator()

            try:
                payload = {
                    "name": name,
                    "top_k": 5
                }

                response = requests.post(
                    f"{self.base_url}/api/v1/match-name",
                    json=payload
                )

                print(f"Status Code: {response.status_code}")

                if response.status_code == 200:
                    data = response.json()
                    print(f"\nQuery: {data['query']}")
                    print(f"Best Match: {data['best_match']['best_match']} (Score: {data['best_match']['similarity_score']})")
                    print(f"\nTop Matches:")
                    for i, match in enumerate(data['all_matches'], 1):
                        print(f"  {i}. {match['name']:25} Score: {match['similarity_score']}%")
                else:
                    print(f"Error: {response.text}")

            except Exception as e:
                print(f"Error: {e}")

    def test_task1_get_names(self):
        """Test getting all names"""
        self.print_header("Testing Task 1: Get All Names")

        try:
            response = requests.get(f"{self.base_url}/api/v1/names")
            print(f"Status Code: {response.status_code}")

            if response.status_code == 200:
                data = response.json()
                print(f"\nTotal names in database: {data['total_count']}")
                print(f"First 10 names: {data['names'][:10]}")
            else:
                print(f"Error: {response.text}")

        except Exception as e:
            print(f"Error: {e}")

    def test_task2_chat(self):
        """Test Task 2: Recipe chatbot endpoint"""
        self.print_header("Testing Task 2: Recipe Chatbot")

        test_messages = [
            "I have eggs and onions",
            "What can I make with chicken and yogurt?",
            "I have rice and vegetables"
        ]

        for message in test_messages:
            print(f"\nUser Message: '{message}'")
            self.print_separator()

            try:
                payload = {
                    "message": message
                }

                response = requests.post(
                    f"{self.base_url}/api/v1/chat",
                    json=payload
                )

                print(f"Status Code: {response.status_code}")

                if response.status_code == 200:
                    data = response.json()
                    print(f"\nDetected Ingredients: {data['detected_ingredients']}")
                    print(f"\nChatbot Response:")
                    print(data['response'])

                    if data['recipes']:
                        print(f"\nFound {len(data['recipes'])} recipe(s)")
                else:
                    print(f"Error: {response.text}")

                time.sleep(1)  # Small delay between requests

            except Exception as e:
                print(f"Error: {e}")

    def test_health(self):
        """Test health check endpoint"""
        self.print_header("Testing Health Check")

        try:
            response = requests.get(f"{self.base_url}/api/v1/health")
            print(f"Status Code: {response.status_code}")
            print(f"Response: {json.dumps(response.json(), indent=2)}")
            return response.status_code == 200
        except Exception as e:
            print(f"Error: {e}")
            return False

    def run_all_tests(self):
        """Run all tests"""
        self.print_header("API TESTING SUITE")
        print("\nMake sure the API server is running on http://localhost:8000")
        print("Start server with: python main_api.py")
        input("\nPress Enter to start testing...")

        # Test all endpoints
        self.test_root()
        self.test_task1_match_name()
        self.test_task1_get_names()
        self.test_task2_chat()
        self.test_health()

        self.print_header("Testing Complete")


if __name__ == "__main__":
    tester = APITester()
    tester.run_all_tests()
