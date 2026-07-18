from django import forms
from .models import Quiz, Question



class QuizForm(forms.ModelForm):

    class Meta:

        model = Quiz

        fields = [
            "title",
            "description",
        ]

        widgets = {

            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Quiz title"
                }
            ),


            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Quiz description"
                }
            ),

        }




class QuestionForm(forms.ModelForm):

    class Meta:

        model = Question

        fields = [

            "quiz",
            "question_text",
            "option_a",
            "option_b",
            "option_c",
            "option_d",
            "correct_answer",

        ]


        widgets = {


            "question_text": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter question"
                }
            ),



            "option_a": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Option A"
                }
            ),



            "option_b": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Option B"
                }
            ),



            "option_c": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Option C"
                }
            ),



            "option_d": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Option D"
                }
            ),

        }