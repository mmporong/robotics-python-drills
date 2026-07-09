# -*- coding: utf-8 -*-
"""Tier 2 현업 드릴 - 파이썬 (2026-07-09)
로봇 현업에서 주 단위로 쓰는 표준 라이브러리 8종(Tier 2)을 현장 시나리오로 연습한다.
모든 문제는 자기완결 - 입력 형태와 예시가 각 docstring 안에 있다.

사용법: TODO 줄을 지우고 코드를 채운 뒤 실행 → py drill_tier2.py
통과 기준(재현 측정): 자료 안 보고 8/8.
답안: drill_tier2_answers.py (먼저 보지 말 것)

막혔을 때의 현업 방법: 쓰려는 함수가 '무엇을' 돌려주는지 헷갈리면
docstring을 뒤지기 전에 print로 찍어 형태부터 확인한다.
예: print(Counter(["a","b","a"]).most_common(1)) → 반환이 리스트인지
튜플인지 문자열인지 즉시 보인다. (REPL 즉석 확인 습관의 실전 용도)
"""


# [1] collections.deque(maxlen) - 센서 이동 버퍼
def last_n_average(samples, n):
    """센서 샘플 리스트를 순서대로 deque(maxlen=n)에 넣고,
    최종적으로 버퍼에 남은 값들의 평균을 반환한다.
    예: samples=[1.0, 2.0, 3.0, 4.0], n=2 → 버퍼에는 [3.0, 4.0]만 남음 → 3.5
    (리스트 슬라이싱으로 풀지 말고 deque를 쓸 것 - 스트림 처리 연습)"""
    raise NotImplementedError  # TODO


# [2] collections.Counter - 최다 검출 라벨
def top_label(labels):
    """검출 라벨 문자열 리스트에서 가장 많이 나온 라벨을 반환한다.
    예: ["bolt", "nut", "bolt", "gear", "bolt"] → "bolt"
    (Counter의 most_common 사용. 반환값은 문자열이 아니다 —
     '형태'가 예상과 다르면 print로 찍어 확인할 것)"""
    raise NotImplementedError  # TODO


# [3] collections.defaultdict - 로봇별 이벤트 그룹핑
def group_events(events):
    """(robot_id, event) 튜플 리스트를 {robot_id: [event, ...]} 딕셔너리로 묶는다.
    예: [("r1", "start"), ("r2", "stop"), ("r1", "error")]
        → {"r1": ["start", "error"], "r2": ["stop"]}
    (defaultdict(list) 사용 - if key in d 분기 없이)"""
    raise NotImplementedError  # TODO


# [4] heapq - 작업 우선순위 큐
def next_tasks(tasks, k):
    """(priority, name) 튜플 리스트에서 우선순위 숫자가 '낮은' 순으로
    k개의 name을 리스트로 반환한다.
    예: [(3, "clean"), (1, "charge"), (2, "move")], k=2 → ["charge", "move"]
    (heapq 사용 - heapify+heappop 또는 nsmallest.
     이들이 돌려주는 것도 name이 아니라 튜플이다 — 형태 확인은 print로)"""
    raise NotImplementedError  # TODO


# [5] pathlib - 로그 경로 조립
def log_path(base, robot_id, date):
    """base 디렉토리 아래 robot_id 폴더의 '{date}.log' 경로를
    pathlib.Path 객체로 반환한다. 문자열 더하기('/' 하드코딩) 금지.
    예: log_path("logs", "r1", "20260709") → Path("logs/r1/20260709.log")
    (Windows/Linux 어디서든 맞는 경로가 되는 이유가 pathlib의 존재 이유)"""
    raise NotImplementedError  # TODO


# [6] 구체 예외 + EAFP - 명령 안전 파싱
def parse_speed(text):
    """문자열 text를 int로 변환해 반환하되, 숫자가 아니면 None을 반환한다.
    예: "30" → 30, "fast" → None
    (미리 검사(isdigit)하지 말고 try/except - 단 맨몸 except 금지,
     ValueError만 잡을 것)"""
    raise NotImplementedError  # TODO


# [7] 클래스 상속 - rclpy 스타일 노드
class Node:
    """(제공됨 - 수정 금지) rclpy.Node를 흉내 낸 최소 베이스 클래스."""
    def __init__(self, name):
        self.name = name


class SpeedMonitor:  # TODO: Node를 상속하도록 바꿀 것
    """Node를 상속하는 속도 감시 클래스.
    - __init__(threshold): 부모 생성자를 이름 "speed_monitor"로 호출(super() 사용)하고
      threshold를 저장
    - check(v): v가 threshold 초과면 "OVER", 아니면 "OK" 반환
    예: m = SpeedMonitor(2.0); m.name == "speed_monitor"; m.check(3.0) == "OVER"
    (ROS2 rclpy 노드가 정확히 이 구조: class MyNode(Node) + super().__init__)"""
    def __init__(self, threshold):
        raise NotImplementedError  # TODO

    def check(self, v):
        raise NotImplementedError  # TODO


# [8] 타입 힌트 - 시그니처에 타입 명시
def clamp(v, lo, hi):
    """값 v를 [lo, hi] 범위로 자른다. 세 인자와 반환값에 전부 float 타입 힌트를 달 것.
    예: clamp(5.0, 0.0, 3.0) → 3.0 / clamp(-1.0, 0.0, 3.0) → 0.0
    (def clamp(v: float, ...) -> float: 형태 - 셀프체크가 __annotations__를 검사한다)"""
    raise NotImplementedError  # TODO


# ---------------- 셀프체크 (수정 금지) ----------------
def check_1():
    assert last_n_average([1.0, 2.0, 3.0, 4.0], 2) == 3.5

def check_2():
    assert top_label(["bolt", "nut", "bolt", "gear", "bolt"]) == "bolt"

def check_3():
    got = group_events([("r1", "start"), ("r2", "stop"), ("r1", "error")])
    assert dict(got) == {"r1": ["start", "error"], "r2": ["stop"]}

def check_4():
    assert next_tasks([(3, "clean"), (1, "charge"), (2, "move")], 2) == ["charge", "move"]

def check_5():
    from pathlib import Path
    assert log_path("logs", "r1", "20260709") == Path("logs") / "r1" / "20260709.log"

def check_6():
    assert parse_speed("30") == 30
    assert parse_speed("fast") is None

def check_7():
    m = SpeedMonitor(2.0)
    assert isinstance(m, Node), "SpeedMonitor가 Node를 상속해야 한다"
    assert m.name == "speed_monitor"
    assert m.check(3.0) == "OVER"
    assert m.check(1.5) == "OK"

def check_8():
    assert clamp(5.0, 0.0, 3.0) == 3.0
    assert clamp(-1.0, 0.0, 3.0) == 0.0
    ann = clamp.__annotations__
    assert ann.get("return") is float, "반환 타입 힌트(-> float)가 없다"
    assert ann.get("v") is float and ann.get("lo") is float and ann.get("hi") is float


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    checks = [("1 deque", check_1), ("2 Counter", check_2),
              ("3 defaultdict", check_3), ("4 heapq", check_4),
              ("5 pathlib", check_5), ("6 EAFP", check_6),
              ("7 클래스 상속", check_7), ("8 타입힌트", check_8)]
    score = 0
    for name, fn in checks:
        try:
            fn()
            print(f"  [{name}] 통과")
            score += 1
        except NotImplementedError:
            print(f"  [{name}] 미시도")
        except AssertionError as e:
            msg = str(e)
            print(f"  [{name}] 실패" + (f" - {msg}" if msg else " - 결과값을 다시 확인"))
    print(f"\n결과: {score}/8 - Tier 2 통과 기준은 자료 안 보고 8/8")
