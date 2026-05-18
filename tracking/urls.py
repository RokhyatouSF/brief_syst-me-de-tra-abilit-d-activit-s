from django.urls import path
from .views import (
    EntryListView,
    EntryCreateView,
    EntryUpdateView,
    EntryDeleteView
)

urlpatterns = [
    path('entries/', EntryListView.as_view(), name='entry-list'),
    path('entries/create/', EntryCreateView.as_view(), name='entry-create'),
    path('entries/<int:pk>/edit/', EntryUpdateView.as_view(), name='entry-update'),
    path('entries/<int:pk>/delete/', EntryDeleteView.as_view(), name='entry-delete'),
]