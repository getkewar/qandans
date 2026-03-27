from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required

from questions.models import Question, Answer
from .forms import RegisterForm, ProfileForm
from .models import Profile


# =========================
# USER REGISTRATION
# =========================
def register_view(request):

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'].strip(),
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )

            # create profile for user
            Profile.objects.create(user=user)

            # auto login after register
            login(request, user)
            return redirect('/')

    else:
        form = RegisterForm()

    return render(request, 'auth/register.html', {'form': form})


# =========================
# USER LOGIN
# =========================
def login_view(request):

    error = None

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('/')
        else:
            error = "Invalid username or password"

    return render(request, 'auth/login.html', {'error': error})


# =========================
# USER LOGOUT
# =========================
def logout_view(request):
    logout(request)
    return redirect('/accounts/login/')


# =========================
# USER PROFILE
# =========================
@login_required
def profile_view(request):

    profile, created = Profile.objects.get_or_create(user=request.user)

    user_questions = Question.objects.filter(author=request.user).order_by('-created_at')
    user_answers = Answer.objects.filter(author=request.user).order_by('-created_at')

    context = {
        'profile': profile,
        'questions': user_questions,
        'answers': user_answers
    }

    return render(request, 'profile/profile.html', context)


# =========================
# EDIT PROFILE
# =========================
@login_required
def edit_profile(request):

    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)

        if form.is_valid():
            form.save()
            return redirect('/accounts/profile/')

    else:
        form = ProfileForm(instance=profile)

    return render(request, 'profile/edit_profile.html', {'form': form})