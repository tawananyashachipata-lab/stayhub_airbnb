from django.db import models
from django.urls import reverse

class Place(models.Model):
    CITY_CHOICES = [
        ('Victoria Falls', 'Victoria Falls'),
        ('Bulawayo', 'Bulawayo'),
        ('Pretoria', 'Pretoria'),
    ]
    
    CITY_IMAGES = {
        'Victoria Falls': 'https://images.unsplash.com/photo-1566516974958-abf37a5c7b2d?w=600&h=400&fit=crop',
        'Bulawayo': 'https://images.unsplash.com/photo-1518893494183-19971f07199c?w=600&h=400&fit=crop',
        'Pretoria': 'https://images.unsplash.com/photo-1419928899805-8d5a6a9d1beb?w=600&h=400&fit=crop',
    }

    title = models.CharField(max_length=200)
    city = models.CharField(max_length=50, choices=CITY_CHOICES, default='Victoria Falls')
    price = models.DecimalField(max_digits=8, decimal_places=2, default=120.00)
    bedrooms = models.IntegerField(default=2)
    bathrooms = models.IntegerField(default=1)
    description = models.TextField(default="Beautiful place with great views")
    image = models.ImageField(upload_to='places/', blank=True, null=True)
    likes = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def image_url(self):
        if self.image:
            return self.image.url
        return self.CITY_IMAGES.get(self.city, 'https://images.unsplash.com/photo-1484154218962-a197022b5858?w=600&h=400&fit=crop')

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} - {self.city}"

    def get_absolute_url(self):
        return reverse('detail', kwargs={'pk': self.pk})

class Reservation(models.Model):
    place = models.ForeignKey(Place, on_delete=models.CASCADE, related_name='reservations')
    name = models.CharField(max_length=50)
    email = models.EmailField()
    age = models.IntegerField()
    link = models.URLField(blank=True, null=True)
    check_in = models.DateField()
    check_out = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.place.title}"