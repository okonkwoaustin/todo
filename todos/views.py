from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from .models import Todo


class TodoListView(ListView):
    """List all the todos."""

    model = Todo
    template_name = "todos/todo_list.html"
    context_object_name = "todos"


class TodoDetailView(LoginRequiredMixin, UserPassesTestMixin, DetailView):
    """Get a single todo detail"""
    model = Todo
    template_name = "todos/todo_detail.html"

    def test_func(self):
        obj = self.get_object()
        return obj.user == self.request.user


class TodoCreateView(LoginRequiredMixin,CreateView):
    """Create a todo"""

    model = Todo
    template_name = "todos/todo_create.html"
    fields = "__all__"
    success_url = reverse_lazy("home")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class TodoUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    """Update todo"""
    model = Todo
    fields = "__all__"
    template_name = "todos/todo_update.html"
    success_url = reverse_lazy("home")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def test_func(self):
        obj = self.get_object()
        return obj.user == self.request.user

class TodoDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    """Delete a todo"""
    model = Todo
    template_name = "todos/todo_delete.html"
    success_url = reverse_lazy("home")

    def test_func(self):
        obj = self.get_object()
        return obj.user == self.request.user