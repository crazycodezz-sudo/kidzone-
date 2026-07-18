from django.db import models
from django.conf import settings



class Lesson(models.Model):

    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="lessons"
    )


    title = models.CharField(
        max_length=200
    )


    description = models.TextField()


    content = models.TextField(
        blank=True
    )


    file = models.FileField(
        upload_to="lessons/",
        blank=True,
        null=True
    )


    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):

        return self.title