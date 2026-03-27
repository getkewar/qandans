from django import forms
from .models import Question, Answer
from tags.models import Tag


# form to ask a new question
class QuestionForm(forms.ModelForm):

    tags = forms.CharField(help_text="Enter tags separated by commas")

    class Meta:
        model = Question
        fields = ['title', 'description', 'code_snippet', 'tags']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 6}),
            'code_snippet': forms.Textarea(attrs={'rows': 6}),
        }



# form to submit an answer
class AnswerForm(forms.ModelForm):

    class Meta:
        model = Answer
        fields = ['content', 'code_snippet']

        widgets = {
            'content': forms.Textarea(attrs={'rows': 5}),
            'code_snippet': forms.Textarea(attrs={'rows': 6}),
        }