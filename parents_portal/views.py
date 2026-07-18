from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from quizzes.models import Result


@login_required
def dashboard(request):

    results = Result.objects.all().order_by("-completed_at")

    return render(
        request,
        "parents/dashboard.html",
        {
            "results": results,
        }
    )