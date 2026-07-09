# robotics-python-drills

로보틱스 소프트웨어를 공부하며 만든 파이썬 훈련 문제집입니다. 교과서 예제 대신 **로봇 현장 시나리오**(텔레메트리 로그 포매팅, 센서 링 버퍼, 검출 결과 정렬, 명령 큐 처리)와 **실제 공개 로봇 데이터셋**을 재료로 문제를 만들었습니다.

모든 문제는 TODO를 채워 실행하면 **assert 셀프체크**가 문제별로 통과/실패/미시도를 판정합니다. 답안과 해설은 `*_answers.py`에 있습니다.

## 구성 — 5개 드릴, 총 58문제

| 파일 | 문제 수 | 다루는 것 |
|---|---|---|
| `drill_basics20.py` | 20 | 기초 — 튜플·세트·조건문·반복문·파일 I/O |
| `drill_tier1.py` | 10 | 매일 쓰는 관용구 — f-string 포맷 스펙, 컴프리헨션, `dict.get`, `enumerate`/`zip`, `with`(컨텍스트 매니저), `str.join`, 언패킹, truthiness/`is None`, `sorted(key=)` |
| `drill_tier2.py` | 8 | 표준 라이브러리 — `deque(maxlen)` 링 버퍼, `Counter`, `defaultdict`, `heapq`, `pathlib`, EAFP 예외 처리, 클래스 상속/`super()`, 타입 힌트 |
| `drill_lerobot_dataset.py` | 8 | 실데이터 검증 — LeRobotDataset 구조 파악, 에피소드 경계 무결성, 타임스탬프 간격 검사 |
| `drill_lerobot_combined.py` | 12 | 통합 적용 — 위 문법 전부를 실데이터 위에서 |

우선순위는 **현업 사용 빈도**로 매겼습니다: Tier 1(매일 손에서 나와야 함) → Tier 2(주 단위, 형태만 기억) → 함정 회피(아는 것 자체가 실력).

## 실데이터 — HuggingFace [`lerobot/pusht`](https://huggingface.co/datasets/lerobot/pusht)

로봇이 T자 블록을 미는 시연(demonstration)을 모은 **모방학습(Imitation Learning)** 데이터셋입니다.

- **에피소드 206개, 프레임 25,650개, 10 fps** — 각 프레임은 관측(observation)–행동(action) 쌍
- 포맷: **LeRobotDataset v3.0** — 수치는 Parquet(청크 통합 파일 1개, 약 0.7 MB), 카메라 영상은 MP4, 메타데이터는 JSON
- 행동은 2차원 목표 좌표, x 범위 실측 12.0 ~ 511.0
- **리비전 고정(revision pinning)**: 데이터셋 커밋 해시 `7628202a`에 고정 — 업스트림이 개정돼도 드릴은 언제나 같은 데이터로 재현됩니다

## 이 문제집의 대표 함정 — float32 타임스탬프

10 fps 데이터라면 타임스탬프 간격은 0.1초입니다. 그런데 `간격 == 0.1` 검사는 **실패**합니다. 데이터가 단정밀도(**float32**)로 저장돼 0.1이 `0.10000000149011612`로 들어와 있고, 파이썬 리터럴 `0.1`은 배정밀도(float64)라 서로 다르기 때문입니다.

```python
math.isclose(gap, 0.1, abs_tol=1e-6)   # 절대 허용 오차(absolute tolerance)로 비교
```

교과서 예제에서는 만나지 않고, 진짜 센서 데이터라서 만나는 종류의 문제입니다. `drill_lerobot_dataset.py` [5]번과 `drill_lerobot_combined.py` [7]번에서 직접 부딪히게 됩니다.

## 사용법

```bash
pip install -r requirements.txt   # lerobot 드릴 2종에만 필요 (pandas·pyarrow·huggingface_hub)
python drill_tier1.py             # TODO를 채우고 실행 → 문제별 판정
```

```
  [1 f-string] 통과
  [2 컴프리헨션] 실패 - 결과값을 다시 확인
  [3 dict.get] 미시도
  ...
결과: 1/10 - Tier 1 통과 기준은 자료 안 보고 10/10
```

- lerobot 드릴은 첫 실행 때 데이터(~0.7 MB)를 내려받고 이후 캐시를 씁니다
- 통과 기준: **자료를 안 보고 전 문제 통과** — 1회차는 참고를 허용하고, 이후 문제 상태로 되돌려 재현 풀이로 측정하는 것을 권합니다

## 문제 설계 원칙

- **자기완결**: 입력 형태·실값 예시·필요한 문법의 형태 힌트를 각 문제 docstring에 포함 — 문제 하나만 읽고 풀 수 있게
- **현장 시나리오**: "리스트를 정렬하라" 대신 "검출 결과를 신뢰도(confidence) 내림차순으로" — 문법이 쓰이는 실제 자리를 함께 기억
- **검증 관점**: 실데이터 문제는 전부 "이 데이터를 믿을 수 있는가"를 묻습니다 — 에피소드 경계에서 frame_index가 0으로 리셋되는지, 간격이 1/fps인지

## License

MIT
