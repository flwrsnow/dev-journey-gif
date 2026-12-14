# Dev Journey GIF

배워온 기술 세 가지를 GitHub 프로필용 픽셀아트 GIF로 만듭니다.
Turn three learning milestones into a looping pixel-art banner for your GitHub profile.

밝은 하늘에 문법색 코드가 내리고, 검은 고양이가 절벽을 건널 때마다 학습 단계가 보입니다.
A black cat crosses cliffs under a bright sky of syntax-highlighted code, and each leap shows a milestone.

API 키 없이 로컬에서 바로 그립니다.
Rendering runs locally. No API key.

**저장소 · Repository**  
https://github.com/flwrsnow/dev-journey-gif

![검은 고양이가 절벽을 건너는 개발 여정 · Developer journey example](./example.gif)

---

## 이렇게 만들어요 · Make a banner

| 단계 · Step | 한국어 | English |
| --- | --- | --- |
| 1. 적기 · Write | `example.yml`을 복사해 닉네임과 학습 단계 세 개를 적습니다. 각 단계에 기술 이름과 배운 내용 한 줄을 넣습니다. | Copy `example.yml` and enter a nickname plus three milestones. Give each a skill name and one short lesson. |
| 2. 그리기 · Render | 아래 명령으로 GIF를 만듭니다. | Generate the GIF with the command below. |
| 3. 붙이기 · Pin | GitHub 프로필 저장소 README 옆에 GIF를 두고, 명령이 출력한 Markdown을 소개 아래에 붙인 뒤 함께 커밋합니다. | Put the GIF beside your profile README, paste the printed Markdown under the intro, and commit both. |

```sh
python -m pip install -r requirements.txt
python generate.py example.yml --output dev-journey.gif
```

Python 3.10 이상이 필요합니다.
Python 3.10 or later is required.

---

## 입력 제한 · Limits

| 항목 · Field | 제한 · Limit |
| --- | --- |
| 닉네임 · Nickname | 24자 · 24 characters |
| 기술 이름 · Skill | 20자 · 20 characters |
| 배운 내용 · Lesson | 32자 · 32 characters |

GIF 문구는 출력 가능한 ASCII를 지원합니다.
Banner text uses printable ASCII.

---

## 기능 요약 · Features

| 기능 · Feature | 한국어 | English |
| --- | --- | --- |
| 프로필 배너 · Profile banner | GitHub 소개 위에 붙이는 루프 GIF를 만듭니다. | Builds a looping GIF for the top of a GitHub profile. |
| 세 단계 여정 · Three stages | 기술 이름과 한 줄 배움을 절벽 점프마다 보여 줍니다. | Shows each skill and lesson as the cat leaps the cliffs. |
| 로컬 렌더 · Local render | 키·서버 없이 `generate.py`만으로 그립니다. | Renders with `generate.py` only—no key or server. |
| 아트 교체 · Swap art | 배경·고양이 PNG를 바꾸면 같은 스크립트로 다시 그립니다. | Replace the background or cat PNG and run the same script. |

---

## 그림 바꾸기 · Customize the art

기본 배경과 고양이 스프라이트는 ImageGen으로 만들었습니다. 이미지를 만든 뒤 `assets/cliffs.png` 또는 `assets/black-cat.png`를 바꾸고 다시 실행하세요.
The bundled art was made with ImageGen. Replace `assets/cliffs.png` or `assets/black-cat.png` and run again.

| 자산 · Asset | 한국어 | English |
| --- | --- | --- |
| 배경 · Background | 가로 3:1 픽셀아트. 높이 약 64%에 평평한 발판 세 개와 틈 두 개. 먼 산만 두고 캐릭터·텍스트는 없습니다. 기본 절벽 가장자리에 맞춥니다. | Wide 3:1 pixel-art map. Three platforms at about 64% height with two gaps. Distant mountains only—no characters or text. Match the stock cliff edges. |
| 고양이 · Cat | 투명 배경, 3열 2행. 오른쪽을 본 같은 검은 고양이: 달리기(펴기·모으기), 웅크리기, 점프, 착지, 서기. 칸 사이 여백을 둡니다. | Transparent 3×2 sheet. Same black cat facing right: extended run, gathered run, crouch, leap, land, stand. Leave space between cells. |

---

## 구성 · Stack

Python과 Pillow입니다. YAML로 단계를 읽고 GIF를 씁니다.
Python and Pillow. Milestones come from YAML; the output is a GIF.
