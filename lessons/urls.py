from django.urls import path
from . import views


urlpatterns = [

    path(
        "",
        views.lesson_home,
        name="lesson_home"
    ),

    path(
        "upload/",
        views.upload_lesson,
        name="upload_lesson"
    ),

    path(
        "view/",
        views.view_lessons,
        name="view_lessons"
    ),

    path(
        "manage/",
        views.manage_lessons,
        name="manage_lessons"
    ),

    path(
        "edit/<int:lesson_id>/",
        views.edit_lesson,
        name="edit_lesson"
    ),

    path(
        "delete/<int:lesson_id>/",
        views.delete_lesson,
        name="delete_lesson"
    ),

]