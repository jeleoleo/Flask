from flask import Flask, request, jsonify
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker
import os

app = Flask(__name__)


#################################
# db 설정
#################################
BASE_DIR = os.path.dirname(__file__)
# /Users/rubykim/Desktop/personal/OZ-coding-BE14-Flask/250924 (Day 3)/실습2

INSTANCE_DIR = os.path.join(BASE_DIR, "instance")
# /Users/rubykim/Desktop/personal/OZ-coding-BE14-Flask/250924 (Day 3)/실습2/instance

os.makedirs(INSTANCE_DIR, exist_ok=True)

DATABASE_URL = f"sqlite:///{os.path.join(INSTANCE_DIR, "todos.db")}"
engine = create_engine(
    DATABASE_URL,
    echo=True
)
# engine = create_engine("sqlite:///instance/todos.db", echo=True)

SessionLocal = sessionmaker(bind=engine)


#################################
# 모델 정의
#################################
Base = declarative_base()

class Todo(Base):
    id = Column(Integer, primary_key=True, index=True)
    task = Column(String, nullable=False)

    def __repr__(self): 
        return f"<Todo(id={self.id}, task='{self.task}')>"

Base.metadata.create_all(bind=engine)

# todos = {
#     1: "flask 공부하기",
#     2: "파이썬 공부하기",
# }



#################################
# api
#################################

# 1. 전체 목록 조회: GET
@app.route("/todos", methods=["GET"])
def get_todos():
    db = SessionLocal()
    todos = db.query(Todo).all()
    db.close()
    return jsonify([{"id": t.id, "task": t.task} for t in todos])


# 2. 특정 항목 조회: GET
@app.route("/todos/<int:todo_id>", methods=["GET"])
def get_todo(todo_id):
    db = SessionLocal()
    todo = db.query(Todo).get(todo_id)
    db.close()
    if not todo:
        return jsonify({"error": "할 일이 없습니다"}), 404
    return jsonify({"id": todo.id, "task": todo.task})


# 3. 항목 추가: POST
@app.route("/todos", methods=["POST"])
def create_todo():
    db = SessionLocal()
    data = request.get_json() # body -> json

    # todos.keys() -> max([1, 2]) -> 2 + 1 -> 3
    new_id = max(todos.keys()) + 1 if todos else 1
    # if todos:
    #     new_id = max(todos.keys()) + 1 
    # else:
    #     new_id = 1
    todos[new_id] = data["task"]
    db.close()
    return jsonify({new_id: todos[new_id]}), 201

    # 200 -> ok
    # 201 -> created: 내가 뭘 만들었다. 없는데 만들었다.
    # 204 -> no content: 뭔가 성공을 하긴 했는데 딱히 응답할거 없을때

# 4. 항목 수정: PUT, PATCH
@app.route("/todos/<int:todo_id>", methods=["PUT"])
def update_todos(todo_id):
    db = SessionLocal()
    if todo_id not in todos:
        return jsonify({"error": "할 일이 없습니다"}), 404
    data = request.get_json()
    todos[todo_id] = data["task"]
    db.close()
    return jsonify({todo_id: todos[todo_id]})


# 5. 항목 삭제: DELETE
@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todos(todo_id):
    db = SessionLocal()
    if todo_id not in todos:
        return jsonify({"error": "할 일을 찾을 수 없습니다"}), 404
    deleted = todos.pop(todo_id)
    db.close()
    return jsonify({"deleted": "삭제 완료!"})


if __name__ == '__main__':
    app.run(debug=True)
