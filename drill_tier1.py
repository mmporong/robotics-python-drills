# -*- coding: utf-8 -*-
"""Tier 1 현업 드릴 - 파이썬 (2026-07-08)
로봇 현업에서 매일 쓰는 파이썬 관용구 9종(Tier 1)을 현장 시나리오로 연습한다.

사용법: 각 함수의 TODO를 채우고 실행 → python drill_tier1.py
통과 기준(재현 측정): 자료 안 보고 10/10. 실패해도 어디까지 됐는지 표시된다.
답안: drill_tier1_answers.py (먼저 보지 말 것)
"""
import math
import os
import tempfile


# ================= 예시: 문제 풀이 방법 =================
# 모든 문제는 아래 [0]처럼 생겼다. 푸는 법:
#   1) 함수 안의 `raise NotImplementedError  # TODO` 줄을 지운다
#   2) 그 자리에 docstring(따옴표 세 개)의 요구사항대로 코드를 쓴다
#   3) 저장 → 터미널에서 실행: py drill_tier1.py
#   4) 문제별로 통과/실패/미시도가 찍힌다 (아래 [0]은 이미 풀려 있어 '통과')
#
# 원래 문제 모양:
#     def half_speed(v):
#         """(예시) 속도 명령 v를 절반으로 줄여 반환."""
#         raise NotImplementedError  # TODO
#
# TODO 줄을 지우고 이렇게 채운 상태:
def half_speed(v):
    """(예시) 속도 명령 v를 절반으로 줄여 반환."""
    return v / 2
# ========================================================


# [1] f-string - 텔레메트리 로그 한 줄
def format_joint_log(name, rad):
    """관절 상태 로그: 'joint_1: 1.571 rad (90.0 deg)' 형식.
    rad는 소수 3자리, 도(degree)는 소수 1자리. math.degrees() 사용."""
    (f'joint_1: {round(math.degrees(1.571), 3)} rad ({round(math.degrees(90.0), 1)} deg)')
    return f"{name}: {rad:.3f} rad ({math.degrees(rad):.1f} deg)"


# [2] 컴프리헨션 - 검출 결과 필터링
def high_conf_labels(detections, threshold):
    """detections: [{"label": "bolt", "conf": 0.91}, ...]
    conf가 threshold 이상인 것의 label만 리스트로 (한 줄 컴프리헨션)."""
    return [d["label"] for d in detections if d["conf"] >= threshold]

# [3] dict.get - 설정 방어적 조회
def get_rate(config):
    """config 딕셔너리에서 'rate' 값을 꺼내되, 없으면 기본값 30."""
    return config.get('rate', 30)

# [4a] zip - 관절 이름/각도 매핑
def pair_joints(names, angles):
    """['base','elbow'], [0.0, 1.57] → {'base': 0.0, 'elbow': 1.57}"""
    return dict(zip(names, angles))

# [4b] enumerate - 한계 초과 관절 찾기
def argmax_abs(angles):
    """절대값이 가장 큰 각도의 '인덱스'를 반환 (enumerate 사용, range(len()) 금지)."""
    best_i = 0
    best_abs = abs(angles[0])
    for i, a in enumerate(angles) :
        if abs(a) > best_abs :
            best_abs = abs(a)
            best_i = i
    return best_i
        

# [5] with - 설정 파일 읽기 (자원 해제 보장)
def read_config_lines(path):
    """with로 파일을 열어, 공백 제거(strip) 후 빈 줄을 뺀 줄 리스트 반환."""
    a = []
    with open(path, 'r', encoding = 'utf-8') as file :
        for line in file:
            s = line.strip()
            if s:
                a.append(s)
    return a

# [6] join - CSV 한 줄 조립
def to_csv_line(values):
    """[10, 20, 30] → '10,20,30' (루프 += 금지, join 사용)"""
    return ','.join(str(v) for v in values)

# [7] 언패킹 - 다중 반환
def minmax(nums):
    """(최솟값, 최댓값) 튜플 반환. 호출부에서 lo, hi = minmax(...)로 받는다."""
    return min(nums), max(nums)


# [8] truthiness vs None - 명령 큐 처리
def next_command(queue):
    """queue가 None이면 'ERROR', 빈 리스트면 'IDLE',
    아니면 첫 명령을 꺼내(pop(0)) 반환. None과 빈 값을 구분할 것."""
    if queue is None:
        return "ERROR"
    if not queue:
        return "IDLE"
    return queue.pop(0)

# [9] sorted key - 최고 신뢰도 검출
def top_detection(detections):
    """detections: [{"label": "bolt", "conf": 0.91}, ...] 형태.
    conf가 가장 높은 검출의 label 반환 (max 또는 sorted + key=lambda)."""
    return max(detections, key=lambda d: d["conf"])["label"]

# ---------------- 셀프체크 (수정 금지) ----------------
DETS = [{"label": "bolt", "conf": 0.91}, {"label": "nut", "conf": 0.4},
        {"label": "gear", "conf": 0.75}]


def check_0():
    assert half_speed(1.0) == 0.5

def check_1():
    assert format_joint_log("joint_1", math.pi / 2) == "joint_1: 1.571 rad (90.0 deg)"

def check_2():
    assert high_conf_labels(DETS, 0.5) == ["bolt", "gear"]

def check_3():
    assert get_rate({"rate": 60}) == 60
    assert get_rate({}) == 30

def check_4a():
    assert pair_joints(["base", "elbow"], [0.0, 1.57]) == {"base": 0.0, "elbow": 1.57}

def check_4b():
    assert argmax_abs([0.1, -0.5, -2.3, 1.0]) == 2

def check_5():
    tmp = os.path.join(tempfile.gettempdir(), "drill_cfg.txt")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write("rate=30\n\n  port=COM3  \n\n")
    assert read_config_lines(tmp) == ["rate=30", "port=COM3"]

def check_6():
    assert to_csv_line([10, 20, 30]) == "10,20,30"

def check_7():
    lo, hi = minmax([4, -3, 9, 0])   # 언패킹으로 받는다
    assert (lo, hi) == (-3, 9)

def check_8():
    assert next_command(None) == "ERROR"
    assert next_command([]) == "IDLE"
    assert next_command(["move", "stop"]) == "move"

def check_9():
    assert top_detection(DETS) == "bolt"


if __name__ == "__main__":
    import sys
    # Windows 콘솔(cp949)에서 한글/특수문자 출력 깨짐/크래시 방지
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        check_0()
        print("  [0 예시] 통과 (이미 풀려 있음 - 이 형식으로 풀면 된다)")
    except AssertionError:
        print("  [0 예시] 실패 - 예시 함수를 건드렸는지 확인")
    checks = [("1 f-string", check_1), ("2 컴프리헨션", check_2),
              ("3 dict.get", check_3), ("4a zip", check_4a),
              ("4b enumerate", check_4b), ("5 with", check_5),
              ("6 join", check_6), ("7 언패킹", check_7),
              ("8 truthiness", check_8), ("9 sorted key", check_9)]
    score = 0
    for name, fn in checks:
        try:
            fn()
            print(f"  [{name}] 통과")
            score += 1
        except NotImplementedError:
            print(f"  [{name}] 미시도")
        except AssertionError:
            print(f"  [{name}] 실패 - 결과값을 다시 확인")
    print(f"\n결과: {score}/10 - Tier 1 통과 기준은 자료 안 보고 10/10")
