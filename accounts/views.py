import logging

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.models import Group
from django.db import transaction
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import RegisterForm

logger = logging.getLogger(__name__)


class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('app:book_list')

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('app:book_list')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        with transaction.atomic():
            response = super().form_valid(form)
            readers, _ = Group.objects.get_or_create(name='Читатели')
            self.object.groups.add(readers)
        login(self.request, self.object)
        messages.success(self.request, 'Регистрация завершена. Добро пожаловать!')
        logger.info('User registered user_id=%s', self.object.pk)
        return response
