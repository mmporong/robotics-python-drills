# -*- coding: utf-8 -*-
"""LeRobot 통합 적용 드릴 - Tier 1 + Tier 2 핵심 (2026-07-09)
Tier 1(매일 쓰는 관용구)·Tier 2(표준 라이브러리) 문법을
진짜 로봇 데이터(HF `lerobot/pusht`, 206 에피소드/25,650 프레임/10fps)에 적용하는 12문제.

사용법: 각 함수의 TODO를 채우고 실행 → py drill_lerobot_combined.py
        (데이터는 캐시돼 있어 바로 로드. 문제 푸는 법은 drill_tier1.py 상단 [0 예시] 참조)
답안: drill_lerobot_combined_answers.py (먼저 보지 말 것)

데이터 구조(셀프체크가 실데이터로 채워 넘겨준다):
  INFO      dict   meta/info.json (fps=10, total_episodes=206, total_frames=25650 ...)
  EP_IDX    list   프레임마다 소속 에피소드 번호   [0, 0, ..., 205]  (25,650개)
  FRAME_IDX list   에피소드 안에서의 프레임 번호   [0, 1, 2, ..., 0, 1, ...]
  TS        list   에피소드 안에서의 시각(초)      [0.0, 0.1, ..., 0.0, 0.1, ...]
  ACTIONS   list   (x, y) 목표 좌표 튜플           [(233.0, 71.0), ...]
"""
import math
from collections import Counter, defaultdict, deque


# ═══ Tier 1 적용 — 매일 쓰는 것 ══════════════════════════════════════

# [1] f-string - 프레임 로그 한 줄
def frame_log(ep, t, x):
    """ep(정수), t(초, float), x(좌표, float)를 받아
    'ep=007 t=1.50s x=233.0' 형식의 문자열을 반환(print 아님 — 체크는 반환값 비교).
    힌트: 0채움은 {ep:03d} (0=채움문자, 3=최소폭, d=정수), 소수 자리는 {t:.2f} / {x:.1f}."""
    raise NotImplementedError  # TODO


# [2] dict.get - 메타데이터 방어적 조회
def get_fps(info):
    """info 딕셔너리(예: {"fps": 10, ...})에서 'fps' 값을, 없으면 기본값 30."""
    raise NotImplementedError  # TODO


# [3] zip + 컴프리헨션 필터 - 특정 에피소드의 타임스탬프만
def episode_timestamps(ep_idx, ts, k):
    """ep_idx=[0,0,1,...], ts=[0.0,0.1,0.0,...]처럼 나란한 두 리스트에서
    에피소드 번호가 k인 프레임의 시각만 리스트로. (zip으로 짝지어 한 줄 컴프리헨션)"""
    raise NotImplementedError  # TODO


# [4] sorted key - 프레임 수 내림차순
def rank_episodes(pairs):
    """[(에피소드번호, 프레임수), ...] 리스트를 프레임수 내림차순으로 정렬해 반환.
    예: [(0, 161), (174, 246)] → [(174, 246), (0, 161)]"""
    raise NotImplementedError  # TODO


# [5] truthiness vs None - 프레임 버퍼 상태 구분
def read_buffer(frames):
    """frames가 None이면 'NO_LINK'(통신 두절), 빈 리스트면 'EMPTY'(수신 대기),
    아니면 첫 프레임을 꺼내(pop(0)) 반환. None과 빈 값을 반드시 구분할 것."""
    raise NotImplementedError  # TODO


# [6] zip(*) 언패킹 - 행동 좌표 x 범위
def action_x_range(actions):
    """[(x, y), ...] 튜플 리스트에서 x들의 (최솟값, 최댓값) 반환.
    xs, ys = zip(*actions) 로 축을 분리한 뒤 min/max."""
    raise NotImplementedError  # TODO


# [7] zip 슬라이딩 + isclose - 타임스탬프 간격 검증 (float32 함정)
def gaps_ok(ts, expected):
    """인접한 두 시각의 차이가 전부 expected(예: 0.1)와 '거의 같은지' True/False.
    zip(ts, ts[1:]) 패턴 + math.isclose(간격, expected, abs_tol=1e-6).
    (실데이터 timestamp는 float32라 0.1이 0.10000000149...로 저장됨 — ==는 깨진다)"""
    raise NotImplementedError  # TODO


# ═══ Tier 2 적용 — 방금 drill_tier2에서 익힌 것들 ════════════════════

# [8] Counter - 에피소드별 프레임 수 집계
def frames_per_episode(ep_idx):
    """EP_IDX처럼 프레임마다 에피소드 번호가 든 리스트를 받아
    {에피소드: 프레임 수} Counter 반환. (루프로 세지 말고 Counter 생성자에 바로)"""
    raise NotImplementedError  # TODO


# [9] defaultdict(list) - 에피소드별 그룹핑
def group_by_episode(ep_idx, ts):
    """나란한 두 리스트를 받아 {에피소드번호: [시각, ...]} defaultdict(list) 반환.
    없는 키를 미리 만들 필요 없이 groups[e].append(t) 패턴으로."""
    raise NotImplementedError  # TODO


# [10] deque(maxlen) - 최근 N개 이동평균 (센서 버퍼)
def moving_avg(values, n):
    """값 리스트를 순서대로 deque(maxlen=n) 버퍼에 넣고,
    다 넣은 뒤 버퍼에 남은 값들의 평균을 반환.
    예: values=[1, 2, 3, 4], n=3 → 버퍼엔 [2, 3, 4] → 3.0"""
    raise NotImplementedError  # TODO


# [11] EAFP + 구체 예외 - 텔레메트리 문자열 파싱
def parse_reading(s):
    """문자열 s를 float으로 변환해 반환하되, 숫자가 아니면 None.
    미리 검사(LBYL)하지 말고 try / except ValueError로 (맨몸 except 금지)."""
    raise NotImplementedError  # TODO


# [12] 클래스 상속 + super - rclpy·nn.Module로 가는 그 패턴
class Recorder:
    """(수정 금지) 베이스 클래스."""
    def __init__(self, name):
        self.name = name
    def describe(self):
        return f"recorder:{self.name}"


class EpisodeRecorder(Recorder):
    """Recorder를 상속해서:
    - __init__(self, name, ep): super().__init__(name) 호출 후 self.ep = ep
    - describe(): 부모 describe() 결과 뒤에 f"/ep{self.ep}"를 붙여 반환
    (rclpy Node·PyTorch nn.Module 상속이 정확히 이 모양이다)"""
    def __init__(self, name, ep):
        raise NotImplementedError  # TODO

    def describe(self):
        raise NotImplementedError  # TODO


# ---------------- 데이터 로드 + 셀프체크 (수정 금지) ----------------
from drill_lerobot_dataset import _load  # 리비전 고정 로더 재사용

INFO = EP_IDX = FRAME_IDX = TS = ACTIONS = None  # __main__에서 채움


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
    print(f"\n결과: {score}/12 - 통과 기준: 자료 안 보고 12/12")
