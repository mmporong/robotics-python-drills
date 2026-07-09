# -*- coding: utf-8 -*-
"""Tier 2 현업 드릴 - 답안 (drill_tier2.py를 먼저 스스로 푼 뒤 볼 것)
각 답 아래 주석 = 현업 포인트 한 줄."""
from collections import deque, Counter, defaultdict
from pathlib import Path
import heapq


def last_n_average(samples, n):
    buf = deque(maxlen=n)
    for s in samples:
        buf.append(s)
    return sum(buf) / len(buf)
    # maxlen을 넘으면 오래된 것이 자동으로 밀려남 - 센서 이동평균 창의 표준 구현


def top_label(labels):
    return Counter(labels).most_common(1)[0][0]
    # most_common(1) → [("bolt", 3)] - 첫 튜플의 첫 원소


def group_events(events):
    groups = defaultdict(list)
    for robot_id, event in events:
        groups[robot_id].append(event)
    return groups
    # 없는 키를 만나면 list()를 자동 생성 - if key in d 분기가 사라진다


def next_tasks(tasks, k):
    return [name for _, name in heapq.nsmallest(k, tasks)]
    # 튜플은 첫 원소(priority)부터 비교된다 - (priority, name) 설계가 그래서 관용구
    # heapify+heappop 판: heapq.heapify(tasks); [heapq.heappop(tasks)[1] for _ in range(k)]


def log_path(base, robot_id, date):
    return Path(base) / robot_id / f"{date}.log"
    # '/' 연산자가 OS별 구분자를 알아서 처리 - 문자열 더하기보다 안전


def parse_speed(text):
    try:
        return int(text)
    except ValueError:
        return None
    # EAFP - 시도하고 실패를 처리. 맨몸 except는 Ctrl+C까지 삼키므로 금지


class Node:
    """(제공됨) rclpy.Node를 흉내 낸 최소 베이스 클래스."""
    def __init__(self, name):
        self.name = name


class SpeedMonitor(Node):
    def __init__(self, threshold):
        super().__init__("speed_monitor")
        self.threshold = threshold

    def check(self, v):
        return "OVER" if v > self.threshold else "OK"
    # ROS2의 rclpy 노드가 정확히 이 뼈대: class MyNode(Node) + super().__init__("이름")


def clamp(v: float, lo: float, hi: float) -> float:
    return max(lo, min(v, hi))
    # 타입 힌트는 강제가 아니라 도구·리뷰용 - 동적 타이핑의 실기기 사고를 앞당겨 잡는다
