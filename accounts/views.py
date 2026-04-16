from urllib import response
from django.shortcuts import redirect, render
from django.contrib import messages

from accounts.utils import send_verification_email
from .forms import CustomUserRegistrationForm
# from .utils import send_verification_email

# Create your views here.

from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def user_signup(request):
    if request.method == 'POST':
        form = CustomUserRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            send_verification_email(request, user)
            messages.success(request, 'Account created successfully! Please check your email to verify your account.')
            # return response({'success': 'Account created successfully! Please check your email to verify your account.'})
    else:
        # return response({'error': 'your method is not post'})
        form = CustomUserRegistrationForm()