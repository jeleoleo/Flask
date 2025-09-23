from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/hello-json")
def index():
    # return {"message": "Hello, JSON!"}
    return jsonify(message="안녕안녕!") # 권장

if __name__ == "__main__":
    app.run(debug=True)
