from flask import Flask
from flask_sock import Sock

app = Flask(__name__)
sock = Sock(app)

@sock.route("/ws")
def websocket(ws): # 입력한 문장 그대로 출력
    while True: # 영원히 돌려주세요
        data = ws.receive() # 입력한 메시지 받기
        if data is None:
            break
        print(f"받은 메시지: {data}") # 터미널, 즉 이 main.py를 실행할 때 나오는 일종의 로그
        ws.send(f"실시간 전송: {data}") # 실시간으로 메시지 돌아오는거 확인하는 코드 - 다시 클라이언트에게 보내주는 메시지


if __name__ == "__main__":
    app.run(debug=True)