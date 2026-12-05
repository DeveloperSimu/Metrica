from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path
from todo import views

urlpatterns = [
    path('accounts/signup/', views.signup, name="signup"),
    path('accounts/login/', auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name="logout"),
    path('', views.index, name="todo"),
    path('del/<str:item_id>', views.remove, name="del"),
    path('toggle/<str:item_id>', views.toggle, name="toggle"),
    path('task/<str:item_id>/', views.detail, name="detail"),
    path('edit/<str:item_id>/', views.edit, name="edit"),
    path('clear-completed/', views.clear_completed, name="clear_completed"),
    path('admin/', admin.site.urls),
]