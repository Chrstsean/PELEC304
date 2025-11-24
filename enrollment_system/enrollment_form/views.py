# enrollment_enrollment_form/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from .forms import LoginForm, RegisterForm
from django.contrib.auth.forms import PasswordResetForm
from django.contrib.auth.views import PasswordResetView
from django.contrib.auth.views import PasswordResetDoneView
from .forms import EditProfileForm, EditUserForm  # Correct import
from django.contrib.auth.models import User

@login_required
def edit_profile(request):
    if request.method == 'POST':
        user_form = EditUserForm(request.POST, instance=request.user)  # Update user fields (first_name, last_name, email)
        profile_form = EditProfileForm(request.POST, request.FILES, instance=request.user.profile)  # Update profile fields
        
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()  # Save user form
            profile_form.save()  # Save profile form
            return redirect('dashboard')  # Redirect to dashboard after saving
    else:
        user_form = EditUserForm(instance=request.user)  # Pre-fill user form
        profile_form = EditProfileForm(instance=request.user.profile)  # Pre-fill profile form

    return render(request, 'edit_profile.html', {'user_form': user_form, 'profile_form': profile_form})

# Login view
def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('dashboard')
            else:
                return render(request, 'login.html', {'form': form, 'error': 'Invalid credentials'})
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

# Register view
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

# Dashboard view
@login_required
def dashboard_view(request):
    return render(request, 'dashboard.html')

# Profile view
@login_required
def profile_view(request):
    return render(request, 'profile.html', {'user': request.user})

# Logout view
def logout_view(request):
    logout(request)
    return redirect('login')

# Forgot Password view
class ForgotPasswordView(PasswordResetView):
    template_name = 'forgot_password.html'  # Ensure this matches your template path
    email_template_name = 'password_reset_email.html'  # Template for email
    subject_template_name = 'password_reset_subject.txt'  # Email subject
    success_url = reverse_lazy('password_reset_done')  # Redirect after form submission

# Password reset done view
def forgot_password_view(request):
    form = PasswordResetForm()
    return render(request, 'forgot_password.html', {'form': form})

def password_reset_done(request):
    return render(request, 'password_reset_done.html')