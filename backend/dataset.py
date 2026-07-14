import random
import uuid

# Predefined categories for articles
CATEGORIES = ["Technology", "Sports", "Politics", "Entertainment", "Science", "Business", "Health", "Gaming"]

def generate_mock_articles(num_articles=500):
    articles = []
    for i in range(num_articles):
        articles.append({
            "id": f"art_{i}",
            "title": f"Mock Article {i} about {random.choice(CATEGORIES)}",
            "category": random.choice(CATEGORIES),
            "content": f"This is the content of article {i}.",
            "popularity": random.randint(1, 100)
        })
    return articles

def generate_random_users(num_users, start_id=1):
    users = []
    for i in range(num_users):
        prefs = random.sample(CATEGORIES, k=random.randint(1, 3))
        users.append({
            "id": f"user_{start_id + i}",
            "name": f"AutoUser {start_id + i}",
            "preferences": prefs
        })
    return users

# Global in-memory dataset
class Dataset:
    def __init__(self):
        self.articles = generate_mock_articles(1000)
        self.users = []

    def set_users(self, custom_users, total_users=20):
        """
        Accepts a list of custom users.
        Generates the remaining users up to `total_users`.
        """
        self.users = []
        # Add custom users
        for idx, u in enumerate(custom_users):
            self.users.append({
                "id": f"user_custom_{idx+1}",
                "name": u.get("name", f"Custom User {idx+1}"),
                "preferences": u.get("preferences", [])
            })
        
        # Generate remaining
        remaining = total_users - len(custom_users)
        if remaining > 0:
            auto_users = generate_random_users(remaining, start_id=len(custom_users)+1)
            self.users.extend(auto_users)
        
        return self.users

db = Dataset()
