"""
샘플 레이아웃 데이터를 채워 넣는 명령.
실행:  python manage.py seed_layouts
"""
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand

from layouts.models import Layout

SAMPLES = [
    {
        "title": "재봉 일자형 라인 (Straight Sewing Line)",
        "summary": "재단부터 검사까지 한 줄로 흐르는 가장 기본적인 의류 봉제 라인.",
        "description": "작업물이 한 방향으로 직선 이동하는 전통적 봉제 라인입니다. 작업자 배치와 동선이 단순해 신규 라인 셋업이나 단일 품목 대량 생산에 적합합니다.",
        "industry": "apparel",
        "line_type": "straight",
        "scale": "small",
        "keywords": "재봉, 봉제, 의류, 일자형, straight, 재단",
        "image": "straight_sewing.png",
        "flow_steps": "재단\n봉제 1\n봉제 2\n마감\n검사(QC)",
        "equipment": "재단기\n공업용 재봉기 x2\n오버록 미싱\n다리미/프레스\n검사대",
        "takt_time": "목표 산출량 100벌/일, 가동 480분 기준 → 약 4.8분/벌. 병목 공정(봉제)에서 작업 분할로 균형 맞추세요.",
    },
    {
        "title": "U자형 전자 조립 라인 (U-Shaped Assembly)",
        "summary": "작업자가 U 안쪽에 서서 여러 공정을 담당하는 린(Lean) 조립 라인.",
        "description": "투입과 산출 지점이 가까워 한 명의 작업자가 여러 스테이션을 오가며 작업할 수 있습니다. 다품종 소량 생산과 수요 변동 대응에 유리합니다.",
        "industry": "electronics",
        "line_type": "u",
        "scale": "medium",
        "keywords": "전자, 조립, U자형, U-shape, 린, 셀, 컨베이어",
        "image": "u_electronics.png",
        "flow_steps": "투입\n조립 1\n조립 2\n조립 3\n테스트\n포장\n출고",
        "equipment": "부품 공급대\n전동 드라이버 x3\n인서킷 테스터(ICT)\n라벨링기\n포장 스테이션",
        "takt_time": "수요 200대/일, 가동 460분 → 2.3분/대. 작업자 수를 늘리면 타크 타임 단축 가능.",
    },
    {
        "title": "순환형 컨베이어 라인 (Loop Conveyor)",
        "summary": "폐루프 컨베이어를 따라 부품이 순환하는 자동차 부품 조립 라인.",
        "description": "컨베이어가 닫힌 고리(loop)를 이루어 작업물이 순환합니다. 동기화된 연속 흐름 생산에 적합하며, 고정 스테이션에서 반복 작업을 수행합니다.",
        "industry": "auto",
        "line_type": "loop",
        "scale": "medium",
        "keywords": "자동차, 부품, 순환, loop, 컨베이어, 용접",
        "image": "loop_auto.png",
        "flow_steps": "로딩\n용접\n볼팅\n검사\n도장\n서브조립\n피팅\n언로딩",
        "equipment": "로봇 용접기\n볼트 체결 장치\n도장 부스\n비전 검사 카메라\n순환 컨베이어",
        "takt_time": "라인 속도 기준 1.5분/유닛. 도장 건조 시간이 병목이 되지 않도록 버퍼 구간 확보 권장.",
    },
    {
        "title": "셀 방식 식품 가공 (Cell Layout)",
        "summary": "독립된 셀 단위로 세척~포장을 완결하는 식품 가공 배치.",
        "description": "각 셀이 세척·절단·조리·포장 전 공정을 자체적으로 수행하는 독립 단위입니다. 위생 구역 분리와 소규모 다품종 생산에 강점이 있습니다.",
        "industry": "food",
        "line_type": "cell",
        "scale": "small",
        "keywords": "식품, 가공, 셀, cell, 세척, 위생",
        "image": "cell_food.png",
        "flow_steps": "세척\n절단\n조리\n포장",
        "equipment": "세척 싱크\n절단기\n조리 설비(스팀/그릴)\n진공 포장기\n금속 검출기",
        "takt_time": "셀당 50팩/시간 → 1.2분/팩. 셀 수를 늘려 총 생산량을 선형 확장할 수 있습니다.",
    },
    {
        "title": "대형 컨베이어 라인 (Large Conveyor)",
        "summary": "16개 이상 스테이션을 모듈식으로 잇는 대규모 전자 양산 라인.",
        "description": "다수의 스테이션을 직선 컨베이어로 연결한 대량 양산용 레이아웃입니다. 모듈식 구성으로 라인 길이와 공정 수를 유연하게 확장할 수 있습니다.",
        "industry": "electronics",
        "line_type": "straight",
        "scale": "large",
        "keywords": "전자, 대형, 컨베이어, 양산, straight, 모듈",
        "image": "conveyor_electronics_large.png",
        "flow_steps": "S1\nS2\nS3\nS4\nS5\nS6\nS7\nS8 (...16+)",
        "equipment": "메인 컨베이어 시스템\nSMT 마운터\n리플로우 오븐\nAOI 검사기\n자동 포장 라인",
        "takt_time": "수요 1,000대/일, 가동 480분 → 0.48분/대. 스테이션 간 작업량 균형(Line Balancing)이 핵심.",
    },
]


class Command(BaseCommand):
    help = "샘플 레이아웃 데이터를 등록합니다."

    def handle(self, *args, **options):
        media = Path(settings.BASE_DIR) / "seed_images"
        created = 0
        for s in SAMPLES:
            if Layout.objects.filter(title=s["title"]).exists():
                self.stdout.write(f"  (이미 존재) {s['title']}")
                continue
            img_name = s.pop("image")
            layout = Layout(**s)
            img_path = media / img_name
            with open(img_path, "rb") as f:
                layout.image.save(img_name, File(f), save=False)
            layout.save()
            created += 1
            self.stdout.write(self.style.SUCCESS(f"  + 등록: {layout.title}"))
        self.stdout.write(self.style.SUCCESS(f"\n완료! {created}개 등록됨."))
