from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import viewsets
from rest_framework.decorators import action
from django.db.models import Avg
from .serializer import SerializerAuthor, SerializerBook, SerializerReview
from .models import Book, Author, Review
from django_filters import rest_framework as filters

class AuthorViewSet(viewsets.ModelViewSet):
    serializer_class = SerializerAuthor
    queryset = Author.objects.all()

class ReviewViewSet(viewsets.ModelViewSet):
    serializer_class = SerializerReview
    queryset = Review.objects.all()

class BookFilter(filters.FilterSet):
    # filtro personalizado para buscar libros por año de publicacion usando django-filter
    # esto permite consultas como ?year=1967 para filtrar libros publicados en ese año
    year = filters.NumberFilter(field_name='published_date', lookup_expr='year')

    class Meta:
        model = Book
        fields = ['author', 'year']

class BookViewSet(viewsets.ModelViewSet):
    serializer_class = SerializerBook
    queryset = Book.objects.all().order_by('id')
    filterset_class = BookFilter
    # ordering_fields permite ordenar los resultados por campos especificos usando parametros de consulta como ?ordering=title o ?ordering=-published_date
    # esto facilita la organización de los datos sin necesidad de logica adicional en el frontend
    ordering_fields = ['title', 'published_date']
    ordering = ['id']  # Orden predeterminado por ID

    def get_queryset(self):
        if self.request.query_params.get('recent'):
            return Book.objects.order_by('-created_at')[:10]
        return Book.objects.all().order_by('id')

    # @action permite crear rutas personalizadas en el ViewSet, como esta que calcula el rating promedio de un libro especifico
    # se accede con GET a /api/books/{id}/average_rating/, sirve para endpoints especificos sin un modelo dedicado
    @action(detail=True, methods=['get'])
    def average_rating(self, request, pk=None):
        book = self.get_object()
        avg = book.reviews.aggregate(Avg('rating'))['rating__avg']
        return Response({'average_rating': avg})

