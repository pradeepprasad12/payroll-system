from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from .forms import SignupForm

def signup_view(request):
    form = SignupForm(request.POST or None)
    if form.is_valid():
        user = form.save(commit=False)
        user.set_password(form.cleaned_data['password'])
        user.save()
        return redirect('login')
    return render(request, 'accounts/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('dashboard')
    return render(request, 'accounts/login.html')

@login_required
def dashboard(request):
    if request.user.role == 'admin':
        return render(request, 'dashboard_admin.html')
    return render(request, 'dashboard_employee.html')


from payroll.models import Payroll

@login_required
def dashboard(request):
    if request.user.role == 'admin':
        return render(request, 'dashboard_admin.html')

    payrolls = Payroll.objects.filter(employee=request.user)
    return render(request, 'accounts/dashboard_employee.html', {
        'payrolls': payrolls
    })
