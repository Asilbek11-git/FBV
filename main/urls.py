
from django.urls import path
from .views import MaqolaList,MaqolaDetail,BizHaqimizda,EskiSahifa

urlpatterns = [
    path('', MaqolaList.as_view(), name='maqola_list'),
    path('<int:pk>/',MaqolaDetail.as_view(),name='maqola_detail'),
    path('haqida/',BizHaqimizda.as_view(),name='haqida'),
    path('esgi_blog/',EskiSahifa.as_view(),name='esgi_sahifa')

]