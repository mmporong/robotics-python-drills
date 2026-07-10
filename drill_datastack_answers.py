# -*- coding: utf-8 -*-
"""로봇 데이터 스택 드릴 - 답안 (drill_datastack.py를 먼저 스스로 푼 뒤 볼 것)
각 답 아래 주석 = 현업 포인트 한 줄."""
import threading
import numpy as np


def init_joints(n):
    return np.zeros(n)
    # 관절·버퍼 초기화의 표준. np.ones, np.full(n, 값)도 같은 계열


def get_shape(arr):
    return arr.shape
    # 속성이라 괄호 없음 - arr.shape()라고 쓰면 "tuple is not callable"


def rad_to_deg_all(q):
    return np.degrees(q)
    # math.degrees는 숫자 1개, np.degrees는 배열 통째 - 벡터화의 전형


def add_offset(q, off):
    return q + off
    # 숫자가 전 원소로 퍼짐(브로드캐스팅). q - off, q * 2도 같은 원리


def over_limit(q, limit):
    return q[np.abs(q) > limit]
    # 비교 → True/False 배열(마스크) → 인덱스 자리에 넣으면 True만 추출


def count_over(conf, th):
    return int((conf > th).sum())
    # True=1이라 합=개수. int()로 감싸는 이유: numpy int64 → 파이썬 int


def hottest_motor(temps):
    return int(np.argmax(temps))
    # argmax는 위치, max는 값 - 어느 모터인지가 필요하면 argmax


def apply_matrix(M, p):
    return M @ p
    # @ = 행렬곱, * = 원소별 곱. 회전·좌표변환(ROS tf)의 수학이 이 한 글자


def safe_slice(a, i, j):
    return a[i:j].copy()
    # 넘파이 슬라이스는 뷰(원본과 연결) - 독립 사본이 필요하면 copy() 필수


def center_pixel(img):
    h, w = img.shape[0], img.shape[1]
    return img[h // 2, w // 2]
    # 콤마 인덱싱 [행, 열]. //는 몫 - 인덱스는 정수여야 하므로


def joint_stats(q):
    return float(q.min()), float(q.max()), float(q.mean())
    # 메서드 체인 3종. float() 감싸기: numpy float64 → 파이썬 float


def to_float32(a):
    return a.astype(np.float32)
    # astype은 새 배열 반환(원본 불변). 용량 절반 - 대신 정밀도 함정(isclose)


def get_column(df, col):
    return df[col].to_numpy()
    # DataFrame → ndarray 출구. 학습 파이프라인은 결국 넘파이/텐서를 먹는다


def rows_of_robot(df, rid):
    return df[df["robot"] == rid]
    # 불리언 마스크의 행 버전 - 컬럼 비교가 True/False Series를 만든다


def errors_per_robot(df):
    return df.groupby("robot").size().to_dict()
    # 손으로 짠 defaultdict 그룹핑의 벡터화 한 줄. size()=그룹별 행 수


def add_deg_column(df):
    df["deg"] = np.degrees(df["rad"])
    return df
    # 컬럼 대입 한 줄이 전체 행에 적용 - 루프가 없다


def run_sensor_thread(readings, value):
    t = threading.Thread(target=lambda: readings.append(value))
    t.start()
    t.join()
    return readings
    # target엔 함수 자체(괄호 없음). join 전에 return하면 아직 안 끝났을 수 있다


def safe_count(n):
    counter = [0]
    lock = threading.Lock()

    def worker():
        for _ in range(n):
            with lock:               # 갱신 구간 보호 - 동시에 한 스레드만 진입
                counter[0] += 1

    t1 = threading.Thread(target=worker)
    t2 = threading.Thread(target=worker)
    t1.start(); t2.start()
    t1.join(); t2.join()
    return counter[0]
    # lock 없이 += 하면 읽기-수정-쓰기 사이에 끼어들어 값이 유실될 수 있다(race)
