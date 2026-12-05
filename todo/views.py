from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Case, Count, IntegerField, Value, When
from django.utils import timezone

from .forms import SignUpForm, TodoForm
from .models import Todo

def signup(request):
    if request.user.is_authenticated:
        return redirect("todo")
    form = SignUpForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Your account is ready.")
        return redirect("todo")
    return render(request, "registration/signup.html", {"form": form})


@login_required
def index(request):
    if request.method == "POST":
        form = TodoForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user
            task.save()
            messages.success(request, "Task added to your list.")
            return redirect("todo")
    else:
        form = TodoForm()

    view = request.GET.get("view", "all")
    category = request.GET.get("category")
    priority = request.GET.get("priority")
    sort = request.GET.get("sort", "newest")

    item_list = Todo.objects.filter(owner=request.user)

    if sort == "priority":
        item_list = item_list.annotate(
            priority_rank=Case(
                When(priority="high", then=Value(0)),
                When(priority="medium", then=Value(1)),
                When(priority="low", then=Value(2)),
                default=Value(3),
                output_field=IntegerField(),
            )
        ).order_by("completed", "priority_rank", "date")
    elif sort == "due":
        item_list = item_list.order_by("completed", "date")
    else:
        item_list = item_list.order_by("completed", "-date")

    user_tasks = Todo.objects.filter(owner=request.user)
    total_tasks = user_tasks.count()
    completed_tasks = user_tasks.filter(completed=True).count()
    active_tasks = total_tasks - completed_tasks
    progress = round((completed_tasks / total_tasks) * 100) if total_tasks else 0
    category_stats = user_tasks.values("category").annotate(total=Count("id"))
    category_counts = {row["category"]: row["total"] for row in category_stats}

    page = {
        "forms": form,
        "list": item_list,
        "total_tasks": total_tasks,
        "active_tasks": active_tasks,
        "completed_tasks": completed_tasks,
        "progress": progress,
        "category_counts": category_counts,
        "current_view": view,
        "current_category": category or "",
        "current_priority": priority or "",
        "current_sort": sort,
        "title": "Metrica",
    }
    return render(request, 'todo/index.html', page)

@login_required
def remove(request, item_id):
    if request.method != "POST":
        return redirect("todo")
    item = get_object_or_404(Todo, id=item_id, owner=request.user)
    item.delete()
    messages.info(request, "Task removed.")
    return redirect("todo")

@login_required
def toggle(request, item_id):
    if request.method != "POST":
        return redirect("todo")
    item = get_object_or_404(Todo, id=item_id, owner=request.user)
    item.completed = not item.completed
    item.save(update_fields=["completed"])
    messages.success(request, "Task marked complete." if item.completed else "Task moved back to active.")
    return redirect("todo")

@login_required
def clear_completed(request):
    if request.method == "POST":
        deleted, _ = Todo.objects.filter(owner=request.user, completed=True).delete()
        if deleted:
            messages.success(request, "Completed tasks cleared.")
    return redirect("todo")

@login_required
def edit(request, item_id):
    item = get_object_or_404(Todo, id=item_id, owner=request.user)
    if request.method == "POST":
        form = TodoForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, "Task updated.")
            return redirect("todo")
    else:
        form = TodoForm(instance=item)
    return render(request, "todo/edit.html", {"forms": form, "item": item, "title": "Edit task"})

@login_required
def detail(request, item_id):
    item = get_object_or_404(Todo, id=item_id, owner=request.user)
    return render(request, "todo/detail.html", {"item": item, "title": item.title})