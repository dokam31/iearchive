from django.db import models


class Layout(models.Model):
    """하나의 표준 IE 라인 레이아웃 템플릿."""

    INDUSTRY_CHOICES = [
        ("apparel", "의류/재봉"),
        ("electronics", "전자/조립"),
        ("auto", "자동차 부품"),
        ("food", "식품 가공"),
    ]
    LINE_TYPE_CHOICES = [
        ("straight", "일자형 (Straight)"),
        ("u", "U자형"),
        ("loop", "순환형 (Loop)"),
        ("cell", "셀 (Cell)형"),
    ]
    SCALE_CHOICES = [
        ("small", "소형 (공정 5개 이하)"),
        ("medium", "중형 (6~15개)"),
        ("large", "대형 (16개 이상)"),
    ]

    title = models.CharField("제목", max_length=120)
    summary = models.CharField("한 줄 요약", max_length=300)
    description = models.TextField("상세 설명", blank=True)

    industry = models.CharField("산업군", max_length=20, choices=INDUSTRY_CHOICES)
    line_type = models.CharField("라인 형태", max_length=20, choices=LINE_TYPE_CHOICES)
    scale = models.CharField("규모", max_length=20, choices=SCALE_CHOICES)

    keywords = models.CharField("키워드", max_length=300, blank=True)

    image = models.ImageField("레이아웃 이미지", upload_to="layouts/")

    flow_steps = models.TextField(
        "공정 순서 (한 줄에 하나씩)", blank=True,
        help_text="예) 재단\n봉제1\n봉제2\n검사",
    )
    equipment = models.TextField(
        "표준 설비 리스트 (한 줄에 하나씩)", blank=True,
    )
    takt_time = models.CharField("예상 타크 타임 가이드", max_length=200, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    def flow_list(self):
        return [s.strip() for s in self.flow_steps.splitlines() if s.strip()]

    def equipment_list(self):
        return [s.strip() for s in self.equipment.splitlines() if s.strip()]

    def keyword_list(self):
        return [k.strip() for k in self.keywords.split(",") if k.strip()]
