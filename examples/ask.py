"""원본 서버(source/src/autojev)를 띄운 뒤 질문 하나를 보내 보기별 확률을 찍는다.

사용: python ask.py [서버 주소, 기본 http://127.0.0.1:8000]
"""
import json
import sys
import urllib.request

SERVER = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000"
REQUEST = {
    "model": "jev-latest",
    "state": "주문한 지 일주일이 지났는데 아직 배송 조회가 안 됩니다. 언제 오나요?",
    "questions": {"team": {"type": "choice", "instructions": "이 문의는 어느 부서가 맡아야 합니까?",
                           "criteria": {"배송": None, "환불": None, "제품 불량": None, "회원 정보": None}}},
    "images": [],
}

request = urllib.request.Request(f"{SERVER}/v1/systemone", json.dumps(REQUEST).encode("utf-8"), {"Content-Type": "application/json"})
with urllib.request.urlopen(request, timeout=120) as response:
    answer = json.load(response)["answers"]["team"]
for option, probability in sorted(answer["probabilities"].items(), key=lambda item: -item[1]):
    print(f"{option}\t{probability:.3f}")
