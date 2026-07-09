# -*- coding: utf-8 -*-
"""튜플·세트·조건문·반복문·파일 20제 — 답안 (drill_basics20.py를 먼저 스스로 푼 뒤 볼 것)
각 답 아래 주석 = 현업 포인트 한 줄."""


# ---- 1. 튜플·세트 ----

def position_lines(pos):
    return [f"로봇의 x 좌표: {pos[0]}", f"로봇의 y 좌표: {pos[1]}"]
    # x, y = pos 언패킹도 동급 — 인덱스보다 이름이 붙어 실수에 강하다


def coord_lines(coords):
    return [f"({x}, {y})" for x, y in coords]
    # for x, y in 중첩튜플 — ROS2 waypoint 리스트 순회와 같은 모양


def dedup_codes(codes):
    return set(codes)
    # 세트는 순서가 없다 — 순서 보존 중복 제거는 list(dict.fromkeys(codes))


def compare_parts(a, b):
    return a & b, a - b, b - a, a | b
    # 교집합 & / 차집합 - / 합집합 | — 부품 diff, 토픽 목록 비교에 그대로 쓴다


def analyze_path(path, target):
    return path.index(target), path.count(target)
    # index()는 없으면 ValueError — 있는지 모르면 in으로 먼저 확인


# ---- 2. 조건문 ----

def battery_status(level):
    if level >= 80:
        s = "매우 좋음"
    elif level >= 50:
        s = "보통"
    elif level >= 20:
        s = "충전 필요"
    else:
        s = "즉시 충전"
    return f"배터리 상태: {s}"
    # 경계를 내림차순으로 — elif는 위에서 걸러진 걸 전제라 상한 조건이 필요 없다


def obstacle_action(distance_cm):
    if distance_cm <= 10:
        s = "정지"
    elif distance_cm <= 30:
        s = "천천히 이동"
    else:
        s = "정상 이동"
    return f"로봇 동작: {s}"
    # 초음파 안전 로직의 최소형 — 실기기는 경계 떨림 방지용 히스테리시스를 더한다


def temp_status(temp):
    if temp < 0:
        return "센서 오류 또는 비정상 환경"
    elif temp <= 59:
        return "정상 온도"
    elif temp <= 79:
        return "주의"
    else:
        return "과열 경고"
    # 비정상 입력(음수)을 첫 분기에서 — 가드 절 먼저가 현업 습관


def can_work(battery, connected, estop):
    if battery >= 50 and connected and not estop:
        return "작업 시작 가능"
    return "작업 시작 불가"
    # E-stop 같은 안전 플래그는 not으로 명시 — `== False` 비교는 안 쓴다


def robot_grade(score):
    if score >= 90:
        g = "S등급"
    elif score >= 80:
        g = "A등급"
    elif score >= 70:
        g = "B등급"
    elif score >= 60:
        g = "C등급"
    else:
        g = "점검 필요"
    return f"로봇 등급: {g}"


# ---- 3. 반복문 ----

def checklist_lines(items):
    return [f"- {item}" for item in items]
    # for+append를 컴프리헨션 한 줄로 — Tier 1 [2]와 같은 근육


def command_lines(commands):
    return [f"현재 명령: {c}" for c in commands]
    # 문자열도 시퀀스 — 글자 단위 for 순회가 된다


def robot_ids(n):
    return [f"ROBOT-{i}" for i in range(1, n + 1)]
    # 끝값을 포함하려면 range(1, n+1) — off-by-one 단골


def sensor_stats(values):
    total = 0
    for v in values:
        total += v
    return total, total / len(values)
    # 관용구는 sum(values) — 여기선 누적 패턴 연습이 목적


def password_gate(attempts, answer="robot123"):
    messages = []
    i = 0
    while i < len(attempts):
        if attempts[i] == answer:
            messages.append("접속 성공")
            break
        messages.append("비밀번호가 틀렸습니다.")
        i += 1
    return messages
    # 실전은 while True + input() — break가 유일한 탈출구인 루프


# ---- 4. 파일 ----

def read_tasks(path):
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]
    # 파일 객체는 줄 단위 이터러블 — read() 통째보다 메모리 안전


def write_logs(path, logs):
    with open(path, "w", encoding="utf-8") as f:
        for log in logs:
            f.write(log + "\n")
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]
    # 쓰기 직후 다시 읽어 확인 — 로그·설정 저장 검증 습관


def load_error_codes(path):
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f.readlines() if line.strip()]
    # readlines()는 \n 포함 — strip 필수. 빈 줄 필터로 마지막 줄 함정 제거


def add_part(path, new_part):
    with open(path, "r", encoding="utf-8") as f:
        parts = [line.strip() for line in f if line.strip()]
    if new_part in parts:
        return parts, False
    with open(path, "a", encoding="utf-8") as f:
        f.write(new_part + "\n")
    parts.append(new_part)
    return parts, True
    # 읽기→검사→'a' 추가 — 중복 없는 append의 기본형


def 파일_읽기(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return []
    # 첫 실행엔 파일이 없다 — EAFP(일단 열고 예외 처리)가 파이썬식


def 파일_저장(path, tasks):
    with open(path, "w", encoding="utf-8") as f:
        for t in tasks:
            f.write(t + "\n")


def 작업_추가(path, tasks, new_task):
    tasks = tasks + [new_task]
    파일_저장(path, tasks)
    return tasks
    # 원본 리스트를 안 건드리고 새 리스트 — 호출부 공유 부작용 방지


def 작업_보기(tasks):
    return [f"{i}. {t}" for i, t in enumerate(tasks, 1)]
    # enumerate(시작=1) — range(len()) 금지 근육 그대로
