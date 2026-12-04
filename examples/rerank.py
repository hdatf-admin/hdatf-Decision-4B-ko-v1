"""임베딩 검색으로 뽑은 후보 문서를 이 모델로 다시 고르고, 답할 수 있는 문서인지 확인한다.

임베딩 검색(벡터 DB, BM25 등)이 top-k 후보를 주면, 이 모델이 질문에 가장 잘 답하는 문서에 높은 확률을 준다.
원본 서버(source/src/autojev)를 띄운 뒤 실행한다.

사용: python rerank.py [서버 주소, 기본 http://127.0.0.1:8000]
"""
import json
import sys
import urllib.request

SERVER = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000"


def decide(state, question):
    """질문 하나를 보내 답을 받는다."""
    body = {"model": "jev-latest", "state": state, "questions": {"q": question}, "images": []}
    request = urllib.request.Request(f"{SERVER}/v1/systemone", json.dumps(body).encode("utf-8"),
                                     {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=120) as response:
        return json.load(response)["answers"]["q"]


def rerank(query, documents):
    """후보 문서를 질문에 잘 답하는 순서로 다시 줄 세운다. 보기는 255개까지 넣을 수 있다."""
    keys = [f"문서 {index + 1}" for index in range(len(documents))]
    answer = decide(f"검색 질문: {query}", {"type": "choice", "instructions": "검색 질문에 가장 잘 답하는 문서는 무엇입니까?",
                                            "criteria": dict(zip(keys, documents))})
    order = sorted(range(len(documents)), key=lambda index: -answer["probabilities"][keys[index]])
    return [(documents[index], answer["probabilities"][keys[index]]) for index in order]


def answerable(query, document):
    """찾은 문서만으로 질문에 답할 수 있는 확률이다. RAG 에서 답하기 전 거르는 데 쓴다."""
    answer = decide(f"검색 질문: {query}\n찾은 문서: {document}",
                    {"type": "noul", "instructions": "찾은 문서만으로 검색 질문에 답할 수 있습니까?"})
    return answer["noul"]


if __name__ == "__main__":
    query = "압출기 온도가 기준보다 높을 때 어떻게 해야 하나요?"
    candidates = [
        "압출기 온도 이상 대응: 기준 범위를 10도 넘으면 가열을 멈추고 냉각수 밸브를 연 뒤 설비 담당자에게 알린다.",
        "압출기 정기 점검은 매월 첫째 주 월요일에 하며 스크루 마모를 확인한다.",
        "사출기 금형 온도 설정표: 제품별 금형 온도는 60도에서 90도 사이로 둔다.",
        "온도 센서 교체 절차: 전원을 끄고 커넥터를 분리한 뒤 새 센서를 끼운다.",
    ]
    for document, probability in rerank(query, candidates):
        print(f"{probability:.3f}  {document}")
    best = rerank(query, candidates)[0][0]
    print(f"답할 수 있음 {answerable(query, best):.3f}")
