from flask import Flask
from threading import Lock

app = Flask(__name__)
count = 0
lock = Lock()

@app.route('/')
def index():
    global count
    with lock:
        count += 1
        current_count = count
    return f"Visitor count: {current_count}"

if __name__ == '__main__':
    # Run the app on all interfaces so it is accessible externally
    app.run(host='0.0.0.0', port=5000)
