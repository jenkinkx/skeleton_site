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
]
