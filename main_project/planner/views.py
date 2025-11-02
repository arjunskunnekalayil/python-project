from django.shortcuts import render, get_object_or_404, redirect
from .models import Plan
from .forms import PlanForm


def plan_list(request):
    plans = Plan.objects.all()
    return render(request, "planner/plan_list.html", {"plans": plans})


def plan_create(request):
    if request.method == "POST":
        form = PlanForm(request.POST)
        if form.is_valid():
            plan = form.save(commit=False)   
            plan.user = request.user         
            plan.save()                      
            return redirect("planner:plan_list")  
    else:
        form = PlanForm()
    return render(request, "planner/plan_form.html", {"form": form})

def plan_update(request, pk):
    plan = get_object_or_404(Plan, pk=pk)
    if request.method == "POST":
        form = PlanForm(request.POST, instance=plan)
        if form.is_valid():
            form.save()
            return redirect("planner:plan_list")
    else:
        form = PlanForm(instance=plan)
    return render(request, "planner/plan_form.html", {"form": form})

# ✅ Delete view
def plan_delete(request, pk):
    plan = get_object_or_404(Plan, pk=pk)
    if request.method == "POST":
        plan.delete()
        return redirect("planner:plan_list")
    return render(request, "planner/plan_confirm_delete.html", {"plan": plan})
