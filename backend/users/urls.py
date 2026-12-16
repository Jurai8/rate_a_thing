from django.contrib import admin
from django.urls import include, path
from .views import RegisterUserView, LoginView

#     2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
urlpatterns = [
    path('register/', RegisterUserView.as_view(), name='registration'),
    path('login/', LoginView.as_view(), name='login')
]