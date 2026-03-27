

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Answer, Comment
from notifications.models import Notification

from .models import Question, Answer
from .forms import QuestionForm, AnswerForm
from accounts.models import Profile


# homepage - list all questions
@login_required
def home(request):

    questions = Question.objects.all().order_by('-created_at')

    context = {
        'questions': questions
    }

    return render(request, 'questions/home.html', context)



# ask question
@login_required
def ask_question(request):

    if request.method == 'POST':
        form = QuestionForm(request.POST)

        if form.is_valid():
            question = form.save(commit=False)
            question.author = request.user
            question.save()

            tags_input = form.cleaned_data['tags']
            tag_list = [tag.strip() for tag in tags_input.split(',')]

            from tags.models import Tag

            for tag_name in tag_list:
                tag, created = Tag.objects.get_or_create(name=tag_name)
                question.tags.add(tag)

            # notify all other users
            from django.contrib.auth.models import User

            users = User.objects.exclude(id=request.user.id)

            for user in users:
                Notification.objects.create(
                    user=user,
                    message=f"{request.user.username} posted a new question",
                    link=f"/question/{question.id}/"
                )

            return redirect('/')

    else:
        form = QuestionForm()

    return render(request, 'questions/ask_question.html', {'form': form})


# question detail page
def question_detail(request, question_id):

    question = get_object_or_404(Question, id=question_id)

    answers = Answer.objects.filter(question=question)

    form = AnswerForm()

    context = {
        'question': question,
        'answers': answers,
        'form': form
    }

    return render(request, 'questions/question_detail.html', context)



# post answer
@login_required
def post_answer(request, question_id):

    question = get_object_or_404(Question, id=question_id)

    if request.method == 'POST':

        form = AnswerForm(request.POST)

        if form.is_valid():

            answer = form.save(commit=False)
            answer.author = request.user
            answer.question = question
            answer.save()

            # create notification for question owner
            if request.user != question.author:
                Notification.objects.create(
                    user=question.author,
                    message=f"{request.user.username} answered your question",
                    link=f"/question/{question.id}/"
                )

    return redirect(f'/question/{question_id}/')



# accept answer
@login_required
def accept_answer(request, answer_id):

    answer = get_object_or_404(Answer, id=answer_id)
    question = answer.question

    
    if request.user != answer.author:

        question.accepted_answer = answer
        question.save()

        Notification.objects.create(
            user=answer.author,
            message=f"Your answer was accepted",
            link=f"/question/{question.id}/"
        )

        profile = Profile.objects.get(user=answer.author)
        profile.reputation += 15
        profile.save()

    return redirect(f'/question/{question.id}/')

@login_required
def upvote_answer(request, answer_id):

    answer = get_object_or_404(Answer, id=answer_id)

    answer.votes += 1
    answer.save()

    if request.user != answer.author:
        Notification.objects.create(
            user=answer.author,
            message=f"{request.user.username} upvoted your answer",
            link=f"/question/{answer.question.id}/"
        )

        # reputation increase
        profile = Profile.objects.get(user=answer.author)
        profile.reputation += 10
        profile.save()

    return redirect(f'/question/{answer.question.id}/')


@login_required
def downvote_answer(request, answer_id):

    answer = get_object_or_404(Answer, id=answer_id)

    answer.votes -= 1
    answer.save()

    if request.user != answer.author:
        Notification.objects.create(
            user=answer.author,
            message=f"{request.user.username} downvoted your answer",
            link=f"/question/{answer.question.id}/"
        )

        # reputation decrease
        profile = Profile.objects.get(user=answer.author)
        profile.reputation -= 2
        profile.save()

    return redirect(f'/question/{answer.question.id}/')


@login_required
def add_comment(request, answer_id):

    answer = get_object_or_404(Answer, id=answer_id)

    if request.method == "POST":
        content = request.POST.get("content")

        comment = Comment.objects.create(
            answer=answer,
            author=request.user,
            content=content
        )

        # notify answer author
        if request.user != answer.author:
            Notification.objects.create(
                user=answer.author,
                message=f"{request.user.username} commented on your answer",
                link=f"/question/{answer.question.id}/"
            )

    return redirect(f'/question/{answer.question.id}/')