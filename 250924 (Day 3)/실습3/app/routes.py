from flask import request, jsonify, Blueprint
from .models import SessionLocal, Todo

todo_bp = Blueprint("todo", __name__)

#################################
# api
#################################

# 1. 전체 목록 조회: GET
@todo_bp.route("/todos", methods=["GET"])
def get_todos():
    db = SessionLocal()
    todos = db.query(Todo).all()
    db.close()
    return jsonify([{"id": t.id, "task": t.task} for t in todos])


# 2. 특정 항목 조회: GET
@todo_bp.route("/todos/<int:todo_id>", methods=["GET"])
def get_todo(todo_id):
    db = SessionLocal()
    todo = db.query(Todo).get(todo_id)
    db.close()
    if not todo:
        return jsonify({"error": "할 일이 없습니다"}), 404
    return jsonify({"id": todo.id, "task": todo.task})


# 3. 항목 추가: POST
@todo_bp.route("/todos", methods=["POST"])
def create_todo():
    data = request.get_json()
    db = SessionLocal()

    # 데이터 삽입
    new_todo = Todo(task=data["task"])
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo) # commit 이후로 자동 생성된 id 불러오기 위해 세팅
    db.close()
    return jsonify({"id": new_todo.id, "task": new_todo.task}), 201


# 4. 항목 수정: PUT, PATCH
@todo_bp.route("/todos/<int:todo_id>", methods=["PUT"])
def update_todos(todo_id):
    data = request.get_json()
    db = SessionLocal()

    # db에서 항목 찾기
    todo = db.query(Todo).get(todo_id)
    if not todo: # 못찾으면 db닫고 404 반환
        db.close()
        return jsonify({"error": "할 일이 없습니다"}), 404

    # 데이터가 있으면 업데이트
    todo.task = data["task"]
    db.commit()

    # 업데이트 된 정보
    updated = {"id": todo.id, "task": todo.task}
    db.close()
    return jsonify(updated)


# 5. 항목 삭제: DELETE
@todo_bp.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todos(todo_id):
    db = SessionLocal()

    # db에서 항목 찾기
    todo = db.query(Todo).get(todo_id)
    if not todo: # 데이터가 없으면 바로 db close
        db.close()
        return jsonify({"error": "할 일을 찾을 수 없습니다"}), 404

    # 데이터 삭제
    db.delete(todo)
    db.commit()
    db.close()
    return jsonify({"deleted": "삭제 완료!"})
