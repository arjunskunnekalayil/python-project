from django.shortcuts import render, get_object_or_404, redirect
from .models import Skill
from .forms import SkillForm

def skill_list(request):
    skills = Skill.objects.all()
    return render(request, "skills/skill_list.html", {"skills": skills})

def skill_detail(request, pk):
    skill = get_object_or_404(Skill, pk=pk)
    return render(request, "skills/skill_detail.html", {"skill": skill})

def skill_create(request):
    if request.method == "POST":
        form = SkillForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("skills:skills_list")
    else:
        form = SkillForm()
    return render(request, "skills/skill_form.html", {"form": form})

def skill_update(request, pk):
    skill = get_object_or_404(Skill, pk=pk)
    if request.method == "POST":
        form = SkillForm(request.POST, instance=skill)
        if form.is_valid():
            form.save()
            return redirect("skills:skills_list")
    else:
        form = SkillForm(instance=skill)
    return render(request, "skills/skill_form.html", {"form": form})

def skill_delete(request, pk):
    skill = get_object_or_404(Skill, pk=pk)
    if request.method == "POST":
        skill.delete()
        return redirect("skills:skills_list")
    return render(request, "skills/skill_confirm_delete.html", {"skill": skill})
