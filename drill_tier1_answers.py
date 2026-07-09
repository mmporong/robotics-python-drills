# -*- coding: utf-8 -*-
"""Tier 1 현업 드릴 — 답안 (drill_tier1.py를 먼저 스스로 푼 뒤 볼 것)
각 답 아래 주석 = 현업 포인트 한 줄."""
import math


def format_joint_log(name, rad):
    return f"{name}: {rad:.3f} rad ({math.degrees(rad):.1f}°)"
    # 포맷 스펙(:.3f)이 f-string의 핵심 — 로그·메시지 표준


def high_conf_labels(detections, threshold):
    return [d["label"] for d in detections if d["conf"] >= threshold]
    # 필터 if는 뒤 — 값 변환 if-else(앞)와 위치 구분 (§1)


def get_rate(config):
    return config.get("rate", 30)
    # 외부 데이터는 get(기본값), 반드시 있어야 하는 키는 d[k]로 빨리 죽게


def pair_joints(names, angles):
    return dict(zip(names, angles))


def argmax_abs(angles):
    best_i = 0
    for i, a in enumerate(angles):
        if abs(a) > abs(angles[best_i]):
            best_i = i
    return best_i
    # 한 줄 판: max(range(len(angles)), key=lambda i: abs(angles[i])) — 취향


def read_config_lines(path):
    with open(path, encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]
    # with 블록을 나가며 자동 close — 시리얼 포트도 같은 패턴


def to_csv_line(values):
    return ",".join(str(v) for v in values)
    # join은 문자열만 받는다 — str() 변환이 관용구의 일부


def minmax(nums):
    return min(nums), max(nums)
    # 튜플 다중 반환 → 호출부 lo, hi = 언패킹


def next_command(queue):
    if queue is None:
        return "ERROR"
    if not queue:          # truthiness — 빈 리스트
        return "IDLE"
    return queue.pop(0)
    # None(연결 끊김)과 빈 큐(할 일 없음)는 다른 상태 — is None으로 구분


def top_detection(detections):
    return max(detections, key=lambda d: d["conf"])["label"]
    # 정렬까지 필요 없으면 sorted 대신 max — 람다의 주 용도는 key 전달
