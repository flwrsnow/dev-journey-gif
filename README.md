# Dev Journey GIF

배워온 기술 세 가지를 GitHub 프로필용 픽셀아트 GIF로 만들어 보세요. 밝은 하늘에서 문법 강조색을 입힌 코드가 내리고, 검은 고양이가 절벽을 건널 때마다 학습 단계가 표시됩니다.

Turn three learning milestones into a looping pixel-art banner for your GitHub profile. A black cat crosses cliffs under a bright sky filled with syntax-highlighted code.

![검은 고양이가 절벽을 건너는 개발 여정 예제 / Example developer journey](./example.gif)

## 시작하기 / Quick start

Python 3.10 이상이 필요합니다. API 키 없이 로컬에서 GIF를 생성합니다.

Use Python 3.10 or later. Rendering runs locally without an API key.

```sh
python -m pip install -r requirements.txt
python generate.py example.yml --output dev-journey.gif
```

1. `example.yml`을 복사해 닉네임과 학습 단계 세 개를 입력하세요. 각 단계에 기술 이름과 배운 내용 한 줄을 적습니다.
2. 위 명령으로 GIF를 생성한 뒤, GitHub 프로필 저장소의 README 옆에 GIF를 넣고 명령이 출력한 Markdown을 소개 아래에 붙이세요. 두 파일을 함께 커밋합니다.

1. Copy `example.yml` and enter your nickname and three milestones. Give each milestone a skill name and one short lesson.
2. Generate the GIF, place it beside the README in your GitHub profile repository, and paste the printed Markdown under your introduction. Commit both files.

GIF 안의 문구는 출력 가능한 ASCII 문자를 지원합니다. 닉네임은 24자, 기술 이름은 20자, 배운 내용은 32자까지 입력할 수 있습니다.

The banner accepts printable ASCII text. Limits are 24 characters for the nickname, 20 for each skill, and 32 for each lesson.

## 그림 바꾸기 / Customize the art

기본 배경과 고양이 스프라이트는 ImageGen으로 만들었습니다. 아래 프롬프트를 참고해 이미지를 만든 다음 `assets/cliffs.png` 또는 `assets/black-cat.png`를 바꾸고 다시 실행하세요.

- **배경** — 가로 3:1 픽셀아트 플랫폼 맵. 화면 높이 약 64%에 평평한 발판 세 개와 그 사이에 깊은 틈 두 개. 멀리 산이 보이고, 캐릭터와 텍스트는 없음. 점프 위치가 맞도록 기본 배경과 절벽 가장자리를 맞춥니다.
- **고양이** — 투명 배경의 3열 2행 스프라이트 시트. 같은 검은 고양이가 오른쪽을 향하고, 달리며 몸 펴기, 달리며 몸 모으기, 웅크리기, 점프, 착지, 서기 순으로 배열합니다. 칸 사이에는 여백을 둡니다.

The bundled art was made with ImageGen. Use these prompts as starting points.

- **Background** — Wide 3:1 pixel-art platformer at night. Three horizontal cliff tops at 64% canvas height, separated by two ravines. Distant mountains, no characters or text. Match the cliff edges in `assets/cliffs.png` to keep the jumps aligned.
- **Cat** — Transparent sprite sheet in a 3-column, 2-row grid. Draw the same black cat facing right in six poses: extended run, gathered run, crouch, airborne leap, landing and standing. Leave clear space between cells.

Replace `assets/cliffs.png` or `assets/black-cat.png` and run the script again.
