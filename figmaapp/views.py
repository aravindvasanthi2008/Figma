from django.shortcuts import render, redirect
from django.contrib import messages

def home(request):
    return render(request, 'figmaapp/index.html')


def register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        event = request.POST.get('event')

        if name and email and phone and event:
            messages.success(
                request,
                'Registration successful! Thank you, ' + name
            )
            return redirect('home')

        messages.error(request, 'Please fill all the fields.')

    return redirect('home')