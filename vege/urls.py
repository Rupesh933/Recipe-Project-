from django.urls import path
from . import views

urlpatterns = [
    path('recipes/', views.recipes, name='recipes'),
    path('delete/<int:id>/', views.delete_recipe, name='delete_recipe'),
    path('update_recipe/<int:id>/', views.update_recipe, name='update_recipe'),
]