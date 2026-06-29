from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm

def index(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/')

    form = TaskForm()
    tasks = Task.objects.all()

    context = {
        'form': form,
        'tasks': tasks,
    }

    return render(request, 'todo/index.html', context)


def updateTask(request, pk):
    task = get_object_or_404(Task, id=pk)

    form = TaskForm(instance=task)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect('/')

    context = {
        'form': form
    }

    return render(request, 'todo/update.html', context)


def deleteTask(request, pk):
    task = Task.objects.get(id=pk)

    if request.method == "POST":
        task.delete()
        return redirect('/')

    context = {
        'task': task
    }

    return render(request, 'todo/delete.html', context)