from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from accounts.models import User


class Recipe(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    ingredients = models.TextField(help_text="List ingredients, one per line or comma-separated")
    instructions = models.TextField()
    image = models.ImageField(upload_to='recipes/', blank=True, null=True)
    seller = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recipes', limit_choices_to={'role': 'seller'})
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    average_rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def update_average_rating(self):
        ratings = self.ratings.all()
        if ratings.exists():
            self.average_rating = ratings.aggregate(models.Avg('rating'))['rating__avg'] or 0.00
            self.save(update_fields=['average_rating'])


class Rating(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='ratings')
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ratings', limit_choices_to={'role': 'customer'})
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['recipe', 'customer']
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.customer.username} rated {self.recipe.title} - {self.rating}/5"
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.recipe.update_average_rating()
    
    def delete(self, *args, **kwargs):
        recipe = self.recipe
        super().delete(*args, **kwargs)
        recipe.update_average_rating()

