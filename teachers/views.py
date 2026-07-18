from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from quizzes.models import Quiz, Result
from lessons.models import Lesson


@login_required
def dashboard(request):

    quizzes = Quiz.objects.filter(
        teacher=request.user
    ).order_by("-id")

    lessons = Lesson.objects.filter(
        teacher=request.user
    ).order_by("-id")

    results = Result.objects.all().order_by("-completed_at")

    return render(
        request,
        "teachers/dashboard.html",
        {
            "quizzes": quizzes,
            "lessons": lessons,
            "results": results,
        }
    )