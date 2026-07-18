from django.urls import path
from . import views

urlpatterns = [

    path(
        "",
        views.quiz_home,
        name="quiz_home"
    ),

    path(
        "create/",
        views.create_quiz,
        name="create_quiz"
    ),

    path(
        "manage/",
        views.manage_quizzes,
        name="manage_quizzes"
    ),

    path(
        "edit/<int:quiz_id>/",
        views.edit_quiz,
        name="edit_quiz"
    ),

    path(
        "delete/<int:quiz_id>/",
        views.delete_quiz,
        name="delete_quiz"
    ),

    path(
        "add-question/",
        views.add_question,
        name="add_question"
    ),

    path(
        "take/<int:quiz_id>/",
        views.take_quiz,
        name="take_quiz"
    ),

]