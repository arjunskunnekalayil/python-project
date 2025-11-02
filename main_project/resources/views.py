from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Resource
from .forms import ResourceForm

@login_required
def resource_list(request):
    resources = Resource.objects.filter(user=request.user)
    return render(request, "resources/resource_list.html", {"resources": resources})

@login_required
def resource_detail(request, pk):
    resource = get_object_or_404(Resource, pk=pk, user=request.user)
    return render(request, "resources/resource_detail.html", {"resource": resource})

@login_required
def resource_create(request):
    if request.method == "POST":
        form = ResourceForm(request.POST)
        if form.is_valid():
            resource = form.save(commit=False)
            resource.user = request.user  # auto-assign logged in user
            resource.save()
            return redirect("resources:resource_list")
    else:
        form = ResourceForm()
    return render(request, "resources/resource_form.html", {"form": form})

@login_required
def resource_update(request, pk):
    resource = get_object_or_404(Resource, pk=pk, user=request.user)
    if request.method == "POST":
        form = ResourceForm(request.POST, instance=resource)
        if form.is_valid():
            form.save()
            return redirect("resources:resource_list")
    else:
        form = ResourceForm(instance=resource)
    return render(request, "resources/resource_form.html", {"form": form})

@login_required
def resource_delete(request, pk):
    resource = get_object_or_404(Resource, pk=pk, user=request.user)
    if request.method == "POST":
        resource.delete()
        return redirect("resources:resource_list")
    return render(request, "resources/resource_confirm_delete.html", {"resource": resource})
