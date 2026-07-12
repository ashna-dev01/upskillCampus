from flask import Flask,render_template, request, redirect,url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
db = SQLAlchemy(app)

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    content = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
@app.route('/')
def home():
    posts = Post.query.all()
    print(posts)
    for post in posts:
        print(post.title, post.created_at)
    return render_template('index.html', posts=posts)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

with app.app_context():
    db.create_all()

@app.route('/add', methods=['GET', 'POST'])
def add_post():

    if request.method == 'POST':

        title = request.form['title']
        content = request.form['content']

        new_post = Post(
            title=title,
            content=content
        )

        db.session.add(new_post)
        db.session.commit()

        return redirect(url_for('home'))

    return render_template('add_post.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_post(id):

    post = Post.query.get_or_404(id)

    if request.method == 'POST':

        post.title = request.form['title']
        post.content = request.form['content']

        db.session.commit()

        return redirect(url_for('home'))

    return render_template('edit_post.html', post=post)

@app.route('/delete/<int:id>')
def delete_post(id):

    post = Post.query.get_or_404(id)

    db.session.delete(post)
    db.session.commit()

    return redirect(url_for('home'))

@app.route('/post/<int:id>')
def view_post(id):

    post = Post.query.get_or_404(id)

    return render_template('post.html', post=post)


if __name__ == "__main__":
    app.run(debug=True)