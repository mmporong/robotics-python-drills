# -*- coding: utf-8 -*-
"""LeRobot 데이터셋 드릴 - 파이썬 (2026-07-08)
파이썬 핵심 관용구(컴프리헨션·dict.get·zip·Counter·f-string·언패킹)를 진짜 로봇 데이터에 적용한다.
대상: HF Hub `lerobot/pusht` (LeRobotDataset v3.0, 206 에피소드 / 25,650 프레임 / 10fps)
— 모방학습(Imitation Learning) 데이터 포맷을 손에 익히는 드릴.
드릴 배경: 문법 연습을 실데이터 검증으로 연결하는 훈련.

사용법: 각 함수의 TODO를 채우고 실행 → py drill_lerobot_dataset.py
        (첫 실행 시 ~0.7MB 다운로드, 이후 캐시. 네트워크 필요)
문제 푸는 법은 drill_tier1.py 상단 [0 예시] 참조.
답안: drill_lerobot_dataset_answers.py (먼저 보지 말 것)

데이터 구조(셀프체크가 실데이터로 채워 넘겨준다):
  INFO      dict   meta/info.json 그대로 (fps, total_episodes, total_frames, features ...)
  EP_IDX    list   프레임마다 소속 에피소드 번호   [0, 0, ..., 205]  (25,650개)
  FRAME_IDX list   에피소드 안에서의 프레임 번호   [0, 1, 2, ..., 0, 1, ...]
  TS        list   에피소드 안에서의 시각(초)      [0.0, 0.1, 0.2, ..., 0.0, ...]
  ACTIONS   list   (x, y) 목표 좌표 튜플           [(233.0, 71.0), ...]
"""
import json
import math
import os
from collections import Counter


# [1] dict.get - 메타데이터 방어적 조회
def get_fps(info):
    """info 딕셔너리에서 'fps' 값을 꺼내되, 없으면 기본값 30."""
    raise NotImplementedError  # TODO


# [2] 컴프리헨션 + startswith - 관측 키만 골라내기
def observation_keys(feature_names):
    """feature 이름 리스트에서 'observation.'으로 시작하는 것만 리스트로
    (한 줄 컴프리헨션). 관측(observation)과 행동(action)의 구분이 IL 데이터의 뼈대."""
    raise NotImplementedError  # TODO


# [3] Counter - 에피소드별 프레임 수 집계
def frames_per_episode(ep_idx):
    """EP_IDX처럼 프레임마다 에피소드 번호가 든 리스트를 받아
    {에피소드: 프레임 수} Counter를 반환. (루프로 세지 말고 Counter 생성자에 바로)"""
    raise NotImplementedError  # TODO


# [4] max + key - 최장 에피소드 찾기
def longest_episode(counter):
    """[3]의 Counter에서 프레임 수가 가장 많은 (에피소드번호, 프레임수) 튜플 반환.
    max(counter.items(), key=...) 한 줄."""
    raise NotImplementedError  # TODO


# [5] zip 슬라이딩 - 인접 타임스탬프 간격
def adjacent_gaps(ts):
    """[0.0, 0.1, 0.2] → [0.1, 0.1] 처럼 인접한 두 시각의 차이 리스트.
    zip(ts, ts[1:]) 패턴 (인덱스 루프 금지). 간격이 1/fps인지가 데이터 무결성 검증 포인트."""
    raise NotImplementedError  # TODO


# [6] zip(*) 언패킹 - 행동 좌표 범위
def action_x_range(actions):
    """[(x, y), ...] 튜플 리스트에서 x들의 (최솟값, 최댓값) 반환.
    xs, ys = zip(*actions) 로 축을 분리한 뒤 min/max."""
    raise NotImplementedError  # TODO


# [7] f-string - 데이터셋 요약 한 줄
def summary_line(name, info):
    """'pusht: 206 episodes, 25650 frames @ 10 fps' 형식.
    값은 info의 total_episodes / total_frames / fps에서."""
    raise NotImplementedError  # TODO


# [8] 검증 루프 - 에피소드 경계 무결성
def starts_at_zero(ep_idx, frame_idx):
    """에피소드가 바뀌는 지점마다 frame_index가 0으로 리셋되는지 True/False.
    첫 프레임 포함. (힌트: zip으로 (이전 ep, 현재 ep, 현재 frame)을 짝지어 순회)"""
    raise NotImplementedError  # TODO


# ---------------- 데이터 로드 + 셀프체크 (수정 금지) ----------------
REPO = "lerobot/pusht"
REVISION = "7628202a2180972f291ba1bc6723834921e72c19"  # 2026-07-08 고정 - 상류가 바뀌어도 드릴 재현


def _load():
    os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")
    from huggingface_hub import hf_hub_download
    import pandas as pd
    info_path = hf_hub_download(REPO, "meta/info.json", repo_type="dataset", revision=REVISION)
    data_path = hf_hub_download(REPO, "data/chunk-000/file-000.parquet", repo_type="dataset", revision=REVISION)
    with open(info_path, encoding="utf-8") as f:
        info = json.load(f)
    df = pd.read_parquet(data_path)
    ep_idx = [int(v) for v in df["episode_index"]]
    frame_idx = [int(v) for v in df["frame_index"]]
    ts = [float(v) for v in df["timestamp"]]
    actions = [tuple(map(float, a)) for a in df["action"]]
    return info, ep_idx, frame_idx, ts, actions


INFO = EP_IDX = FRAME_IDX = TS = ACTIONS = None  # __main__에서 채움


def check_1():
    assert get_fps(INFO) == 10
    assert get_fps({}) == 30

def check_2():
    assert observation_keys(list(INFO["features"])) == ["observation.image", "observation.state"]

def check_3():
    c = frames_per_episode(EP_IDX)
    assert len(c) == INFO["total_episodes"]          # 에피소드 수 일치
    assert sum(c.values()) == INFO["total_frames"]   # 프레임 총합 일치
    assert c[0] == 161                               # 에피소드 0의 길이

def check_4():
    assert longest_episode(frames_per_episode(EP_IDX)) == (174, 246)

def check_5():
    gaps = adjacent_gaps(TS)
    assert len(gaps) == len(TS) - 1
    # 10fps → 간격 0.1s. 단 timestamp가 float32라 0.10000000149...로 저장됨 → abs_tol 필요
    assert all(math.isclose(g, 0.1, abs_tol=1e-6) for g in gaps[:5])

def check_6():
    assert action_x_range(ACTIONS) == (12.0, 511.0)

def check_7():
    assert summary_line("pusht", INFO) == "pusht: 206 episodes, 25650 frames @ 10 fps"

def check_8():
    assert starts_at_zero(EP_IDX, FRAME_IDX) is True
    assert starts_at_zero([0, 0, 1], [0, 1, 1]) is False  # 리셋 안 된 가짜 데이터


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        INFO, EP_IDX, FRAME_IDX, TS, ACTIONS = _load()
    except Exception as e:
        print(f"데이터 로드 실패(네트워크/패키지 확인): {e}")
        sys.exit(1)
    print(f"로드 완료: {REPO} {INFO['codebase_version']} - "
          f"{INFO['total_episodes']} episodes / {INFO['total_frames']} frames\n")
    checks = [("1 dict.get", check_1), ("2 컴프리헨션", check_2),
              ("3 Counter", check_3), ("4 max key", check_4),
              ("5 zip 슬라이딩", check_5), ("6 zip(*) 언패킹", check_6),
              ("7 f-string", check_7), ("8 검증 루프", check_8)]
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
    print(f"\n결과: {score}/8 - 통과 기준: 자료 안 보고 8/8")
