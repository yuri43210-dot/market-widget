from flask import Flask, jsonify, render_template, make_response
from datetime import datetime
import os

app = Flask(__name__)


def get_sample_market_data():
    return {
        "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "market_status": "장중",
        "delay_label": "10분 지연 데이터",
        "global_base_text": "현재시간 증감 기준",
        "footer_note": "본 위젯은 정보 제공용이며, 실제 투자 판단은 본인 책임입니다.",
        "markets": [
            {
                "name": "코스피",
                "value": 2540.33,
                "change": 18.73,
                "change_pct": 0.74,
                "participants": {
                    "개인": -10502,
                    "외국인": -1596,
                    "기관": 12097,
                    "프로그램": -1449
                },
                "breadth": {
                    "상한": 2,
                    "상승": 653,
                    "보합": 51,
                    "하락": 214,
                    "하한": 0
                }
            },
            {
                "name": "코스닥",
                "value": 872.36,
                "change": -6.38,
                "change_pct": -0.73,
                "participants": {
                    "개인": 4266,
                    "외국인": 868,
                    "기관": -5134,
                    "프로그램": -1004
                },
                "breadth": {
                    "상한": 8,
                    "상승": 562,
                    "보합": 69,
                    "하락": 700,
                    "하한": 0
                }
            },
            {
                "name": "KOSPI 200",
                "value": 338.84,
                "change": 2.52,
                "change_pct": 0.75,
                "participants": {
                    "개인": -11658,
                    "외국인": 213,
                    "기관": 11445,
                    "베이시스": 0.36
                },
                "breadth": {}
            }
        ],
        "global_markets": [
            {"name": "S&P 500", "value": 6583, "change_pct": 0.11},
            {"name": "나스닥", "value": 21879, "change_pct": 0.18},
            {"name": "다우존스", "value": 46505, "change_pct": -0.13},
            {"name": "반도체", "value": 7833, "change_pct": 0.40},
            {"name": "독일", "value": 23168, "change_pct": -0.56},
            {"name": "영국", "value": 8597, "change_pct": 0.00}
        ]
    }


@app.after_request
def add_iframe_headers(response):
    # iframe 삽입 허용
    response.headers["X-Frame-Options"] = "ALLOWALL"
    response.headers["Content-Security-Policy"] = "frame-ancestors *;"
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    return response


@app.route("/")
def home():
    return {
        "message": "Market widget server is running",
        "widget_url": "/widgets/market-widget",
        "api_url": "/api/market-summary"
    }


@app.route("/health")
def health():
    return {"status": "ok"}


@app.route("/api/market-summary")
def market_summary():
    data = get_sample_market_data()
    return jsonify(data)


@app.route("/widgets/market-widget")
def market_widget():
    resp = make_response(render_template("market_widget.html"))
    return resp


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)