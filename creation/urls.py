from django.urls import path
from . import views

urlpatterns = [
    path('',views.afficher,name = 'afficher'),
    path('accueill',views.accueill,name = 'accueill'),
    path('modifier/<int:pk>/',views.modifier,name = 'modifier'),
    path('confirmer/<int:pk>/',views.confirmer,name='confirm'),
    #path('suprimer/<int:pk>/',views.suprimer,name = 'suprimer'),
]