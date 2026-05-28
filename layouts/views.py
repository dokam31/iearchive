from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import Layout


@login_required
def layout_list(request):
    """검색 + 다중 필터링이 적용된 레이아웃 목록 화면."""
    qs = Layout.objects.all()

    # 1) 키워드 검색
    keyword = request.GET.get("q", "").strip()
    if keyword:
        qs = qs.filter(
            Q(title__icontains=keyword)
            | Q(summary__icontains=keyword)
            | Q(description__icontains=keyword)
            | Q(keywords__icontains=keyword)
        )

    # 2) 다중 필터 (Facet Filter) - 체크박스로 여러 개 선택 가능
    industries = request.GET.getlist("industry")
    if industries:
        qs = qs.filter(industry__in=industries)

    line_types = request.GET.getlist("line_type")
    if line_types:
        qs = qs.filter(line_type__in=line_types)

    scales = request.GET.getlist("scale")
    if scales:
        qs = qs.filter(scale__in=scales)

    context = {
        "layouts": qs,
        "keyword": keyword,
        # 필터 선택지를 템플릿에 전달 (현재 선택 여부 포함)
        "industry_choices": Layout.INDUSTRY_CHOICES,
        "line_type_choices": Layout.LINE_TYPE_CHOICES,
        "scale_choices": Layout.SCALE_CHOICES,
        "selected_industries": industries,
        "selected_line_types": line_types,
        "selected_scales": scales,
        "total": qs.count(),
    }
    return render(request, "layouts/list.html", context)


@login_required
def layout_detail(request, pk):
    """선택한 레이아웃의 상세 보기 화면."""
    layout = get_object_or_404(Layout, pk=pk)
    return render(request, "layouts/detail.html", {"layout": layout})
