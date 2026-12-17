import json
from pathlib import Path

from flask import Flask, render_template, redirect, request, url_for

app = Flask(__name__)

POSTS_FILE = Path(__file__).parent / "posts.json"


def load_posts():
    """Read all posts from the JSON file. Returns an empty list if it does not exist yet."""
    if not POSTS_FILE.exists():
        return []
    with POSTS_FILE.open(encoding="utf-8") as f:
        return json.load(f)


def save_posts(posts):
    """Write all posts to the JSON file."""
    with POSTS_FILE.open("w", encoding="utf-8") as f:
        json.dump(posts, f, indent=4, ensure_ascii=False)


@app.route('/')
def index():
    return render_template('index.html', posts=load_posts())


@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        blog_posts = load_posts()
        new_id = max((post["id"] for post in blog_posts), default=0) + 1
        blog_posts.append({
            "id": new_id,
            "author": request.form["author"].strip(),
            "title": request.form["title"].strip(),
            "content": request.form["content"].strip(),
        })
        save_posts(blog_posts)
        return redirect(url_for('index'))
    return render_template('add.html')


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8080, debug=True)
