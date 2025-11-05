from rest_framework import serializers
from .models import Book, Author, Review

class SerializerAuthor(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = "__all__"

class SerializerBook(serializers.ModelSerializer):
    # SerializerMethodField permite crear campos calculados dinamicamente en el serializador
    # aqui se usa para incluir las 5 reseñas mas recientes de cada libro sin necesidad de una relacion anidada compleja
    recent_reviews = serializers.SerializerMethodField()
    author_name = serializers.ReadOnlyField(source='author.name')

    def get_recent_reviews(self, obj):
        reviews = obj.reviews.order_by('-date')[:5]
        return SerializerReview(reviews, many=True).data

    class Meta:
        model = Book
        fields = "__all__"

class SerializerReview(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = "__all__"