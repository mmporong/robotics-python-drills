# -*- coding: utf-8 -*-
"""LeRobot 데이터셋 드릴 답안 (2026-07-08) — 먼저 풀고 나서 볼 것.
실행: py drill_lerobot_dataset_answers.py → 8/8 통과가 정상."""
import json
import math
import os
from collections import Counter


# [1] dict.get - 메타데이터 방어적 조회
def get_fps(info):
    return info.get("fps", 30)


# [2] 컴프리헨션 + startswith - 관측 키만 골라내기
def observation_keys(feature_names):
    return [k for k in feature_names if k.startswith("observation.")]


# [3] Counter - 에피소드별 프레임 수 집계
def frames_per_episode(ep_idx):
    return Counter(ep_idx)


# [4] max + key - 최장 에피소드 찾기
def longest_episode(counter):
    return max(counter.items(), key=lambda kv: kv[1])


# [5] zip 슬라이딩 - 인접 타임스탬프 간격
def adjacent_gaps(ts):
    return [b - a for a, b in zip(ts, ts[1:])]


# [6] zip(*) 언패킹 - 행동 좌표 범위
def action_x_range(actions):
    xs, ys = zip(*actions)
    return (min(xs), max(xs))


# [7] f-string - 데이터셋 요약 한 줄
def summary_line(name, info):
    return (f"{name}: {info['total_episodes']} episodes, "
            f"{info['total_frames']} frames @ {info['fps']} fps")


# [8] 검증 루프 - 에피소드 경계 무결성
def starts_at_zero(ep_idx, frame_idx):
    # 첫 프레임 + 에피소드가 바뀐 모든 지점에서 frame_index == 0인지
    if frame_idx[0] != 0:
        return False
    return all(f == 0
               for prev, cur, f in zip(ep_idx, ep_idx[1:], frame_idx[1:])
               if cur != prev)


# ---------------- 데이터 로드 + 셀프체크 (드릴과 동일) ----------------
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
    print(f"\n결과: {score}/8")
