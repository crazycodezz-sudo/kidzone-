from django.db import models
from django.conf import settings



class Quiz(models.Model):

    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="created_quizzes"
    )


    title = models.CharField(
        max_length=200
    )


    description = models.TextField(
        blank=True
    )


    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):

        return self.title




class Question(models.Model):

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name="questions"
    )


    question_text = models.CharField(
        max_length=500
    )


    option_a = models.CharField(
        max_length=200
    )


    option_b = models.CharField(
        max_length=200
    )


    option_c = models.CharField(
        max_length=200
    )


    option_d = models.CharField(
        max_length=200
    )


    correct_answer = models.CharField(
        max_length=1,
        choices=[
            ("A","A"),
            ("B","B"),
            ("C","C"),
            ("D","D"),
        ]
    )


    def __str__(self):

        return self.question_text




class Result(models.Model):

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="quiz_results"
    )


    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE
    )


    score = models.IntegerField(
        default=0
    )


    completed_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):

        return f"{self.student.username} - {self.quiz.title}"