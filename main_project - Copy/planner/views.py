from django.shortcuts import render, get_object_or_404, redirect
from .models import Plan

def plan_list(request):
    plans = Plan.objects.all()
    return render(request, "planner/plan_list.html", {"plans": plans})

def plan_detail(request, pk):
    plan = get_object_or_404(Plan, pk=pk)
    return render(request, "planner/plan_detail.html", {"plan": plan})

def plan_create(request):
    return render(request, "planner/plan_form.html")

def plan_update(request, pk):
    plan = get_object_or_404(Plan, pk=pk)
    return render(request, "planner/plan_form.html", {"plan": plan})

def plan_delete(request, pk):
    plan = get_object_or_404(Plan, pk=pk)
    return render(request, "planner/plan_confirm_delete.html", {"plan": plan})
