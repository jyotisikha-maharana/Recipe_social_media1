from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Recipe, Rating
from .serializers import RecipeSerializer, RatingSerializer
from .permissions import SellerCreateRecipe, CustomerRateOnly


class RecipeViewSet(viewsets.ModelViewSet):
    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, SellerCreateRecipe]
    
    def get_permissions(self):
        if self.action == 'create':
            return [IsAuthenticatedOrReadOnly(), SellerCreateRecipe()]
        return super().get_permissions()
    
    def perform_create(self, serializer):
        serializer.save(seller=self.request.user)
    
    @action(detail=True, methods=['post'], permission_classes=[CustomerRateOnly])
    def rate(self, request, pk=None):
        recipe = self.get_object()
        customer = request.user
        
        # Check if rating already exists
        rating, created = Rating.objects.get_or_create(
            recipe=recipe,
            customer=customer,
            defaults={'rating': request.data.get('rating'), 'comment': request.data.get('comment', '')}
        )
        
        if not created:
            rating.rating = request.data.get('rating', rating.rating)
            rating.comment = request.data.get('comment', rating.comment)
            rating.save()
        
        serializer = RatingSerializer(rating)
        return Response(serializer.data, status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)
    
    @action(detail=True, methods=['get'])
    def ratings(self, request, pk=None):
        recipe = self.get_object()
        ratings = recipe.ratings.all()
        serializer = RatingSerializer(ratings, many=True)
        return Response(serializer.data)


class RatingViewSet(viewsets.ModelViewSet):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer
    permission_classes = [CustomerRateOnly]
    
    def get_queryset(self):
        if self.request.user.is_staff:
            return Rating.objects.all()
        return Rating.objects.filter(customer=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)

