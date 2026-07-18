from django.contrib import admin
from django.urls import path, include

from django.conf import settings
from django.conf.urls.static import static

from . import views


urlpatterns = [

    path(
        "",
        views.home,
        name="home"
    ),


    path(
        "admin/",
        admin.site.urls
    ),


    path(
        "accounts/",
        include("accounts.urls")
    ),


    path(
        "students/",
        include("students.urls")
    ),


    path(
        "teachers/",
        include("teachers.urls")
    ),


    path(
        "parents/",
        include("parents_portal.urls")
    ),


    path(
        "quizzes/",
        include("quizzes.urls")
    ),


    path(
        "lessons/",
        include("lessons.urls")
    ),


    # ==========================
    # KidZone AI Buddy
    # ==========================

    path(
        "ai/",
        include("ai_assistant.urls")
    ),

]



# ==========================
# Uploaded Files / Documents
# ==========================

if settings.DEBUG:

    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )