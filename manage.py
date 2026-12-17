from application import create_app, db
from application.models import Todo

app = create_app("production")
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        print("SQLite ready:", Todo.query.count(), "tasks")
