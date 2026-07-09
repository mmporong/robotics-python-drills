# -*- coding: utf-8 -*-
"""튜플·세트·조건문·반복문·파일 실습 드릴 20제 (2026-07-08)
파이썬 기초 실습 20문제(튜플/세트 5 + 조건문 5 + 반복문 5 + 파일 5)를
로봇 현업 시나리오 그대로 assert 셀프체크 드릴로 옮겼다.

사용법: 각 함수의 TODO를 채우고 실행 → py drill_basics20.py
문제 20 실전 메뉴 실행: 함수 4개를 다 채운 뒤 → py drill_basics20.py menu
통과 기준(재현 측정): 자료 안 보고 20/20. 실패해도 어디까지 됐는지 표시된다.
답안: drill_basics20_answers.py (먼저 보지 말 것)

원 문제의 input()/print()는 채점을 위해 '함수 인자 → 반환값'으로 바꿨다.
실행형으로 확인하고 싶으면 파이썬 콘솔에서:
    값 = int(input("배터리 잔량을 입력하세요: ")); print(battery_status(값))
파일 문제(16~20)의 open()은 전부 encoding="utf-8" 사용 (Windows 기본 cp949 함정).
"""
import os
import tempfile


# ================= 예시: 문제 풀이 방법 =================
# 모든 문제는 아래 [0]처럼 생겼다. 푸는 법:
#   1) 함수 안의 `raise NotImplementedError  # TODO` 줄을 지운다
#   2) 그 자리에 docstring(따옴표 세 개)의 요구사항대로 코드를 쓴다
#   3) 저장 → 터미널에서 실행: py drill_basics20.py
#   4) 문제별로 통과/실패/미시도가 찍힌다 (아래 [0]은 이미 풀려 있어 '통과')
def status_line(name, battery):
    """(예시) 'ROBOT-1 배터리 75%' 형식 문자열 반환."""
    return f"{name} 배터리 {battery}%"
# ========================================================


# ================= 1. 튜플·세트 (문제 1~5) =================

# [1] 로봇 위치 좌표 출력하기
def position_lines(pos):
    """위치 튜플 (12, 7)을 받아 인덱스(pos[0], pos[1])로 x·y를 꺼내
    ['로봇의 x 좌표: 12', '로봇의 y 좌표: 7'] 두 줄 리스트 반환."""
    raise NotImplementedError  # TODO


# [2] 여러 로봇 좌표 순회하기
def coord_lines(coords):
    """중첩 튜플 ((0, 0), (2, 3), ...)을 for + 튜플 언패킹(for x, y in ...)으로 순회해
    ['(0, 0)', '(2, 3)', ...] 형식의 문자열 리스트 반환."""
    raise NotImplementedError  # TODO


# [3] 로봇 센서 코드 중복 제거하기
def dedup_codes(codes):
    """센서 코드 리스트 ['TEMP', 'DIST', 'TEMP', ...]의 중복을 set()으로 제거해 세트 반환.
    (원 문제는 제거 전 리스트/제거 후 세트를 각각 print — 여기선 세트만 반환)"""
    raise NotImplementedError  # TODO


# [4] 두 로봇의 장착 부품 비교하기
def compare_parts(a, b):
    """a, b: {"카메라", "서보모터", ...} 형태의 부품명 세트.
    (교집합, A에만 있는 것, B에만 있는 것, 합집합) 튜플 반환.
    세트 연산자 & - | 사용."""
    raise NotImplementedError  # TODO


# [5] 로봇 경로 데이터 분석하기
def analyze_path(path, target):
    """path: ((1, 1), (2, 2), (3, 3), ...) 형태의 좌표 튜플들, target: (2, 2) 같은 좌표 하나.
    path에서 target의 (첫 등장 인덱스, 등장 횟수) 튜플 반환.
    index()와 count() 사용."""
    raise NotImplementedError  # TODO


# ================= 2. 조건문 (문제 6~10) =================

# [6] 로봇 배터리 상태 판별하기
def battery_status(level):
    """80 이상 '매우 좋음' / 50~79 '보통' / 20~49 '충전 필요' / 20 미만 '즉시 충전'.
    '배터리 상태: 충전 필요' 형식 문자열 반환. if-elif-else 사용."""
    raise NotImplementedError  # TODO


# [7] 장애물 거리로 로봇 동작 결정하기
def obstacle_action(distance_cm):
    """10 이하 '정지' / 11~30 '천천히 이동' / 31 초과 '정상 이동'.
    '로봇 동작: 정지' 형식 문자열 반환."""
    raise NotImplementedError  # TODO


# [8] 로봇 온도 경고 시스템
def temp_status(temp):
    """0 미만 '센서 오류 또는 비정상 환경' / 0~59 '정상 온도' / 60~79 '주의' / 80 이상 '과열 경고'.
    상태 문자열 그대로 반환. if-elif-else 사용."""
    raise NotImplementedError  # TODO


# [9] 로봇 작업 가능 여부 확인하기
def can_work(battery, connected, estop):
    """배터리 50 이상 + connected가 True + estop이 False를 모두 만족하면 '작업 시작 가능',
    아니면 '작업 시작 불가' 반환. 논리 연산자 and, not 사용."""
    raise NotImplementedError  # TODO


# [10] 로봇 등급 분류하기
def robot_grade(score):
    """90 이상 S등급 / 80 이상 A등급 / 70 이상 B등급 / 60 이상 C등급 / 60 미만 점검 필요.
    '로봇 등급: A등급' / '로봇 등급: 점검 필요' 형식 문자열 반환."""
    raise NotImplementedError  # TODO


# ================= 3. 반복문 (문제 11~15) =================

# [11] 로봇 점검 항목 출력하기
def checklist_lines(items):
    """점검 항목 리스트 ['배터리', '바퀴', ...]를 for로 순회해
    각 항목 앞에 '- '를 붙인 ['- 배터리', '- 바퀴', ...] 반환."""
    raise NotImplementedError  # TODO


# [12] 로봇 이동 명령 실행하기
def command_lines(commands):
    """명령 문자열 'FFLRF'를 한 글자씩 for로 순회해
    ['현재 명령: F', '현재 명령: F', '현재 명령: L', ...] 반환.
    (F=전진, L=좌회전, R=우회전)"""
    raise NotImplementedError  # TODO


# [13] 1번부터 n번까지 로봇 ID 출력하기
def robot_ids(n):
    """range()를 사용해 ['ROBOT-1', 'ROBOT-2', ..., 'ROBOT-n'] 리스트 반환."""
    raise NotImplementedError  # TODO


# [14] 로봇 센서값 평균 구하기
def sensor_stats(values):
    """반복문으로 합계를 직접 누적해(sum() 금지) (합계, 평균) 튜플 반환.
    출력할 땐 f'평균: {평균:.2f}' — 셀프체크는 값으로만 확인한다."""
    raise NotImplementedError  # TODO


# [15] 비밀번호가 맞을 때까지 반복하기
def password_gate(attempts, answer="robot123"):
    """입력 시도 리스트 attempts를 앞에서부터 확인:
    틀리면 '비밀번호가 틀렸습니다.'를 결과에 담고 계속,
    맞으면 '접속 성공'을 담고 즉시 종료(break). 메시지 리스트 반환.
    원 문제는 while True + input() — 여기선 리스트로 시뮬레이션한다."""
    raise NotImplementedError  # TODO


# ================= 4. 파일 다루기 (문제 16~20) =================

# [16] 로봇 작업 목록 파일 읽기
def read_tasks(path):
    """with open(path, 'r', encoding='utf-8')로 작업 목록을 읽어
    줄바꿈(\\n)을 제거한 작업 리스트 반환 (빈 줄 제외)."""
    raise NotImplementedError  # TODO


# [17] 로봇 로그 파일 저장하기
def write_logs(path, logs):
    """'w' 모드로 logs의 각 항목을 한 줄씩 파일에 저장한 뒤,
    파일을 다시 읽어 줄바꿈 제거한 리스트를 반환(잘 저장됐는지 확인)."""
    raise NotImplementedError  # TODO


# [18] 로봇 에러 코드 파일에서 리스트 만들기
def load_error_codes(path):
    """readlines()로 읽어 줄바꿈을 제거한 에러 코드 리스트 반환 (빈 줄 제외)."""
    raise NotImplementedError  # TODO


# [19] 로봇 부품 목록에 새 부품 추가하기
def add_part(path, new_part):
    """부품 목록 파일을 읽어 리스트로 만든 뒤:
    new_part가 없으면 'a' 모드로 파일 끝에 추가(끝에 \\n 포함),
    이미 있으면 추가하지 않는다.
    (업데이트된 부품 리스트, 추가했으면 True/아니면 False) 튜플 반환."""
    raise NotImplementedError  # TODO


# [20] 로봇 스케줄 파일 관리 프로그램 — 함수 4개
# 원 문제의 작업_추가()는 input()으로 새 작업을 받는다 — 여기선 인자로 받는다.
def 파일_읽기(path):
    """파일에서 스케줄을 읽어 리스트 반환 (줄바꿈 제거, 빈 줄 제외).
    파일이 없으면(FileNotFoundError) 빈 리스트 반환 — try/except 사용."""
    raise NotImplementedError  # TODO


def 파일_저장(path, tasks):
    """'w' 모드로 tasks를 한 줄에 하나씩 파일에 저장."""
    raise NotImplementedError  # TODO


def 작업_추가(path, tasks, new_task):
    """tasks에 new_task를 추가한 리스트를 만들어 파일_저장()으로 저장 후 반환."""
    raise NotImplementedError  # TODO


def 작업_보기(tasks):
    """['청소', '순찰'] → ['1. 청소', '2. 순찰'] (enumerate 사용, 1부터 번호)."""
    raise NotImplementedError  # TODO


def _menu():  # 문제 20 실전 실행부 (수정 금지) — py drill_basics20.py menu
    path = "robot_schedule.txt"
    작업들 = 파일_읽기(path)
    while True:
        print("\n1. 작업 추가\n2. 작업 보기\n3. 종료")
        선택 = input("선택: ")
        if 선택 == "1":
            작업들 = 작업_추가(path, 작업들, input("추가할 작업: "))
        elif 선택 == "2":
            for line in 작업_보기(작업들):
                print(line)
        elif 선택 == "3":
            break
        else:
            print("1~3 중에서 선택하세요.")


# ---------------- 셀프체크 (수정 금지) ----------------

def check_0():
    assert status_line("ROBOT-1", 75) == "ROBOT-1 배터리 75%"

def check_1():
    assert position_lines((12, 7)) == ["로봇의 x 좌표: 12", "로봇의 y 좌표: 7"]

def check_2():
    coords = ((0, 0), (2, 3), (5, 1), (7, 4))
    assert coord_lines(coords) == ["(0, 0)", "(2, 3)", "(5, 1)", "(7, 4)"]

def check_3():
    assert dedup_codes(["TEMP", "DIST", "TEMP", "BAT", "DIST", "GPS"]) == {"TEMP", "DIST", "BAT", "GPS"}

def check_4():
    a = {"카메라", "서보모터", "초음파센서", "배터리"}
    b = {"서보모터", "배터리", "적외선센서", "바퀴"}
    common, only_a, only_b, united = compare_parts(a, b)
    assert common == {"서보모터", "배터리"}
    assert only_a == {"카메라", "초음파센서"}
    assert only_b == {"적외선센서", "바퀴"}
    assert united == a | b

def check_5():
    경로 = ((1, 1), (2, 2), (3, 3), (2, 2), (4, 4), (2, 2))
    assert analyze_path(경로, (2, 2)) == (1, 3)

def check_6():
    assert battery_status(85) == "배터리 상태: 매우 좋음"
    assert battery_status(80) == "배터리 상태: 매우 좋음"
    assert battery_status(50) == "배터리 상태: 보통"
    assert battery_status(35) == "배터리 상태: 충전 필요"
    assert battery_status(19) == "배터리 상태: 즉시 충전"

def check_7():
    assert obstacle_action(10) == "로봇 동작: 정지"
    assert obstacle_action(11) == "로봇 동작: 천천히 이동"
    assert obstacle_action(30) == "로봇 동작: 천천히 이동"
    assert obstacle_action(31) == "로봇 동작: 정상 이동"

def check_8():
    assert temp_status(-5) == "센서 오류 또는 비정상 환경"
    assert temp_status(0) == "정상 온도"
    assert temp_status(59) == "정상 온도"
    assert temp_status(60) == "주의"
    assert temp_status(79) == "주의"
    assert temp_status(80) == "과열 경고"

def check_9():
    assert can_work(75, True, False) == "작업 시작 가능"
    assert can_work(49, True, False) == "작업 시작 불가"
    assert can_work(75, False, False) == "작업 시작 불가"
    assert can_work(75, True, True) == "작업 시작 불가"

def check_10():
    assert robot_grade(90) == "로봇 등급: S등급"
    assert robot_grade(88) == "로봇 등급: A등급"
    assert robot_grade(70) == "로봇 등급: B등급"
    assert robot_grade(60) == "로봇 등급: C등급"
    assert robot_grade(59) == "로봇 등급: 점검 필요"

def check_11():
    항목 = ["배터리", "바퀴", "센서", "카메라", "통신모듈"]
    assert checklist_lines(항목) == ["- 배터리", "- 바퀴", "- 센서", "- 카메라", "- 통신모듈"]

def check_12():
    assert command_lines("FFLRF") == ["현재 명령: F", "현재 명령: F", "현재 명령: L",
                                      "현재 명령: R", "현재 명령: F"]

def check_13():
    ids = robot_ids(10)
    assert len(ids) == 10 and ids[0] == "ROBOT-1" and ids[-1] == "ROBOT-10"

def check_14():
    assert sensor_stats([12, 15, 18, 17, 20]) == (82, 16.4)

def check_15():
    assert password_gate(["abc", "robot123"]) == ["비밀번호가 틀렸습니다.", "접속 성공"]
    assert password_gate(["robot123", "abc"]) == ["접속 성공"]  # 성공하면 즉시 종료

def check_16():
    tmp = os.path.join(tempfile.gettempdir(), "drill20_tasks.txt")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write("청소\n순찰\n충전\n물품 운반\n")
    assert read_tasks(tmp) == ["청소", "순찰", "충전", "물품 운반"]

def check_17():
    tmp = os.path.join(tempfile.gettempdir(), "drill20_log.txt")
    logs = ["시스템 시작", "센서 점검 완료", "이동 준비 완료"]
    assert write_logs(tmp, logs) == logs
    with open(tmp, encoding="utf-8") as f:
        assert f.read() == "시스템 시작\n센서 점검 완료\n이동 준비 완료\n"

def check_18():
    tmp = os.path.join(tempfile.gettempdir(), "drill20_errors.txt")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write("E101\nE203\nE404\nE105\n")
    assert load_error_codes(tmp) == ["E101", "E203", "E404", "E105"]

def check_19():
    tmp = os.path.join(tempfile.gettempdir(), "drill20_parts.txt")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write("카메라\n서보모터\n")
    parts, added = add_part(tmp, "라이다센서")
    assert added and parts == ["카메라", "서보모터", "라이다센서"]
    parts2, added2 = add_part(tmp, "라이다센서")  # 이미 있으면 추가 안 함
    assert (not added2) and parts2 == ["카메라", "서보모터", "라이다센서"]

def check_20():
    tmp = os.path.join(tempfile.gettempdir(), "drill20_schedule.txt")
    missing = os.path.join(tempfile.gettempdir(), "drill20_no_file.txt")
    if os.path.exists(missing):
        os.remove(missing)
    assert 파일_읽기(missing) == []  # 파일 없음 → 빈 리스트
    파일_저장(tmp, ["청소", "순찰"])
    assert 파일_읽기(tmp) == ["청소", "순찰"]
    assert 작업_추가(tmp, ["청소", "순찰"], "야간 순찰") == ["청소", "순찰", "야간 순찰"]
    assert 파일_읽기(tmp) == ["청소", "순찰", "야간 순찰"]  # 저장까지 됐는지
    assert 작업_보기(["청소", "순찰"]) == ["1. 청소", "2. 순찰"]


if __name__ == "__main__":
    import sys
    # Windows 콘솔(cp949)에서 한글/특수문자 출력 깨짐/크래시 방지
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) > 1 and sys.argv[1] == "menu":
        _menu()
        sys.exit(0)
    try:
        check_0()
        print("  [0 예시] 통과 (이미 풀려 있음 - 이 형식으로 풀면 된다)")
    except AssertionError:
        print("  [0 예시] 실패 - 예시 함수를 건드렸는지 확인")
    checks = [("1 튜플 인덱스", check_1), ("2 튜플 언패킹", check_2),
              ("3 set 중복제거", check_3), ("4 세트 연산", check_4),
              ("5 index/count", check_5), ("6 배터리 상태", check_6),
              ("7 장애물 거리", check_7), ("8 온도 경고", check_8),
              ("9 and/not", check_9), ("10 등급 분류", check_10),
              ("11 점검 목록", check_11), ("12 명령 순회", check_12),
              ("13 range ID", check_13), ("14 합계/평균", check_14),
              ("15 while break", check_15), ("16 파일 읽기", check_16),
              ("17 파일 쓰기", check_17), ("18 readlines", check_18),
              ("19 'a' 추가", check_19), ("20 스케줄 함수", check_20)]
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
    print(f"\n결과: {score}/20 - 통과 기준은 자료 안 보고 20/20")
