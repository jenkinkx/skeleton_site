from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),   # responds at /catalog/
    # Author list and detail views
    path('authors/', views.AuthorListView.as_view(), name='authors'),
    path('author/<int:pk>/', views.AuthorDetailView.as_view(), name='author-detail'),
    # Book list and detail views
    path('books/', views.BookListView.as_view(), name='books'),
    path('book/<int:pk>/', views.BookDetailView.as_view(), name='book-detail'),
    # Current user's borrowed books
    path('mybooks/', views.LoanedBooksByUserListView.as_view(), name='my-borrowed'),
    # All borrowed books (staff)
    path('borrowed/', views.LoanedBooksAllListView.as_view(), name='all-borrowed'),
    # Renew a specific BookInstance (staff)
    path('book/<uuid:pk>/renew/', views.renew_book_librarian, name='renew-book-librarian'),
    # Author create/update/delete
    path('author/create/', views.AuthorCreate.as_view(), name='author-create'),
    path('author/<int:pk>/update/', views.AuthorUpdate.as_view(), name='author-update'),
    path('author/<int:pk>/delete/', views.AuthorDelete.as_view(), name='author-delete'),
]
