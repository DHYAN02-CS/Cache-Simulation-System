import time
import json
import urllib.request

BASE = 'http://127.0.0.1:8000'

def get(path):
    with urllib.request.urlopen(BASE + path) as r:
        return json.load(r)


def post(path, data):
    data_bytes = json.dumps(data).encode('utf-8')
    req = urllib.request.Request(BASE + path, data=data_bytes, headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(req) as r:
        return json.load(r)

if __name__ == '__main__':
    time.sleep(1)
    print('GET /categories')
    print(get('/categories'))

    print('\nPOST /setup')
    setup = post('/setup', {'custom_users': [], 'cache_capacity': 3})
    print(setup)

    print('\nGET /users')
    users = get('/users')
    print(users[:3])

    if users:
        user_id = users[0]['id']
        print(f'\nGET /feed/{user_id}?use_index=true')
        feed = get(f'/feed/{user_id}?use_index=true')
        print(list(feed.keys()))

    print('\nGET /benchmark')
    print(get('/benchmark'))
