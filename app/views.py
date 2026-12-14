from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from .models import  Book, Category
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView



class BookListView(ListView):
    model = Book
    template_name = "app/book_list.html"
    context_object_name = 'books'
    paginate_by = 5


    def get_queryset(self):
        books = Book.objects.select_related("category").order_by("pk")

        search = self.request.GET.get("q", "").strip()
        category = self.request.GET.get("category", "")
        in_stock = self.request.GET.get("in_stock") == "1"

        if search:
            books = books.filter(
                Q(title__icontains=search)
                | Q(author__icontains=search)
            )

        if category:
            books = books.filter(category__slug=category)

        if in_stock:
            books = books.filter(stock__gt=0)

        return books

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = Category.objects.order_by("name")
        context["search"] = self.request.GET.get("q", "")
        context["selected_category"] = self.request.GET.get("category", "")
        context["in_stock"] = self.request.GET.get("in_stock") == "1"

        params = self.request.GET.copy()
        params.pop("page", None)
        context["filter_query"] = params.urlencode()

        return context

class BookDetailView(DetailView):
    model = Book
    queryset = Book.objects.select_related("category")
    template_name = "app/book_details.html"
    context_object_name = "book"


class BookFormMixin:
    model = Book
    fields = [
        "title",
        "author",
        "price",
        "description",
        "stock",
        "category",
    ]
    template_name = "app/book_form.html"
    success_url = reverse_lazy("app:book_list")

    def get_form(self, form_class=None):
        form = super().get_form(form_class)

        for field in form.fields.values():
            field.widget.attrs["class"] = "form-control"

        return form


class BookCreateView(LoginRequiredMixin, PermissionRequiredMixin, BookFormMixin, CreateView):
    permission_required = 'app.add_book'


class BookUpdateView(LoginRequiredMixin, PermissionRequiredMixin, BookFormMixin, UpdateView):
    permission_required = 'app.change_book'

class BookDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'app.delete_book'
    model = Book
    template_name = "app/book_confirm_delete.html"
    context_object_name = "book"
    success_url = reverse_lazy("app:book_list")
