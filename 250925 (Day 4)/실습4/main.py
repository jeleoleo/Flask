from flask import Flask, render_template
from flask_sock import Sock

app = Flask(__name__)
sock = Sock(app)

@app.route("/")
def index():
    return render_template("sentiment.html")


@sock.route("/ws")
def websocket(ws):
    while True:
        data = ws.receive()
        if data is None: # 연결 종료
            break

        # 감정 분석
        pos = ["love", "행복"] # 긍정적
        neg = ["sad", "슬픔"] # 부정적

        # for word in pos # 특정 그룹에서 특정 단어 찾고
        # word in data # 우리가 입력한 데이터에서 특정 단어가 있는지 확인
        if any(word in data.lower() for word in pos): # 긍정이 들어가 있다면
            sentiment = "긍정!!"
        elif any(word in data.lower() for word in neg):  # 부정이 들어가 있다면
            sentiment = "부정!!"
        else:
            sentiment = "중립!!"

        ws.send(sentiment)
        


if __name__ == "__main__":
    app.run(debug=True)
