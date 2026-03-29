from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Sum
from django.views.generic import TemplateView

from .models import Asset, Department


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = "dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["total_asset_value"] = Asset.objects.aggregate(total=Sum("replacement_cost"))["total"] or 0

        dept_qs = (
            Department.objects
            .annotate(total_cost=Sum("users__assets__replacement_cost"))
            .filter(total_cost__isnull=False)
            .order_by("name")
        )

        context["cost_by_department"] = [
            {"name": dept.name, "total_cost": dept.total_cost or 0}
            for dept in dept_qs
        ]

        return context
