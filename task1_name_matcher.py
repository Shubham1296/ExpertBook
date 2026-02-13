"""
Task 1: Name Matching System
Uses RapidFuzz for efficient fuzzy string matching
"""

from rapidfuzz import fuzz, process
from typing import List, Dict, Tuple


class NameMatcher:
    """Name matching system using fuzzy string matching"""

    def __init__(self):
        # Dataset of 30+ similar names
        self.names_database = [
            "Geetha", "Gita", "Gitu", "Geeta", "Geetha Kumar",
            "Sita", "Seeta", "Seetha", "Sitara", "Sital",
            "Ramesh", "Rameshwar", "Rameshwaram", "Rameshkumar", "Rames",
            "Suresh", "Suressh", "Sureshkumar", "Suresha", "Sureshwar",
            "Mahesh", "Maheshwar", "Maheshkumar", "Maheshwari", "Mahes",
            "Rajesh", "Rajeshwar", "Rajeshkumar", "Rajessh", "Rajes",
            "Priya", "Priyanka", "Priyanshi", "Priyam", "Priyanka Kumar",
            "Amit", "Amith", "Amitabh", "Amitesh", "Amita",
            "Vijay", "Vijaya", "Vijaykumar", "Vijayakumar", "Vijayan",
            "Krishna", "Krishnan", "Krishnakumar", "Krishnamurthy", "Kris"
        ]

    def find_matches(self, query_name: str, top_k: int = 5) -> List[Dict[str, any]]:
        """
        Find the most similar names from the database

        Args:
            query_name: The name to search for
            top_k: Number of top matches to return

        Returns:
            List of dictionaries containing matched names and scores
        """
        # Get matches using different similarity algorithms
        matches = process.extract(
            query_name,
            self.names_database,
            scorer=fuzz.WRatio,  # Weighted Ratio for better matching
            limit=top_k
        )

        # Format results
        results = []
        for name, score, _ in matches:
            results.append({
                "name": name,
                "similarity_score": round(score, 2),
                "match_percentage": f"{round(score, 2)}%"
            })

        return results

    def get_best_match(self, query_name: str) -> Dict[str, any]:
        """Get the single best matching name"""
        best_match = process.extractOne(
            query_name,
            self.names_database,
            scorer=fuzz.WRatio
        )

        if best_match:
            name, score, _ = best_match
            return {
                "query": query_name,
                "best_match": name,
                "similarity_score": round(score, 2),
                "match_percentage": f"{round(score, 2)}%"
            }

        return {
            "query": query_name,
            "best_match": None,
            "similarity_score": 0.0,
            "match_percentage": "0.0%"
        }

    def get_all_names(self) -> List[str]:
        """Return all names in the database"""
        return self.names_database


# Test function
def test_name_matcher():
    """Test the name matcher with sample queries"""
    matcher = NameMatcher()

    test_queries = ["Geeta", "Ramsh", "Priyanka", "Vijay Kumar"]

    print("=" * 60)
    print("NAME MATCHING SYSTEM - TEST RESULTS")
    print("=" * 60)

    for query in test_queries:
        print(f"\nQuery: '{query}'")
        print("-" * 60)

        # Get best match
        best = matcher.get_best_match(query)
        print(f"Best Match: {best['best_match']} (Score: {best['similarity_score']})")

        # Get top 5 matches
        print("\nTop 5 Similar Names:")
        matches = matcher.find_matches(query, top_k=5)
        for i, match in enumerate(matches, 1):
            print(f"  {i}. {match['name']:20} - Score: {match['similarity_score']}%")


if __name__ == "__main__":
    test_name_matcher()
