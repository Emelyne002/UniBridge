
from django.shortcuts import render
from .forms import RegistrationForm


def register(request, role):

    # Only students and lecturers can register themselves
    if role not in ['STUDENT', 'LECTURER']:
        return render(request, 'myapp/registration_error.html')

    if request.method == 'POST':

        form = RegistrationForm(request.POST)

        if form.is_valid():

            user = form.save(commit=False)

            # Assign the appropriate user role
            user.role = role

            user.save()

            return render(
                request,
                'myapp/registration_success.html'
            )

    else:
        form = RegistrationForm()

    return render(
        request,
        'myapp/register.html',
        {
            'form': form,
            'role': role
        }
    )
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to our application!")


from django.shortcuts import render


def home(request):
    return render(request, 'myapp/home.html')
