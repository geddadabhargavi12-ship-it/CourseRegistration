from django.shortcuts import render
from .forms import StudentForm
def register(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            return render(request, 'confirm.html', {'data': data})
    else:
        form = StudentForm()
    return render(request, 'register.html', {'form': form})