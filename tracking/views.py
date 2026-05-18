from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
    TemplateView
)

from django.db.models import Q
from django.urls import reverse_lazy

from .models import Entry, Category
from core.mixins import AuthRequiredMixin, OwnerRequiredMixin


# LIST VIEW (SEARCH + FILTER + PAGINATION)
class EntryListView(AuthRequiredMixin, ListView):
    model = Entry
    template_name = "tracking/entry_list.html"
    context_object_name = "entries"
    paginate_by = 10

    def get_queryset(self):
        queryset = Entry.objects.filter(
            user=self.request.user
        ).order_by('-created_at')

        search = self.request.GET.get('search')
        category = self.request.GET.get('category')

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(content__icontains=search)
            )

        if category:
            queryset = queryset.filter(category__id=category)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        return context


# CREATE VIEW
class EntryCreateView(AuthRequiredMixin, CreateView):
    model = Entry
    template_name = "tracking/entry_form.html"
    fields = ['category', 'title', 'content', 'screenshot']
    success_url = reverse_lazy('entry-list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


# UPDATE VIEW (SECURE)
class EntryUpdateView(AuthRequiredMixin, OwnerRequiredMixin, UpdateView):
    model = Entry
    template_name = "tracking/entry_form.html"
    fields = ['category', 'title', 'content', 'screenshot']
    success_url = reverse_lazy('entry-list')


# DELETE VIEW (SECURE)
class EntryDeleteView(AuthRequiredMixin, OwnerRequiredMixin, DeleteView):
    model = Entry
    template_name = "tracking/entry_confirm_delete.html"
    success_url = reverse_lazy('entry-list')


# DASHBOARD
class DashboardView(AuthRequiredMixin, TemplateView):
    template_name = "tracking/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        user = self.request.user

        context['total_entries'] = Entry.objects.filter(user=user).count()
        context['total_categories'] = Category.objects.count()
        context['recent_entries'] = Entry.objects.filter(
            user=user
        ).order_by('-created_at')[:5]

        return context