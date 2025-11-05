from biblioteca.models import Author, Book, Review

# Crear autores
authors = [
    Author.objects.create(name="Gabriel García Márquez", nationality="Colombiana"),
    Author.objects.create(name="Isabel Allende", nationality="Chilena"),
    Author.objects.create(name="Mario Vargas Llosa", nationality="Peruana"),
    Author.objects.create(name="Julio Cortázar", nationality="Argentina"),
    Author.objects.create(name="Pablo Neruda", nationality="Chilena"),
    Author.objects.create(name="Jorge Luis Borges", nationality="Argentina"),
    Author.objects.create(name="Carlos Fuentes", nationality="Mexicana"),
    Author.objects.create(name="Octavio Paz", nationality="Mexicana"),
    Author.objects.create(name="Eduardo Galeano", nationality="Uruguaya"),
    Author.objects.create(name="Clarice Lispector", nationality="Brasileña"),
]

# Crear libros
books = [
    Book.objects.create(title="Cien Años de Soledad", author=authors[0], published_date="1967-05-30", abstract="Una novela que narra la historia de la familia Buendía en el pueblo ficticio de Macondo."),
    Book.objects.create(title="La Casa de los Espíritus", author=authors[1], published_date="1982-01-01", abstract="Una saga familiar que mezcla realismo mágico con la historia política de Chile."),
    Book.objects.create(title="La Ciudad y los Perros", author=authors[2], published_date="1963-01-01", abstract="Una crítica a la sociedad peruana a través de la vida en un colegio militar."),
    Book.objects.create(title="Rayuela", author=authors[3], published_date="1963-01-01", abstract="Una novela experimental sobre la identidad y el exilio."),
    Book.objects.create(title="Veinte Poemas de Amor y una Canción Desesperada", author=authors[4], published_date="1924-01-01", abstract="Una colección de poemas que exploran el amor y la pasión."),
    Book.objects.create(title="El Aleph", author=authors[5], published_date="1949-01-01", abstract="Una colección de cuentos cortos con temas filosóficos y fantásticos."),
    Book.objects.create(title="La Muerte de Artemio Cruz", author=authors[6], published_date="1962-01-01", abstract="Una reflexión sobre la Revolución Mexicana y la corrupción."),
    Book.objects.create(title="El Laberinto de la Soledad", author=authors[7], published_date="1950-01-01", abstract="Un ensayo sobre la identidad mexicana."),
    Book.objects.create(title="Las Venas Abiertas de América Latina", author=authors[8], published_date="1971-01-01", abstract="Un análisis histórico y económico de la explotación en América Latina."),
    Book.objects.create(title="La Hora de la Estrella", author=authors[9], published_date="1977-01-01", abstract="Una novela introspectiva sobre la marginalidad y la escritura."),
]

# Crear reseñas
reviews = [
    Review.objects.create(book=books[0], text="Una obra maestra de la literatura latinoamericana.", rating=5.0),
    Review.objects.create(book=books[1], text="Una narrativa cautivadora y emotiva.", rating=4.5),
    Review.objects.create(book=books[2], text="Una crítica social profunda y realista.", rating=4.0),
    Review.objects.create(book=books[3], text="Innovadora y desafiante para el lector.", rating=4.5),
    Review.objects.create(book=books[4], text="Poesía que toca el alma con intensidad.", rating=5.0),
    Review.objects.create(book=books[5], text="Cuentos fascinantes y llenos de misterio.", rating=4.5),
    Review.objects.create(book=books[6], text="Una mirada cruda a la historia mexicana.", rating=4.0),
    Review.objects.create(book=books[7], text="Reflexiones profundas sobre la cultura.", rating=4.5),
    Review.objects.create(book=books[8], text="Un libro esencial para entender América Latina.", rating=5.0),
    Review.objects.create(book=books[9], text="Emotivo y profundamente humano.", rating=4.5),
]