from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Lesson
from .forms import LessonForm


@login_required
def lesson_home(request):

    return render(
        request,
        "lessons/lesson_home.html"
    )


@login_required
def upload_lesson(request):

    if request.method == "POST":

        form = LessonForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            lesson = form.save(commit=False)

            lesson.teacher = request.user

            lesson.save()

            return redirect("/lessons/manage/")

    else:

        form = LessonForm()

    return render(
        request,
        "lessons/upload.html",
        {
            "form": form
        }
    )


@login_required
def view_lessons(request):

    lessons = Lesson.objects.all().order_by("-created_at")

    return render(
        request,
        "lessons/list.html",
        {
            "lessons": lessons
        }
    )


@login_required
def manage_lessons(request):

    lessons = Lesson.objects.filter(
        teacher=request.user
    ).order_by("-created_at")

    return render(
        request,
        "lessons/manage.html",
        {
            "lessons": lessons
        }
    )


@login_required
def edit_lesson(request, lesson_id):

    lesson = get_object_or_404(
        Lesson,
        id=lesson_id,
        teacher=request.user
    )

    if request.method == "POST":

        form = LessonForm(
            request.POST,
            request.FILES,
            instance=lesson
        )

        if form.is_valid():

            form.save()

            return redirect("/lessons/manage/")

    else:

        form = LessonForm(
            instance=lesson
        )

    return render(
        request,
        "lessons/upload.html",
        {
            "form": form
        }
    )


@login_required
def delete_lesson(request, lesson_id):

    lesson = get_object_or_404(
        Lesson,
        id=lesson_id,
        teacher=request.user
    )

    lesson.delete()

    return redirect("/lessons/manage/")