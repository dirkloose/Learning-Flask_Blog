import json
import os
from pathlib import Path

from flask import Flask, abort, render_template, redirect, request, url_for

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
        f.write("\n")


def find_post(posts, post_id):
    """Return the post with the given id, or None if there is none."""
    return next((post for post in posts if post["id"] == post_id), None)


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


@app.route('/delete/<int:post_id>', methods=['POST'])
def delete(post_id):
    blog_posts = load_posts()
    remaining = [post for post in blog_posts if post["id"] != post_id]
    if len(remaining) == len(blog_posts):
        abort(404)
    save_posts(remaining)
    return redirect(url_for('index'))


@app.route('/update/<int:post_id>', methods=['GET', 'POST'])
def update(post_id):
    blog_posts = load_posts()
    post = find_post(blog_posts, post_id)
    if post is None:
        abort(404)

    if request.method == 'POST':
        post["author"] = request.form["author"].strip()
        post["title"] = request.form["title"].strip()
        post["content"] = request.form["content"].strip()
        save_posts(blog_posts)
        return redirect(url_for('index'))

    return render_template('update.html', post=post)


@app.route('/like/<int:id>')
def like(id):
    blog_posts = load_posts()
    post = find_post(blog_posts, id)
    if post is None:
        abort(404)

    post["likes"] = post.get("likes", 0) + 1
    save_posts(blog_posts)
    # Jump back to the liked post instead of the top of the page
    return redirect(url_for('index', _anchor=f"post-{id}"))


if __name__ == '__main__':
    # Port 5000 is the Flask default and what Codio expects.
    # Override it locally with e.g. PORT=8080 (macOS often uses 5000 for AirPlay).
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
