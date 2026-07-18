from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Quiz, Question, Result
from .forms import QuizForm, QuestionForm


@login_required
def quiz_home(request):

    quizzes = Quiz.objects.all().order_by("-created_at")

    return render(
        request,
        "quizzes/quiz_home.html",
        {
            "quizzes": quizzes
        }
    )


@login_required
def create_quiz(request):

    if request.method == "POST":

        form = QuizForm(request.POST)

        if form.is_valid():

            quiz = form.save(commit=False)

            quiz.teacher = request.user

            quiz.save()

            return redirect("/quizzes/manage/")

    else:

        form = QuizForm()

    return render(
        request,
        "quizzes/create_quiz.html",
        {
            "form": form
        }
    )


@login_required
def manage_quizzes(request):

    quizzes = Quiz.objects.filter(
        teacher=request.user
    ).order_by("-created_at")

    return render(
        request,
        "quizzes/manage.html",
        {
            "quizzes": quizzes
        }
    )


@login_required
def edit_quiz(request, quiz_id):

    quiz = get_object_or_404(
        Quiz,
        id=quiz_id,
        teacher=request.user
    )

    if request.method == "POST":

        form = QuizForm(
            request.POST,
            instance=quiz
        )

        if form.is_valid():

            form.save()

            return redirect("/quizzes/manage/")

    else:

        form = QuizForm(instance=quiz)

    return render(
        request,
        "quizzes/create_quiz.html",
        {
            "form": form
        }
    )


@login_required
def delete_quiz(request, quiz_id):

    quiz = get_object_or_404(
        Quiz,
        id=quiz_id,
        teacher=request.user
    )

    quiz.delete()

    return redirect("/quizzes/manage/")


@login_required
def add_question(request):

    if request.method == "POST":

        form = QuestionForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("/quizzes/manage/")

    else:

        form = QuestionForm()

    return render(
        request,
        "quizzes/add_question.html",
        {
            "form": form
        }
    )


@login_required
def take_quiz(request, quiz_id):

    quiz = get_object_or_404(
        Quiz,
        id=quiz_id
    )

    questions = quiz.questions.all()

    if request.method == "POST":

        score = 0

        for question in questions:

            answer = request.POST.get(
                str(question.id)
            )

            if answer == question.correct_answer:

                score += 1

        Result.objects.create(

            student=request.user,

            quiz=quiz,

            score=score

        )

        return redirect("/students/")

    return render(

        request,

        "quizzes/take_quiz.html",

        {

            "quiz": quiz,

            "questions": questions

        }

    )