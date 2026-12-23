import os
import redis
from flask import Flask

app = Flask(__name__)

redis_host = os.getenv('REDIS_HOST', 'redis')
redis_port = int(os.getenv('REDIS_PORT', 6379))
cache = redis.Redis(host=redis_host, port=redis_port)

@app.route('/')
def home():
    visits = cache.incr('visits')
    return f'Welcome to the Coderco Container Challenge for Sam Olatunji!<br>Number of visits: {visits}'

@app.route('/count')
def count():
    visits = cache.incr('visits')
    return f'this page has been visited {visits} times.'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)