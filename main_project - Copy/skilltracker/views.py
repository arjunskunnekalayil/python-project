from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def skills_list(request):
    return render(request, "skills/skills_list.html")

@login_required
def skills_detail(request, pk):
    return render(request, "skills/skills_detail.html", {"pk": pk})

@login_required
def skills_create(request):
    return render(request, "skills/skills_create.html")

@login_required
def skills_update(request, pk):
    return render(request, "skills/skills_update.html", {"pk": pk})

@login_required
def skills_delete(request, pk):
    return render(request, "skills/skills_delete.html", {"pk": pk})
