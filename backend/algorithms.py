from collections import OrderedDict
import time

class ArticleIndex:
    """
    Input Enhancement: Pre-processes articles into a hash map indexed by category.
    Space-Time Tradeoff: Uses O(N) extra space to achieve O(1) lookup time per category.
    """
    def __init__(self, articles):
        self.index = {}
        for article in articles:
            cat = article['category']
            if cat not in self.index:
                self.index[cat] = []
            self.index[cat].append(article)
            
        # Sort each category by popularity descending for better recommendations
        for cat in self.index:
            self.index[cat].sort(key=lambda x: x['popularity'], reverse=True)

    def get_articles_by_category(self, category, limit=5):
        return self.index.get(category, [])[:limit]

class LRUCache:
    """
    LRU Page Replacement: Fixed-size cache using OrderedDict.
    """
    def __init__(self, capacity: int):
        self.cache = OrderedDict()
        self.capacity = capacity
        self.hits = 0
        self.misses = 0

    def get(self, key: str):
        if key not in self.cache:
            self.misses += 1
            return None
        self.hits += 1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: str, value: any):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            # Pop the first item (least recently used)
            self.cache.popitem(last=False)

    def get_stats(self):
        total = self.hits + self.misses
        hit_ratio = (self.hits / total) if total > 0 else 0
        return {
            "hits": self.hits,
            "misses": self.misses,
            "hit_ratio": hit_ratio,
            "capacity": self.capacity,
            "current_size": len(self.cache),
            "cached_keys": list(self.cache.keys())
        }

    def clear(self):
        self.cache.clear()
        self.hits = 0
        self.misses = 0

# Core Feed Generation Functions
def generate_feed_linear(user, articles, limit_per_cat=5):
    """
    O(N) search through all articles to find matching categories.
    """
    feed = []
    for cat in user['preferences']:
        cat_articles = []
        for article in articles:
            if article['category'] == cat:
                cat_articles.append(article)
        # Sort and take top
        cat_articles.sort(key=lambda x: x['popularity'], reverse=True)
        feed.extend(cat_articles[:limit_per_cat])
    return feed

def generate_feed_indexed(user, article_index, limit_per_cat=5):
    """
    O(1) lookup using the pre-processed hash index.
    """
    feed = []
    for cat in user['preferences']:
        feed.extend(article_index.get_articles_by_category(cat, limit=limit_per_cat))
    return feed
