from flask import Flask, render_template, request, redirect
from config import Config

from database import db
from database.todo import Todo   # now this will NOT cause a circular import

app = Flask(__name__)
app.config.from_object(Config)

# Initialize the db with the app
db.init_app(app)


@app.route("/")
def index():
    todos = Todo.query.all()
    return render_template("index.html", todos=todos)


@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title")
    new_todo = Todo(title=title)
    db.session.add(new_todo)
    db.session.commit()
    return redirect("/")


@app.route("/toggle/<int:id>")
def toggle(id):
    todo = Todo.query.get_or_404(id)
    todo.completed = not todo.completed
    db.session.commit()
    return redirect("/")


@app.route("/update/<int:id>", methods=["GET", "POST"])
def update(id):
    todo = Todo.query.get_or_404(id)
    if request.method == "POST":
        todo.title = request.form.get("title")
        db.session.commit()
        return redirect("/")
    return render_template("update.html", todo=todo)


@app.route("/delete/<int:id>")
def delete(id):
    todo = Todo.query.get_or_404(id)
    db.session.delete(todo)
    db.session.commit()
    return redirect("/")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
