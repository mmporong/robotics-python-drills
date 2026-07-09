# -*- coding: utf-8 -*-
"""LeRobot 통합 적용 드릴 답안 (2026-07-09) — 먼저 풀고 나서 볼 것.
실행: py drill_lerobot_combined_answers.py → 12/12 통과가 정상."""
import math
from collections import Counter, defaultdict, deque


# [1] f-string
def frame_log(ep, t, x):
    return f"ep={ep:03d} t={t:.2f}s x={x:.1f}"


# [2] dict.get
def get_fps(info):
    return info.get("fps", 30)


# [3] zip + 컴프리헨션 필터
def episode_timestamps(ep_idx, ts, k):
    return [t for e, t in zip(ep_idx, ts) if e == k]


# [4] sorted key
def rank_episodes(pairs):
    return sorted(pairs, key=lambda p: p[1], reverse=True)


# [5] truthiness vs None
def read_buffer(frames):
    if frames is None:
        return "NO_LINK"
    if not frames:
        return "EMPTY"
    return frames.pop(0)


# [6] zip(*) 언패킹
def action_x_range(actions):
    xs, ys = zip(*actions)
    return (min(xs), max(xs))


# [7] zip 슬라이딩 + isclose
def gaps_ok(ts, expected):
    return all(math.isclose(b - a, expected, abs_tol=1e-6) for a, b in zip(ts, ts[1:]))


# [8] Counter
def frames_per_episode(ep_idx):
    return Counter(ep_idx)


# [9] defaultdict(list)
def group_by_episode(ep_idx, ts):
    groups = defaultdict(list)
    for e, t in zip(ep_idx, ts):
        groups[e].append(t)
    return groups


# [10] deque(maxlen)
def moving_avg(values, n):
    buf = deque(maxlen=n)
    for v in values:
        buf.append(v)
    return sum(buf) / len(buf)


# [11] EAFP + 구체 예외
def parse_reading(s):
    try:
        return float(s)
    except ValueError:
        return None


# [12] 클래스 상속 + super
class Recorder:
    def __init__(self, name):
        self.name = name
    def describe(self):
        return f"recorder:{self.name}"


class EpisodeRecorder(Recorder):
    def __init__(self, name, ep):
        super().__init__(name)
        self.ep = ep

    def describe(self):
        return super().describe() + f"/ep{self.ep}"


# ---------------- 데이터 로드 + 셀프체크 (드릴과 동일) ----------------
from drill_lerobot_dataset import _load

INFO = EP_IDX = FRAME_IDX = TS = ACTIONS = None


def check_1():
    assert frame_log(7, 1.5, 233.04) == "ep=007 t=1.50s x=233.0"

def check_2():
    assert get_fps(INFO) == 10
    assert get_fps({}) == 30

def check_3():
    ep0 = episode_timestamps(EP_IDX, TS, 0)
    assert len(ep0) == 161 and ep0[0] == 0.0

def check_4():
    assert rank_episodes([(0, 161), (174, 246), (5, 90)])[0] == (174, 246)
    assert rank_episodes([(9, 10), (1, 99)]) == [(1, 99), (9, 10)]  # 번호가 아니라 프레임수로 정렬해야 통과

def check_5():
    assert read_buffer(None) == "NO_LINK"
    assert read_buffer([]) == "EMPTY"
    assert read_buffer([{"f": 1}, {"f": 2}]) == {"f": 1}

def check_6():
    assert action_x_range(ACTIONS) == (12.0, 511.0)

def check_7():
    assert gaps_ok(episode_timestamps(EP_IDX, TS, 0), 0.1) is True
    assert gaps_ok([0.0, 0.1, 0.5], 0.1) is False

def check_8():
    c = frames_per_episode(EP_IDX)
    assert len(c) == INFO["total_episodes"] and sum(c.values()) == INFO["total_frames"]

def check_9():
    g = group_by_episode(EP_IDX, TS)
    assert len(g) == 206 and len(g[0]) == 161

def check_10():
    assert moving_avg([1, 2, 3, 4], 3) == 3.0
    assert moving_avg([10.0], 5) == 10.0

def check_11():
    assert parse_reading("12.5") == 12.5
    assert parse_reading("abc") is None

def check_12():
    r = EpisodeRecorder("cam", 7)
    assert isinstance(r, Recorder)
    assert r.describe() == "recorder:cam/ep7"


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        INFO, EP_IDX, FRAME_IDX, TS, ACTIONS = _load()
    except Exception as e:
        print(f"데이터 로드 실패(네트워크/패키지 확인): {e}")
        sys.exit(1)
    print(f"로드 완료: lerobot/pusht {INFO['codebase_version']} - "
          f"{INFO['total_episodes']} episodes / {INFO['total_frames']} frames\n")
    checks = [("1 f-string", check_1), ("2 dict.get", check_2),
              ("3 zip+컴프리헨션", check_3), ("4 sorted key", check_4),
              ("5 truthiness", check_5), ("6 zip(*) 언패킹", check_6),
              ("7 isclose 검증", check_7), ("8 Counter", check_8),
              ("9 defaultdict", check_9), ("10 deque 버퍼", check_10),
              ("11 EAFP", check_11), ("12 클래스 상속", check_12)]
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
    print(f"\n결과: {score}/12")
