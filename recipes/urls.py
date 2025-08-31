from django.urls import path
from .views import (
    RecipeListView,
    RecipeDetailView,
    create_recipe,
    update_recipe,
    delete_recipe
)

urlpatterns = [
    path('', RecipeListView.as_view(), name='recipe_list'),
    path('recipe/<int:pk>/', RecipeDetailView.as_view(), name='recipe_detail'),
    path('recipe/new/', create_recipe, name='recipe_create'),
    path('recipe/<int:pk>/edit/', update_recipe, name='recipe_update'),
    path('recipe/<int:pk>/delete/', delete_recipe, name='recipe_delete'),
]
