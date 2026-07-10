# -*- coding: utf-8 -*-
"""로봇 데이터 스택 드릴 - NumPy·Pandas·Threading (2026-07-10)
로봇 데이터를 다루는 세 축 - 배열 연산(NumPy)·테이블(Pandas)·동시 실행(Threading).
Matplotlib은 assert로 채점할 수 없어 제외 - plot·hist·imshow는 REPL로 직접.

사용법: TODO 줄을 지우고 채운 뒤 실행 → py drill_datastack.py
통과 기준(재현 측정): 자료 안 보고 18/18.
답안: drill_datastack_answers.py (먼저 보지 말 것)

막혔을 때: 반환 '형태'가 헷갈리면 print로 찍어 확인 (예: print(q.shape)).
numpy 배열 비교는 == 가 원소별로 동작하므로, 전체 확인은 np.allclose(a, b).
"""
import threading
import numpy as np
import pandas as pd


# ================= 예시: 이미 풀려 있음 =================
def double_torque(t):
    """(예시) 토크 배열 전체를 2배로 해 반환.
    예: double_torque(np.array([1.0, 2.0])) → array([2., 4.])"""
    return t * 2   # 루프 없이 배열 전체 연산 - 이게 벡터화다
# ========================================================


# ---------- NumPy (12) ----------

# [1] 배열 생성 - 관절 초기화
def init_joints(n):
    """0.0으로 채워진 길이 n의 1차원 ndarray를 반환.
    예: init_joints(3) → array([0., 0., 0.])
    (형태: np.zeros(n))"""
    raise NotImplementedError  # TODO


# [2] shape 속성 - 배열 모양 알아내기
def get_shape(arr):
    """배열의 shape '튜플'을 반환 (print 아님, 반환).
    예: get_shape(np.zeros((2, 3))) → (2, 3) / get_shape(np.zeros(5)) → (5,)
    (형태: arr.shape - 속성이라 괄호 없음. (5,)의 꼬리 콤마는 1원소 튜플 문법)"""
    raise NotImplementedError  # TODO


# [3] 벡터화 단위 변환 - 루프 금지
def rad_to_deg_all(q):
    """라디안 배열 전체를 도(degree) 배열로 변환해 반환. for/컴프리헨션 금지.
    예: rad_to_deg_all(np.array([0.0, 3.141593])) → array([0., 180.(근사)])
    (형태: np.degrees(배열) - math.degrees와 달리 배열을 통째로 받는다)"""
    raise NotImplementedError  # TODO


# [4] 브로드캐스팅 - 전 관절 오프셋
def add_offset(q, off):
    """모든 관절각에 off를 더한 새 배열을 반환. 루프 금지.
    예: add_offset(np.array([0.0, 1.0]), 0.5) → array([0.5, 1.5])
    (형태: 배열 + 숫자 - 숫자가 전 원소에 퍼진다(브로드캐스팅))"""
    raise NotImplementedError  # TODO


# [5] 불리언 마스크 - 한계 초과 관절값 추출
def over_limit(q, limit):
    """절대값이 limit를 '초과'하는 원소만 담은 배열을 반환.
    예: over_limit(np.array([0.1, -2.3, 1.0]), 1.5) → array([-2.3])
    (형태: q[np.abs(q) > limit] - 비교가 True/False 배열을 만들고,
     그 마스크를 인덱스 자리에 넣으면 True 자리만 뽑힌다)"""
    raise NotImplementedError  # TODO


# [6] 마스크 집계 - 초과 개수 세기
def count_over(conf, th):
    """th를 초과하는 원소의 '개수'를 int로 반환.
    예: count_over(np.array([0.9, 0.4, 0.8]), 0.5) → 2
    (형태: (conf > th).sum() - True=1, False=0이라 합이 곧 개수.
     int(...)로 감싸 파이썬 int로 반환)"""
    raise NotImplementedError  # TODO


# [7] argmax - 가장 뜨거운 모터 찾기
def hottest_motor(temps):
    """온도가 최대인 원소의 '인덱스'를 int로 반환.
    예: hottest_motor(np.array([40.5, 71.2, 55.0])) → 1
    (형태: np.argmax(배열) - 값이 아니라 위치를 준다. int(...)로 감싸기)"""
    raise NotImplementedError  # TODO


# [8] 행렬곱 @ - 2D 점 회전
def apply_matrix(M, p):
    """2x2 행렬 M을 2차원 점 p에 곱한 결과 배열을 반환.
    예: M=np.array([[0., -1.], [1., 0.]])(90도 회전), p=np.array([1., 0.])
        → apply_matrix(M, p) → array([0., 1.])
    (형태: M @ p - 행렬곱 전용 연산자. M * p는 원소별 곱이라 다르다!)"""
    raise NotImplementedError  # TODO


# [9] 뷰 vs 복사 - 안전한 구간 추출
def safe_slice(a, i, j):
    """a[i:j] 구간을 '복사본'으로 반환 - 반환값을 수정해도 원본 a가 바뀌면 안 된다.
    예: b = safe_slice(a, 1, 3); b[0] = 99 해도 a는 그대로.
    (형태: 슬라이스는 뷰(원본과 연결)라서 .copy()를 붙여야 독립된다)"""
    raise NotImplementedError  # TODO


# [10] 2차원 인덱싱 - 이미지 중앙 픽셀
def center_pixel(img):
    """(높이, 너비, 채널) 이미지에서 정중앙 픽셀(채널 배열)을 반환.
    예: img.shape가 (4, 6, 3)이면 img[2, 3]을 반환.
    (형태: h, w = img.shape[0], img.shape[1] → img[h // 2, w // 2]
     - 콤마로 차원 구분, // 는 몫(정수 나눗셈))"""
    raise NotImplementedError  # TODO


# [11] 통계 3종 - 관절 상태 요약
def joint_stats(q):
    """(최솟값, 최댓값, 평균)을 파이썬 float 3개짜리 튜플로 반환.
    예: joint_stats(np.array([0.0, 1.0, 2.0])) → (0.0, 2.0, 1.0)
    (형태: q.min(), q.max(), q.mean() - 각각 float(...)로 감싸 반환)"""
    raise NotImplementedError  # TODO


# [12] dtype 변환 - 저장 용량 줄이기
def to_float32(a):
    """배열을 float32 dtype으로 변환해 반환 (LeRobot 데이터가 이 타입이었다).
    예: to_float32(np.array([1.0, 2.0])).dtype → dtype('float32')
    (형태: a.astype(np.float32) - 새 배열을 반환, 원본 불변)"""
    raise NotImplementedError  # TODO


# ---------- Pandas (4) ----------

# [13] 컬럼 추출 - 표에서 넘파이로
def get_column(df, col):
    """DataFrame의 col 컬럼을 ndarray로 반환.
    예: df에 "angle" 컬럼이 [0.1, 0.2]면 get_column(df, "angle") → array([0.1, 0.2])
    (형태: df[col].to_numpy() - 학습 파이프라인으로 나가는 표준 출구)"""
    raise NotImplementedError  # TODO


# [14] 불리언 필터 - 특정 로봇 행만
def rows_of_robot(df, rid):
    """"robot" 컬럼 값이 rid인 행만 담은 DataFrame을 반환.
    예: robot 컬럼이 ["r1","r2","r1"]일 때 rows_of_robot(df, "r1") → 2행짜리 DataFrame
    (형태: df[df["robot"] == rid] - [5]의 마스크와 같은 원리를 행 단위로)"""
    raise NotImplementedError  # TODO


# [15] groupby - 로봇별 에러 횟수
def errors_per_robot(df):
    """"robot" 컬럼으로 묶어 각 로봇의 행 개수를 dict로 반환.
    예: robot 컬럼이 ["r1","r2","r1"]이면 → {"r1": 2, "r2": 1}
    (형태: df.groupby("robot").size().to_dict()
     - defaultdict로 손으로 짰던 그룹핑의 벡터화 한 줄)"""
    raise NotImplementedError  # TODO


# [16] 컬럼 연산 - 파생 컬럼 추가
def add_deg_column(df):
    """"rad" 컬럼(라디안)을 도로 바꾼 "deg" 컬럼을 추가하고 그 DataFrame을 반환.
    예: rad가 [0.0, 1.570796]이면 deg는 [0.0, 90.0(근사)]가 된다.
    (형태: df["deg"] = np.degrees(df["rad"]) - 컬럼 전체가 한 번에 계산(벡터화))"""
    raise NotImplementedError  # TODO


# ---------- Threading (2) ----------

# [17] 스레드 기본 - 백그라운드 작업 실행
def run_sensor_thread(readings, value):
    """value를 readings 리스트에 append하는 일을 '별도 스레드'로 실행하고,
    끝날 때까지 기다린 뒤(join) readings를 반환.
    예: run_sensor_thread([], 42) → [42]
    (형태: t = threading.Thread(target=함수)  ← target엔 괄호 없이 함수 자체
           t.start()  → t.join()
     인자가 필요하면 target=lambda: readings.append(value) 형태도 가능)"""
    raise NotImplementedError  # TODO


# [18] Lock - 공유 카운터 보호
def safe_count(n):
    """스레드 2개가 각각 n번씩 공유 카운터를 1씩 올린다. Lock으로 보호해
    최종 카운터 값(int)을 반환. 예: safe_count(1000) → 2000
    (형태: lock = threading.Lock() → 갱신 부분을 with lock: 블록 안에.
     공유 카운터는 리스트 한 칸으로: counter = [0], counter[0] += 1
     - with가 자원 관리에 재등장하는 지점)"""
    raise NotImplementedError  # TODO


# ---------------- 셀프체크 (수정 금지) ----------------
def check_1():
    r = init_joints(3)
    assert r.shape == (3,) and np.allclose(r, [0.0, 0.0, 0.0])

def check_2():
    assert get_shape(np.zeros((2, 3))) == (2, 3)
    assert get_shape(np.zeros(5)) == (5,)

def check_3():
    assert np.allclose(rad_to_deg_all(np.array([0.0, np.pi])), [0.0, 180.0])

def check_4():
    assert np.allclose(add_offset(np.array([0.0, 1.0]), 0.5), [0.5, 1.5])

def check_5():
    assert np.allclose(over_limit(np.array([0.1, -2.3, 1.0]), 1.5), [-2.3])

def check_6():
    r = count_over(np.array([0.9, 0.4, 0.8]), 0.5)
    assert r == 2 and isinstance(r, int)

def check_7():
    r = hottest_motor(np.array([40.5, 71.2, 55.0]))
    assert r == 1 and isinstance(r, int)

def check_8():
    M = np.array([[0.0, -1.0], [1.0, 0.0]])
    assert np.allclose(apply_matrix(M, np.array([1.0, 0.0])), [0.0, 1.0])

def check_9():
    a = np.array([1.0, 2.0, 3.0, 4.0])
    b = safe_slice(a, 1, 3)
    b[0] = 99.0
    assert np.allclose(a, [1.0, 2.0, 3.0, 4.0]), "원본이 바뀌었다 - 뷰를 반환한 것"
    assert np.allclose(b, [99.0, 3.0])

def check_10():
    img = np.arange(4 * 6 * 3).reshape(4, 6, 3)
    assert np.array_equal(center_pixel(img), img[2, 3])

def check_11():
    assert joint_stats(np.array([0.0, 1.0, 2.0])) == (0.0, 2.0, 1.0)

def check_12():
    assert to_float32(np.array([1.0, 2.0])).dtype == np.float32

def check_13():
    df = pd.DataFrame({"angle": [0.1, 0.2], "robot": ["r1", "r2"]})
    r = get_column(df, "angle")
    assert isinstance(r, np.ndarray) and np.allclose(r, [0.1, 0.2])

def check_14():
    df = pd.DataFrame({"robot": ["r1", "r2", "r1"], "err": [1, 2, 3]})
    r = rows_of_robot(df, "r1")
    assert len(r) == 2 and list(r["err"]) == [1, 3]

def check_15():
    df = pd.DataFrame({"robot": ["r1", "r2", "r1"]})
    assert errors_per_robot(df) == {"r1": 2, "r2": 1}

def check_16():
    df = pd.DataFrame({"rad": [0.0, np.pi / 2]})
    r = add_deg_column(df)
    assert np.allclose(r["deg"], [0.0, 90.0])

def check_17():
    assert run_sensor_thread([], 42) == [42]

def check_18():
    r = safe_count(1000)
    assert r == 2000 and isinstance(r, int)


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        assert np.allclose(double_torque(np.array([1.0, 2.0])), [2.0, 4.0])
        print("  [0 예시] 통과 (이미 풀려 있음 - 벡터화가 이 드릴의 주제다)")
    except AssertionError:
        print("  [0 예시] 실패 - 예시 함수를 건드렸는지 확인")
    checks = [("1 zeros", check_1), ("2 shape", check_2), ("3 벡터화", check_3),
              ("4 브로드캐스팅", check_4), ("5 마스크", check_5), ("6 마스크 집계", check_6),
              ("7 argmax", check_7), ("8 행렬곱@", check_8), ("9 뷰vs복사", check_9),
              ("10 2D 인덱싱", check_10), ("11 통계", check_11), ("12 dtype", check_12),
              ("13 컬럼 추출", check_13), ("14 행 필터", check_14), ("15 groupby", check_15),
              ("16 파생 컬럼", check_16), ("17 Thread", check_17), ("18 Lock", check_18)]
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
    print(f"\n결과: {score}/18 - 통과 기준: 자료 안 보고 18/18")
