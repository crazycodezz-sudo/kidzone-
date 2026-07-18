from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from quizzes.models import Quiz, Result
from lessons.models import Lesson


@login_required
def dashboard(request):

    if request.user.role != "STUDENT":
        return redirect("/")

    quizzes = Quiz.objects.all().order_by("-id")

    lessons = Lesson.objects.all().order_by("-id")

    results = Result.objects.filter(
        student=request.user
    )

    total_quizzes = results.count()

    if total_quizzes:

        average = sum(
            result.score for result in results
        ) / total_quizzes

    else:

        average = 0

    progress = min(
        total_quizzes * 10,
        100
    )

    return render(
        request,
        "students/dashboard.html",
        {
            "quizzes": quizzes,
            "lessons": lessons,
            "results": results,
            "total_quizzes": total_quizzes,
            "average": round(average, 1),
            "progress": progress,
        }
    )