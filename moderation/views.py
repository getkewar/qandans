from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from questions.models import Question, Answer
from .models import Report


# report a question
@login_required
def report_question(request, question_id):

    question = get_object_or_404(Question, id=question_id)

    if request.method == "POST":
        reason = request.POST.get("reason")

        Report.objects.create(
            reported_by=request.user,
            question=question,
            reason=reason
        )

    return redirect(f"/question/{question_id}/")



# report an answer
@login_required
def report_answer(request, answer_id):

    answer = get_object_or_404(Answer, id=answer_id)

    if request.method == "POST":
        reason = request.POST.get("reason")

        Report.objects.create(
            reported_by=request.user,
            answer=answer,
            reason=reason
        )

    return redirect(f"/question/{answer.question.id}/")