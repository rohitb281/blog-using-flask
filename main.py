from flask import Flask, render_template
import requests

app = Flask(__name__)

response = requests.get("https://api.npoint.io/674f5423f73deab1e9a7")
posts = response.json()



@app.route('/')
def get_all_posts():
    return render_template("index.html", posts=posts)

@app.route('/post/<int:id>')
def post(id):
    our_post = None
    for post in posts:
        if post['id'] == id:
            our_post = post
            break
    return render_template("post.html", post=our_post)

@app.route('/about')
def about_page():
    return render_template("about.html")

@app.route('/contact')
def contact_page():
    return render_template("contact.html")


if __name__ == "__main__":
    app.run(debug=True)