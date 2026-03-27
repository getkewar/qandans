from django.shortcuts import render, get_object_or_404
from .models import Tag
from questions.models import Question


# show all tags
def tag_list(request):

    tags = Tag.objects.all()

    context = {
        'tags': tags
    }

    return render(request, 'tags/tags.html', context)



# show questions for a specific tag
def tag_detail(request, tag_name):

    tag = get_object_or_404(Tag, name=tag_name)

    questions = Question.objects.filter(tags=tag)

    context = {
        'tag': tag,
        'questions': questions
    }

    return render(request, 'tags/tag_detail.html', context)