from django.shortcuts import render, redirect
from .forms import LeadForm
from .utils import add_to_google_sheet

def home(request):
    return render(request, 'home.html')

def services(request):
    return render(request, 'services.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    if request.method == 'POST':
        form = LeadForm(request.POST)
        if form.is_valid():
            form.save()
            add_to_google_sheet(form.cleaned_data)  # currently does nothing
            return redirect('home')
    else:
        form = LeadForm()
    return render(request, 'contact.html', {'form': form})
