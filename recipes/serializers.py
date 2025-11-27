from rest_framework import serializers
from .models import Recipe, Rating
from accounts.serializers import UserSerializer


class RecipeSerializer(serializers.ModelSerializer):
    seller = UserSerializer(read_only=True)
    seller_id = serializers.PrimaryKeyRelatedField(
        queryset=None, 
        source='seller', 
        write_only=True,
        required=False
    )
    
    class Meta:
        model = Recipe
        fields = ('id', 'title', 'description', 'ingredients', 'instructions', 
                 'image', 'seller', 'seller_id', 'average_rating', 'created_at', 'updated_at')
        read_only_fields = ('id', 'average_rating', 'created_at', 'updated_at')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.context.get('request'):
            user = self.context['request'].user
            if hasattr(user, 'is_seller') and user.is_seller:
                from accounts.models import User
                self.fields['seller_id'].queryset = User.objects.filter(role='seller')


class RatingSerializer(serializers.ModelSerializer):
    customer = UserSerializer(read_only=True)
    recipe_title = serializers.CharField(source='recipe.title', read_only=True)
    
    class Meta:
        model = Rating
        fields = ('id', 'recipe', 'recipe_title', 'customer', 'rating', 'comment', 'created_at', 'updated_at')
        read_only_fields = ('id', 'customer', 'created_at', 'updated_at')

