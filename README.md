# 제조 라인 레이아웃 아카이브

공장 관리자가 키워드 검색과 필터(산업군·라인 형태·규모)로 표준 IE 라인
레이아웃 템플릿을 찾아보고, 우리 공장과 가장 비슷한 베이스라인을 빠르게
선택할 수 있도록 돕는 Django 웹 서비스입니다.

## 주요 기능
- 로그인 후 이용 (비로그인 시 로그인 화면으로 자동 이동)
- 키워드 검색 (예: 재봉, 컨베이어, 셀, U자형)
- 다중 필터: 산업군 / 라인 형태 / 규모 (체크박스, 여러 개 동시 선택)
- 상세 보기: 큰 이미지, 공정 순서도(Flow), 표준 설비 리스트, 예상 타크 타임
- 관리자 페이지에서 레이아웃 추가·수정 및 직접 이미지 업로드 가능
- 예시 레이아웃 5종 기본 제공

---

## 1. 내 컴퓨터에서 실행하기

터미널(명령 프롬프트)에서 아래를 순서대로 입력하세요.

```bash
cd ie_archive
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_layouts
python manage.py runserver
```

- `createsuperuser`: 화면 안내에 따라 아이디/비밀번호를 정하세요. 이것이 로그인 정보입니다.
- 실행 후 브라우저에서 `http://127.0.0.1:8000/` 접속 → 로그인하면 예시 5개가 보입니다.
- 서버 종료: 터미널에서 Ctrl + C
- 관리자 페이지: `http://127.0.0.1:8000/admin/` (위에서 만든 계정으로 로그인)

---

## 2. Render에 배포하기

1. 이 `ie_archive` 폴더 전체를 GitHub 저장소에 올립니다.
2. Render에서 New → **Web Service** 를 만들고 그 저장소를 연결합니다.
3. 아래 항목을 설정합니다.
   - **Build Command:** `./build.sh`
   - **Start Command:** `gunicorn config.wsgi`
4. 환경 변수(Environment) 추가:
   - `SECRET_KEY` = 길고 무작위한 문자열 아무거나
5. 배포(Deploy)하면 `build.sh`가 마이그레이션과 예시 데이터 등록을 자동으로 수행합니다.

> 참고: Render 무료 플랜은 재배포할 때마다 데이터가 초기화됩니다.
> 예시 5개는 배포 때마다 자동으로 다시 등록되지만, 관리자 페이지에서
> 직접 추가한 레이아웃은 PostgreSQL 데이터베이스를 따로 연결해야 유지됩니다.

---

## 폴더 구조
```
ie_archive/
├─ config/            # 프로젝트 설정 (settings, urls, wsgi)
├─ layouts/           # 메인 앱 (모델, 뷰, 검색/필터 로직)
│  └─ management/commands/seed_layouts.py   # 예시 데이터 등록 명령
├─ templates/         # 화면(HTML): 로그인, 목록, 상세
├─ static/styles.css  # 디자인
├─ seed_images/       # 예시 레이아웃 원본 이미지 (시드용)
├─ media/             # 업로드된 이미지가 저장되는 곳
├─ requirements.txt   # 설치할 패키지 목록
├─ build.sh           # Render 빌드 스크립트
└─ runtime.txt        # 파이썬 버전
```

## 나만의 레이아웃 추가하기
관리자 페이지(`/admin/`) → Layouts → Add 에서 제목·요약·산업군·라인 형태·
규모·이미지·공정 순서·설비·타크 타임을 입력해 직접 추가할 수 있습니다.
공정 순서와 설비는 **한 줄에 하나씩** 입력하면 화면에 단계별로 표시됩니다.
