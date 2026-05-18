from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied


class AuthRequiredMixin(LoginRequiredMixin):
    login_url = '/accounts/login/'


class OwnerRequiredMixin:
    def dispatch(self, request, *args, **kwargs):

        obj = self.get_object()

        if obj.user != request.user:
            raise PermissionDenied("Accès interdit")

        return super().dispatch(request, *args, **kwargs)