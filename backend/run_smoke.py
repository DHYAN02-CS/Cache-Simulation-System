from backend.dataset import db, CATEGORIES
from backend.algorithms import ArticleIndex, generate_feed_linear, generate_feed_indexed, LRUCache

def main():
    print('Categories count:', len(CATEGORIES))
    # Initialize users
    users = db.set_users([], total_users=3)
    print('Users created:', len(users))

    # Build index and generate feeds
    idx = ArticleIndex(db.articles)
    user = users[0]
    print('User prefs:', user['preferences'])
    feed_idx = generate_feed_indexed(user, idx)
    feed_lin = generate_feed_linear(user, db.articles)
    print('Indexed feed length:', len(feed_idx))
    print('Linear feed length:', len(feed_lin))

    # Test cache
    cache = LRUCache(capacity=2)
    cache.put(user['id'], feed_idx)
    cached = cache.get(user['id'])
    print('Cache hit length:', len(cached) if cached is not None else 0)

if __name__ == '__main__':
    main()
